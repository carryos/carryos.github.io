#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CarryOS Writer - a wizard that streams the CarryOS image from the internet
straight onto a USB drive. Windows, Linux and macOS. No temporary file is
ever saved to your disk.

How it works:
  1. A small latest.json (MANIFEST_URL) is read: url, sha256, size ...
  2. The user picks a USB drive (only USB drives are listed - never the system disk).
  3. The image is downloaded in chunks, decompressed on the fly (.xz / .gz),
     written to the raw device, and its SHA256 is computed at the same time.
  4. When writing finishes, the USB is read back and the hash is compared.
  If the connection drops, the download resumes with HTTP Range.

latest.json fields:
  url     https:// link to the image (.img, .img.gz or .img.xz)
  sha256  SHA256 of the UNCOMPRESSED image (not of the .gz file)
  size    size of the UNCOMPRESSED image in bytes
"""
import ctypes
import hashlib
import collections
import contextlib
import http.client
import json
import lzma
import os
import plistlib
import queue
import re
import secrets
import shlex
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

APP_TITLE = "CarryOS Writer"
# After publishing latest.json, replace this with your own address
# (or set the DISTRO_MANIFEST environment variable):
MANIFEST_URL = os.environ.get(
    "DISTRO_MANIFEST", "https://carryos.github.io/latest.json"
)
APP_VERSION = "1.2.0"
UA = "CarryOSWriter/" + APP_VERSION
BLOCK = 4 * 1024 * 1024
ALIGN = 4096  # safe alignment for 512-byte and 4Kn disks
IS_WIN = os.name == "nt"
IS_MAC = sys.platform == "darwin"
IS_LINUX = sys.platform.startswith("linux")
NO_WINDOW = 0x08000000 if IS_WIN else 0


class Cancelled(Exception):
    pass


# ------------------------------------------------------------- network safety
# Only https is accepted, also for redirects. (http://127.0.0.1 is allowed only
# when DISTRO_ALLOW_HTTP=1 is set, which is meant for local tests.)
ALLOW_HTTP = os.environ.get("DISTRO_ALLOW_HTTP") == "1"


def check_url(u):
    u = str(u)
    if u.startswith("https://") or (ALLOW_HTTP and u.startswith("http://127.0.0.1")):
        return u
    raise ValueError("Only https:// addresses are accepted.")


class _HttpsOnly(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _ssl_context():
    """System certificates + the bundled certifi list. On Windows the system store can
    miss roots such as Let's Encrypt, which silently breaks https for some PCs."""
    ctx = ssl.create_default_context()
    try:
        import certifi
        ctx.load_verify_locations(cafile=certifi.where())
    except Exception:
        pass
    return ctx


_OPENER = urllib.request.build_opener(_HttpsOnly, urllib.request.HTTPSHandler(context=_ssl_context()))


def urlopen(req, timeout):
    check_url(req.full_url)
    return _OPENER.open(req, timeout=timeout)


def load_manifest():
    """Downloads and validates latest.json. The SHA256 is mandatory."""
    req = urllib.request.Request(MANIFEST_URL, headers={"User-Agent": UA})
    with urlopen(req, timeout=15) as r:
        m = json.loads(r.read(1 << 20).decode("utf-8"))
    check_url(m.get("url", ""))
    if not re.fullmatch(r"[0-9a-fA-F]{64}", str(m.get("sha256") or "")):
        raise ValueError("latest.json does not contain a valid sha256 value")
    if m.get("size") is not None and int(m["size"]) <= 0:
        raise ValueError("latest.json contains an invalid size value")
    return m


# --------------------------------------------------------------------- helpers
def run(cmd):
    return subprocess.run(
        cmd, capture_output=True, text=True, creationflags=NO_WINDOW
    )


def run_plist(cmd):
    r = subprocess.run(cmd, capture_output=True)
    try:
        return plistlib.loads(r.stdout) if r.stdout else {}
    except Exception:
        return {}


def fmt_size(n):
    return f"{n / 1e9:.1f} GB"


def is_admin():
    try:
        if IS_WIN:
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        return os.geteuid() == 0
    except Exception:
        return False


def relaunch_elevated():
    """Restart as administrator/root. True: another process is running, we can exit."""
    frozen = getattr(sys, "frozen", False)
    args = [sys.executable] + ([] if frozen else [os.path.abspath(__file__)]) + sys.argv[1:]

    if IS_WIN:
        params = subprocess.list2cmdline(args[1:])
        rc = ctypes.windll.shell32.ShellExecuteW(None, "runas", args[0], params, None, 1)
        return rc > 32

    if IS_MAC:
        # Standard macOS password prompt. The app is started in the background
        # as root, so osascript returns as soon as the password is accepted.
        cmd = " ".join(shlex.quote(a) for a in args) + " >/dev/null 2>&1 &"
        script = 'do shell script "{}" with administrator privileges'.format(
            cmd.replace("\\", "\\\\").replace('"', '\\"')
        )
        try:
            return subprocess.call(["osascript", "-e", script]) == 0
        except FileNotFoundError:
            return False

    # Linux does not restart the whole program as root any more; only the small
    # write helper is elevated (see write_via_helper).
    return False


def self_args():
    """Command that starts this same program (used for the elevated write helper)."""
    appimage = os.environ.get("APPIMAGE")
    if appimage:  # the FUSE mount is private to the user: run the .AppImage file itself
        return [appimage]
    if getattr(sys, "frozen", False):
        return [sys.executable]
    return [sys.executable, os.path.abspath(__file__)]


# ----------------------------------------------------------------------- disks
def list_usb_disks():
    disks = []
    if IS_WIN:
        ps = (
            "Get-Disk | Where-Object { $_.BusType -eq 'USB' -and -not $_.IsSystem "
            "-and -not $_.IsBoot -and $_.Size -gt 0 } "
            "| Select-Object Number,FriendlyName,Size | ConvertTo-Json -Compress"
        )
        txt = run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps]).stdout.strip()
        if txt:
            data = json.loads(txt)
            if isinstance(data, dict):
                data = [data]
            for d in data:
                disks.append({
                    "path": rf"\\.\PhysicalDrive{d['Number']}",
                    "number": int(d["Number"]),
                    "name": (d.get("FriendlyName") or "USB disk").strip(),
                    "size": int(d["Size"]),
                })
    elif IS_MAC:
        data = run_plist(["diskutil", "list", "-plist", "external", "physical"])
        for ident in data.get("WholeDisks", []):
            info = run_plist(["diskutil", "info", "-plist", ident])
            if info.get("Internal") or info.get("BusProtocol") != "USB":
                continue
            size = int(info.get("TotalSize") or info.get("Size") or 0)
            if size <= 0:
                continue
            disks.append({
                "path": f"/dev/{ident}",
                "io_path": f"/dev/r{ident}",  # raw device: much faster, uncached
                "name": (info.get("MediaName") or "USB disk").strip(),
                "size": size,
            })
    else:
        out = run(["lsblk", "-J", "-b", "-d", "-o", "NAME,SIZE,MODEL,VENDOR,TRAN,TYPE"]).stdout
        for d in json.loads(out or "{}").get("blockdevices", []):
            if d.get("type") == "disk" and d.get("tran") == "usb" and int(d.get("size") or 0) > 0:
                name = " ".join(x for x in [(d.get("vendor") or "").strip(),
                                            (d.get("model") or "").strip()] if x) or "USB disk"
                disks.append({"path": "/dev/" + d["name"], "name": name, "size": int(d["size"])})
    return disks


def _is_partition_of(src, dev):
    if not src.startswith(dev):
        return False
    return src[len(dev):].lstrip("p").isdigit()


def prepare_disk(disk):
    """Unmounts volumes so that raw writing is not blocked."""
    if IS_WIN:
        n = disk["number"]
        run(["powershell", "-NoProfile", "-NonInteractive", "-Command",
             f"Clear-Disk -Number {n} -RemoveData -RemoveOEM -Confirm:$false "
             "-ErrorAction SilentlyContinue"])
    elif IS_MAC:
        run(["diskutil", "unmountDisk", "force", disk["path"]])
    else:
        dev = disk["path"]
        with open("/proc/mounts") as f:
            for line in f:
                src = line.split()[0]
                if _is_partition_of(src, dev):
                    run(["umount", src])


def open_device(disk, write):
    path = disk.get("io_path") or disk["path"]
    if IS_WIN or IS_MAC:
        return open(path, "r+b" if write else "rb", buffering=0)
    # O_EXCL: refuses to open a disk that is still mounted -> prevents accidents
    flags = (os.O_RDWR | os.O_EXCL) if write else os.O_RDONLY
    return os.fdopen(os.open(path, flags), "r+b" if write else "rb", buffering=0)


def full_sync(f):
    try:
        if IS_MAC:
            import fcntl
            fcntl.fcntl(f.fileno(), fcntl.F_FULLFSYNC)
        else:
            os.fsync(f.fileno())
    except (OSError, ImportError, AttributeError):
        pass


# -------------------------------------------------------------------- download
class Downloader:
    """Downloader that resumes where it left off using HTTP Range."""

    def __init__(self, url, cancel):
        self.url, self.cancel = url, cancel
        self.pos = 0
        self.total = None

    def chunks(self):
        fails = 0
        while True:
            headers = {"User-Agent": UA}
            if self.pos:
                headers["Range"] = f"bytes={self.pos}-"
            try:
                req = urllib.request.Request(self.url, headers=headers)
                with urlopen(req, timeout=30) as r:
                    if self.pos and r.status != 206:
                        raise RuntimeError("The server does not support resuming downloads (Range).")
                    if self.total is None and r.headers.get("Content-Length"):
                        self.total = int(r.headers["Content-Length"])
                    while True:
                        if self.cancel.is_set():
                            raise Cancelled()
                        b = r.read(1 << 20)
                        if not b:
                            break
                        self.pos += len(b)
                        fails = 0
                        yield b
                if self.total is None or self.pos >= self.total:
                    return
                raise OSError("Connection closed early")
            except (Cancelled, RuntimeError):
                raise
            except (urllib.error.URLError, OSError, http.client.HTTPException) as e:
                if isinstance(e, urllib.error.HTTPError) and e.code < 500 and e.code != 429:
                    raise RuntimeError(f"Server error: HTTP {e.code}")
                fails += 1
                if fails > 10:
                    raise RuntimeError(f"Download failed: {e}")
                time.sleep(min(2 * fails, 15))


class ParallelDownloader:
    """Downloads with several simultaneous HTTP Range connections and hands the data over in
    order. Free hosts such as archive.org throttle every single connection, so several
    connections add up. Memory use is bounded: about (workers + 2) segments are in RAM."""

    SEG = 4 * 1024 * 1024

    def __init__(self, url, cancel, workers):
        self.url, self.cancel, self.workers = url, cancel, workers
        self.pos, self.total = 0, None
        self._stop = threading.Event()

    def probe(self):
        """Total size if the server supports Range requests, otherwise None."""
        req = urllib.request.Request(self.url, headers={"User-Agent": UA, "Range": "bytes=0-0"})
        with urlopen(req, timeout=30) as r:
            if r.status != 206:
                return None
            m = re.fullmatch(r"bytes 0-0/(\d+)", (r.headers.get("Content-Range") or "").strip())
            return int(m.group(1)) if m else None

    def _fetch(self, start, end):
        last = None
        for attempt in range(8):
            if self.cancel.is_set() or self._stop.is_set():
                raise Cancelled()
            try:
                req = urllib.request.Request(
                    self.url, headers={"User-Agent": UA, "Range": f"bytes={start}-{end}"})
                with urlopen(req, timeout=30) as r:
                    if r.status != 206:
                        raise RuntimeError("The server does not support resuming downloads (Range).")
                    buf = bytearray()
                    while True:
                        if self.cancel.is_set() or self._stop.is_set():
                            raise Cancelled()
                        b = r.read(1 << 20)
                        if not b:
                            break
                        buf += b
                if len(buf) != end - start + 1:
                    raise OSError("Connection closed early")
                return bytes(buf)
            except (Cancelled, RuntimeError):
                raise
            except (urllib.error.URLError, OSError, http.client.HTTPException) as e:
                if isinstance(e, urllib.error.HTTPError) and e.code < 500 and e.code != 429:
                    raise RuntimeError(f"Server error: HTTP {e.code}")
                last = e
                time.sleep(min(2 * (attempt + 1), 15))
        raise RuntimeError(f"Download failed: {last}")

    def chunks(self):
        from concurrent.futures import ThreadPoolExecutor
        segs = iter([(a, min(a + self.SEG, self.total) - 1) for a in range(0, self.total, self.SEG)])
        ex = ThreadPoolExecutor(max_workers=self.workers)
        pending = collections.deque()
        try:
            for seg in segs:
                pending.append(ex.submit(self._fetch, *seg))
                if len(pending) >= self.workers + 2:
                    break
            while pending:
                data = pending.popleft().result()
                nxt = next(segs, None)
                if nxt:
                    pending.append(ex.submit(self._fetch, *nxt))
                self.pos += len(data)
                yield data
        finally:
            self._stop.set()
            ex.shutdown(wait=False, cancel_futures=True)


def make_downloader(url, cancel):
    try:
        workers = max(1, min(8, int(os.environ.get("CARRYOS_CONNECTIONS", "4"))))
    except ValueError:
        workers = 4
    if workers > 1:
        pd = ParallelDownloader(url, cancel, workers)
        try:
            total = pd.probe()
        except Exception:
            total = None
        if total and total > 4 * ParallelDownloader.SEG:
            pd.total = total
            return pd
    return Downloader(url, cancel)  # server without Range support: single connection


MAX_OUT = 8 * 1024 * 1024        # largest piece the decompressor may hand us at once
CACHE_EVERY = 64 * 1024 * 1024   # Linux: flush + drop the disk cache this often


def decode_chunk(dec, chunk):
    """Yields the decompressed data in pieces of at most MAX_OUT bytes.
    A zero-filled disk image compresses ~1000:1, so decompressing one 1 MB chunk in one go
    could suddenly need ~1 GB of RAM (and the OS memory protection then closes the program)."""
    if dec is None:
        yield chunk
        return
    if isinstance(dec, lzma.LZMADecompressor):
        out = dec.decompress(chunk, MAX_OUT)
        while True:
            if out:
                yield out
            if dec.eof or dec.needs_input:
                break
            out = dec.decompress(b"", MAX_OUT)
    else:  # zlib / gzip
        data = chunk
        while data:
            out = dec.decompress(data, MAX_OUT)
            if out:
                yield out
            data = dec.unconsumed_tail


def drop_cache(f, flush):
    """Linux: keep the kernel's disk cache small, so a 15 GB image never fills the RAM."""
    if not IS_LINUX:
        return
    try:
        if flush:
            os.fsync(f.fileno())
        os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
    except (OSError, AttributeError):
        pass


def make_decoder(url):
    path = url.split("?")[0].lower()
    if path.endswith(".xz"):
        return lzma.LZMADecompressor()
    if path.endswith(".gz"):
        return zlib.decompressobj(zlib.MAX_WBITS | 16)
    return None


# ----------------------------------------------------------------------- write
def write_image(manifest, disk, emit, cancel):
    """emit(kind, *args): ("status", text) / ("progress", fraction|-1, text)"""
    url, dev = manifest["url"], disk["path"]
    need = manifest.get("size")
    if need and disk["size"] < need:
        raise RuntimeError("The USB drive is not large enough for the image.")

    # The drive list may be stale (drive swapped or removed): check again that this
    # is still the same USB drive, and never touch anything that is not USB.
    fresh = {d["path"]: d for d in list_usb_disks()}
    if dev not in fresh or fresh[dev]["size"] != disk["size"]:
        raise RuntimeError("The selected USB drive changed or was removed. Please select it again.")
    if not re.fullmatch(r"[0-9a-fA-F]{64}", str(manifest.get("sha256") or "")):
        raise RuntimeError("Refusing to write: the image has no SHA256 to verify against.")
    check_url(url)

    emit("status", "Preparing the disk...")
    prepare_disk(disk)

    dl, dec, sha = make_downloader(url, cancel), make_decoder(url), hashlib.sha256()
    buf, out_bytes = bytearray(), 0
    t0, last = time.time(), 0.0

    since_flush = 0

    # Download + decompress run in a helper thread, so the network and the (slow) USB drive
    # work at the same time instead of waiting for each other. The queue is small (RAM).
    q, stop, DONE = queue.Queue(maxsize=3), threading.Event(), object()

    def put(item):
        while not stop.is_set():
            try:
                q.put(item, timeout=0.5)
                return True
            except queue.Full:
                pass
        return False

    def producer():
        try:
            for chunk in dl.chunks():
                for data in decode_chunk(dec, chunk):
                    if not put(data):
                        return
            put(DONE)
        except BaseException as e:  # handed over to the writing side
            put(e)

    threading.Thread(target=producer, daemon=True).start()

    def received():
        while True:
            item = q.get()
            if item is DONE:
                return
            if isinstance(item, BaseException):
                raise item
            yield item

    with open_device(disk, True) as f:
        try:
            for data in received():
                sha.update(data)
                out_bytes += len(data)
                if out_bytes > disk["size"]:
                    raise RuntimeError("The image turned out larger than the USB drive.")
                buf += data
                while len(buf) >= BLOCK:
                    f.write(bytes(buf[:BLOCK]))
                    del buf[:BLOCK]
                    since_flush += BLOCK
                    if since_flush >= CACHE_EVERY:
                        since_flush = 0
                        drop_cache(f, True)
                now = time.time()
                if now - last > 0.5:
                    last = now
                    if dl.total:
                        frac = dl.pos / dl.total
                    elif need:
                        frac = out_bytes / need
                    else:
                        frac = -1
                    speed = out_bytes / max(now - t0, 0.1) / 1e6
                    emit("progress", frac, f"Downloading and writing...  {speed:.1f} MB/s")
        finally:
            stop.set()  # stops the download thread on errors / cancel
        if dec is not None and not dec.eof:
            raise RuntimeError("The compressed file is incomplete or corrupt.")
        if buf:
            f.write(bytes(buf) + b"\0" * ((-len(buf)) % ALIGN))
        f.flush()
        full_sync(f)

    digest = sha.hexdigest()
    expected = (manifest.get("sha256") or "").lower()
    if expected and expected != digest:
        raise RuntimeError("The SHA256 of the downloaded data does not match the expected value. "
                           "Try again; if the problem persists, please report it on the website.")

    # --- read back and verify
    emit("progress", 0.0, "Verifying...")
    if IS_LINUX:
        run(["blockdev", "--flushbufs", dev])  # flushes AND invalidates this device's cache
    # (macOS: the raw /dev/rdisk device bypasses the cache; Windows: unbuffered handle)
    h, remaining = hashlib.sha256(), out_bytes
    with open_device(disk, False) as f:
        done = 0
        while remaining:
            if cancel.is_set():
                raise Cancelled()
            n = min(BLOCK, remaining)
            b = f.read(n + (-n) % ALIGN)
            if len(b) < n:
                raise RuntimeError("Could not read the USB drive back (the drive may be faulty).")
            h.update(b[:n])
            remaining -= n
            done += n
            if done % CACHE_EVERY < BLOCK:
                drop_cache(f, False)
            emit("progress", done / out_bytes, "Verifying...")
    if h.hexdigest() != digest:
        raise RuntimeError("Verification failed: the data written to the USB drive is different. "
                           "Try a different USB drive.")

    if IS_WIN:
        run(["powershell", "-NoProfile", "-NonInteractive", "-Command",
             f"Update-Disk -Number {disk['number']} -ErrorAction SilentlyContinue"])
    elif IS_MAC:
        run(["diskutil", "eject", dev])
    else:
        run(["blockdev", "--rereadpt", dev])
        run(["sync"])


# ------------------------------------------------------ anonymous statistics
# Sends a few anonymous COUNTERS to the same GoatCounter that the website uses
# (cookie-free, no account, no IP stored). What is sent is exactly this and nothing else:
#   - the event:   opened / started / done / cancelled / failed (+ a failure category)
#   - the OS:      windows / linux / macos
#   - USB size:    a range such as "32gb" (never the name, brand, serial or path)
# No user name, computer name, file path, IP address or error text is ever sent.
# Turn off: untick the box in the first window, start with --no-stats, or set
# CARRYOS_NO_STATS=1.
STATS_URL = "https://carry.goatcounter.com/count"
STATS_OFF = ("--no-stats" in sys.argv) or os.environ.get("CARRYOS_NO_STATS") == "1"
OS_NAME = "windows" if IS_WIN else "macos" if IS_MAC else "linux"


def usb_bucket(size):
    gb = size / 1e9
    for limit, name in ((24, "16gb"), (48, "32gb"), (96, "64gb"), (192, "128gb")):
        if gb < limit:
            return name
    return "256gb-plus"


def fail_category(err):
    m = str(err).lower()
    for key, cat in (("permission", "permission"), ("changed or was removed", "usb-changed"),
                     ("not large enough", "usb-too-small"), ("larger than the usb", "usb-too-small"),
                     ("sha256 of the downloaded", "hash-mismatch"), ("verification failed", "verify"),
                     ("could not read the usb", "verify"), ("download", "download"),
                     ("server error", "download"), ("compressed file", "download"),
                     ("pkexec", "permission"), ("unexpectedly", "other")):
        if key in m:
            return cat
    return "other"


# GoatCounter silently drops requests whose User-Agent does not look like a browser
# (it treats them as bots), so the app identifies itself in a browser-style string.
_STATS_UA = {
    "windows": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "macos": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "linux": "Mozilla/5.0 (X11; Linux x86_64)",
}[OS_NAME] + " CarryOSWriter/" + APP_VERSION
STATS_DEBUG = os.environ.get("CARRYOS_STATS_DEBUG") == "1"


_STATS_LOG = os.path.join(tempfile.gettempdir(), "carryos-writer-stats.log")


def _stats_log(msg):
    """Tiny local log (path + result only, never leaves the computer) to diagnose problems."""
    try:
        if os.path.exists(_STATS_LOG) and os.path.getsize(_STATS_LOG) > 20000:
            os.remove(_STATS_LOG)
        with open(_STATS_LOG, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")
    except Exception:
        pass
    if STATS_DEBUG and sys.stderr:
        print("[stats] " + msg, file=sys.stderr, flush=True)


def _send_ping(path, title):
    try:
        # GoatCounter counts one "visit" per (User-Agent + IP) and path for 8 hours. A short random
        # token makes every launch / write count separately; it identifies nobody.
        ua = _STATS_UA + " s/" + secrets.token_hex(3)
        qs = urllib.parse.urlencode({"p": path, "t": title, "e": "true",
                                     "rnd": secrets.token_hex(3)})
        req = urllib.request.Request(f"{STATS_URL}?{qs}", headers={"User-Agent": ua})
        with urlopen(req, timeout=8) as r:
            r.read(64)
            _stats_log(f"{path} -> HTTP {r.status}")
    except Exception as e:  # statistics must never disturb the user
        _stats_log(f"{path} FAILED: {type(e).__name__}: {e}")


def ping(enabled, event, *extra):
    """event: opened/started/done/cancelled/failed; extra: more breakdown paths."""
    if not enabled or STATS_OFF:
        return
    paths = [f"/writer/{event}", f"/writer/{event}-os/{OS_NAME}", *extra]
    def go():
        for pth in paths:
            _send_ping(pth, pth.strip("/").replace("/", " "))
    threading.Thread(target=go, daemon=True).start()


# ----------------------------------------------------- Linux: elevated helper
# The window runs as a normal user. Only this small helper runs as root: it has no
# GUI, no display access, and takes nothing but a device path (it re-downloads and
# re-validates the manifest itself and refuses anything that is not a USB drive).
def run_helper(dev):
    def emit(*a):
        sys.stdout.write(json.dumps(a) + "\n")
        sys.stdout.flush()

    cancel = threading.Event()

    def watch_stdin():  # the window sends "cancel" (or just closes the pipe)
        try:
            for line in sys.stdin:
                if line.strip() == "cancel":
                    break
        except Exception:
            pass
        cancel.set()

    threading.Thread(target=watch_stdin, daemon=True).start()
    try:
        if not re.fullmatch(r"/dev/[A-Za-z0-9]+", dev or ""):
            raise RuntimeError("Invalid device path.")
        manifest = load_manifest()
        disk = next((d for d in list_usb_disks() if d["path"] == dev), None)
        if disk is None:
            raise RuntimeError("The selected drive is not a USB drive or is no longer available.")
        write_image(manifest, disk, emit, cancel)
        emit("done")
    except Cancelled:
        emit("error", "cancelled")
    except Exception as e:
        emit("error", str(e))


def write_via_helper(disk, emit, cancel):
    env = [f"{k}={os.environ[k]}" for k in ("LANG",) if k in os.environ]
    if os.environ.get("APPIMAGE"):
        env.append("APPIMAGE_EXTRACT_AND_RUN=1")  # works even without FUSE for root
    cmd = ["pkexec", "/usr/bin/env", *env, *self_args(), "--helper", disk["path"]]
    try:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL, text=True, bufsize=1)
    except FileNotFoundError:
        raise RuntimeError("pkexec (polkit) was not found; it is needed to get permission to write to the USB drive.")

    def forward_cancel():
        while p.poll() is None:
            if cancel.is_set():
                try:
                    p.stdin.write("cancel\n")
                    p.stdin.flush()
                except Exception:
                    pass
                return
            time.sleep(0.2)

    threading.Thread(target=forward_cancel, daemon=True).start()
    finished = False
    for line in p.stdout:
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        if msg and msg[0] == "done":
            finished = True
        elif msg and msg[0] == "error":
            p.wait()
            if cancel.is_set():
                raise Cancelled()
            raise RuntimeError(str(msg[1]))
        elif msg:
            emit(*msg)
    rc = p.wait()
    if cancel.is_set():
        raise Cancelled()
    if not finished:
        if rc in (126, 127):
            raise RuntimeError("Administrator permission was not granted. It is required to write to the USB drive.")
        raise RuntimeError("The write process ended unexpectedly.")


# ------------------------------------------------- background running (desktop)
def make_tray_image():
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((2, 2, 62, 62), fill=(20, 60, 120, 255))
    d.ellipse((18, 18, 46, 46), outline=(255, 255, 255, 255), width=6)
    return im


class Tray:
    """Windows notification-area icon. Its callbacks run on the tray thread, so they
    only put messages on the GUI queue and never touch Tk directly."""

    def __init__(self, q):
        import pystray
        self.status, self.busy = "Ready", False
        item = pystray.MenuItem
        menu = pystray.Menu(
            item("Open " + APP_TITLE, lambda: q.put(("show",)), default=True),
            item(lambda i: self.status, None, enabled=False),
            pystray.Menu.SEPARATOR,
            item("Cancel writing", lambda: q.put(("tray_cancel",)), visible=lambda i: self.busy),
            item("Quit", lambda: q.put(("quit",))),
        )
        self.icon = pystray.Icon("carryos-writer", make_tray_image(), APP_TITLE, menu)
        self.icon.run_detached()

    def update(self, status, busy):
        if (status, busy) == (self.status, self.busy):
            return
        self.status, self.busy = status, busy
        try:
            self.icon.title = f"{APP_TITLE} - {status}"[:127]
            self.icon.update_menu()
        except Exception:
            pass

    def notify(self, text):
        try:
            self.icon.notify(text, APP_TITLE)
        except Exception:
            pass

    def stop(self):
        try:
            self.icon.stop()
        except Exception:
            pass


def make_tray(q):
    """None when a tray icon is not available; the window then closes as before."""
    if not IS_WIN:
        return None
    try:
        return Tray(q)
    except Exception:
        return None


def single_instance():
    """Windows: (is_first, event). A second launch signals the running window and exits,
    so a hidden writer can never end up with a twin writing to the same drive."""
    if not IS_WIN:
        return True, None
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateEventW.restype = ctypes.c_void_p
    k.CreateEventW.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_wchar_p]
    k.SetEvent.argtypes = [ctypes.c_void_p]
    event = k.CreateEventW(None, False, False, "Local\\CarryOSWriterShow")
    if event and ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        k.SetEvent(event)
        return False, None
    return True, event


def watch_show_event(event, q):
    k = ctypes.WinDLL("kernel32")
    k.WaitForSingleObject.argtypes = [ctypes.c_void_p, ctypes.c_uint32]

    def wait():
        while k.WaitForSingleObject(event, 0xFFFFFFFF) == 0:
            q.put(("show",))

    threading.Thread(target=wait, daemon=True).start()


@contextlib.contextmanager
def keep_awake():
    """Stops the computer from going to sleep while the drive is being written.
    Must be entered and left on the same thread (Windows requirement)."""
    proc = None
    try:
        if IS_WIN:  # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
            ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
        elif IS_MAC:
            proc = subprocess.Popen(["caffeinate", "-i", "-w", str(os.getpid())])
        else:  # "cat" ends as soon as the pipe closes, even if this program crashes
            proc = subprocess.Popen(
                ["systemd-inhibit", "--what=sleep:idle", "--who=" + APP_TITLE,
                 "--why=Writing a USB drive", "cat"],
                stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass  # best effort: writing must work without it
    try:
        yield
    finally:
        try:
            if IS_WIN:
                ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
            elif IS_MAC and proc:
                proc.terminate()
                proc.wait(timeout=3)
            elif proc:
                proc.stdin.close()
                proc.wait(timeout=3)
        except Exception:
            pass


def fmt_eta(seconds):
    if seconds < 60:
        return "less than a minute left"
    return f"about {round(seconds / 60)} min left"


# ----------------------------------------------------------------------- theme
def system_theme():
    """(dark, accent) taken from the desktop settings, with safe fallbacks."""
    dark, accent = False, "#2f6fd0"
    try:
        if IS_WIN:
            import winreg

            def reg(key, name):
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key) as k:
                    return winreg.QueryValueEx(k, name)[0]

            with contextlib.suppress(OSError):
                dark = not reg(r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize", "AppsUseLightTheme")
            with contextlib.suppress(OSError):
                v = reg(r"Software\Microsoft\Windows\DWM", "AccentColor")  # 0xAABBGGRR
                accent = "#%02x%02x%02x" % (v & 255, v >> 8 & 255, v >> 16 & 255)
        elif IS_MAC:
            dark = run(["defaults", "read", "-g", "AppleInterfaceStyle"]).stdout.strip() == "Dark"
            n = run(["defaults", "read", "-g", "AppleAccentColor"]).stdout.strip()
            accent = {"-1": "#8c8c8c", "0": "#e0443e", "1": "#f7821b", "2": "#d99a00",
                      "3": "#4f9e3a", "5": "#953d96", "6": "#e5468f"}.get(n, "#0a7aff")
        else:
            def gs(key):
                return run(["gsettings", "get", "org.gnome.desktop.interface", key]).stdout.strip().strip("'")

            dark = "dark" in gs("color-scheme") or "dark" in gs("gtk-theme").lower()
            accent = {"blue": "#3584e4", "teal": "#2190a4", "green": "#3a944a", "yellow": "#c88800",
                      "orange": "#ed5b00", "red": "#e62d42", "pink": "#d56199", "purple": "#9141ac",
                      "slate": "#6f8396"}.get(gs("accent-color"), accent)
    except Exception:
        pass
    return dark, accent


def mix(a, b, t):
    """Colour between a (t=0) and b (t=1)."""
    return "#" + "".join(f"{round(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t):02x}" for i in (1, 3, 5))


def luminance(c):
    r, g, b = (int(c[i:i+2], 16) / 255 for i in (1, 3, 5))
    return 0.299 * r + 0.587 * g + 0.114 * b


def palette():
    dark, accent = system_theme()
    bg = mix("#121417" if dark else "#f5f6f8", accent, 0.03)
    text = "#eef0f3" if dark else "#171a1f"
    if dark and luminance(accent) < 0.45:
        accent = mix(accent, "#ffffff", 0.25)
    return {"dark": dark, "bg": bg, "text": text, "accent": accent,
            "card": "#1c1f24" if dark else "#ffffff",
            "muted": mix(text, bg, 0.34), "line": mix(bg, text, 0.13),
            "on": "#101215" if luminance(accent) > 0.6 else "#ffffff",
            "ok": "#4cc47e" if dark else "#1f8a4c"}


# ------------------------------------------------------------------------- GUI
def run_gui():
    import tkinter as tk
    import tkinter.font as tkfont
    from tkinter import messagebox, ttk

    first, show_event = single_instance()
    if not first:
        return

    if IS_WIN:  # sharp text on high-DPI screens
        with contextlib.suppress(Exception):
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
    C = palette()
    S = 1.0  # pixel scale, set once the window exists

    def px(n):
        return round(n * S)

    def font(size, weight="normal"):
        return (tkfont.nametofont("TkDefaultFont").actual("family"), size, weight)

    def rrect(cv, x1, y1, x2, y2, r, **kw):
        pts = (x1+r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y2-r, x2, y2, x2-r, y2,
               x1+r, y2, x1, y2, x1, y2-r, x1, y1+r, x1, y1)
        return cv.create_polygon(pts, smooth=True, **kw)

    def canvas(parent, w, h, bg=None):
        return tk.Canvas(parent, width=w, height=h, bg=bg or C["bg"], highlightthickness=0, bd=0)

    class Button(tk.Canvas):
        """Rounded button with hover, keyboard focus and a disabled state."""

        def __init__(self, parent, text="", command=None, primary=False):
            super().__init__(parent, width=px(116), height=px(38), bg=C["bg"],
                             highlightthickness=0, bd=0, takefocus=1)
            self.text, self.command, self.primary = text, command, primary
            self.disabled = self.hover = self.focused = False
            for ev, attr, val in (("<Enter>", "hover", True), ("<Leave>", "hover", False),
                                  ("<FocusIn>", "focused", True), ("<FocusOut>", "focused", False)):
                self.bind(ev, lambda e, a=attr, v=val: (setattr(self, a, v), self.draw()))
            for ev in ("<ButtonRelease-1>", "<Return>", "<space>"):
                self.bind(ev, self.invoke)
            self.draw()

        def invoke(self, e):
            inside = e.type != tk.EventType.ButtonRelease or (
                0 <= e.x < self.winfo_width() and 0 <= e.y < self.winfo_height())
            if inside and not self.disabled and self.command:
                self.command()

        def config(self, text=None, command=None):
            self.text = self.text if text is None else text
            self.command = self.command if command is None else command
            self.draw()

        def state(self, flags):
            self.disabled = "disabled" in flags
            self.draw()

        def draw(self):
            self.delete("all")
            fill = C["accent"] if self.primary else C["card"]
            fg = C["on"] if self.primary else C["text"]
            edge = fill if self.primary else C["line"]
            if self.disabled:
                fill = edge = mix(C["bg"], C["text"], 0.07)
                fg = mix(C["text"], C["bg"], 0.55)
            elif self.hover:
                fill = mix(fill, C["text"], 0.09)
            if self.focused and not self.disabled:
                edge = C["text"]
            w, h = px(116), px(38)
            rrect(self, 1, 1, w-2, h-2, px(10), fill=fill, outline=edge)
            self.create_text(w/2, h/2, text=self.text, fill=fg, font=font(10, "bold"))
            tk.Canvas.configure(self, cursor="" if self.disabled else "hand2")

    class DiskPicker(tk.Canvas):
        """The USB drives as selectable cards (mouse, wheel, arrow keys)."""
        ROW = 62

        def __init__(self, parent, on_select):
            super().__init__(parent, width=px(584), height=px(3*self.ROW), bg=C["bg"],
                             highlightthickness=0, bd=0, takefocus=1)
            self.on_select, self.disks, self.selected, self.focused = on_select, [], None, False
            self.bind("<Button-1>", self.click)
            self.bind("<Up>", lambda e: self.move(-1))
            self.bind("<Down>", lambda e: self.move(1))
            self.bind("<FocusIn>", lambda e: self.focus_ring(True))
            self.bind("<FocusOut>", lambda e: self.focus_ring(False))
            self.bind("<MouseWheel>", lambda e: self.scroll(-1 if e.delta > 0 else 1))
            self.bind("<Button-4>", lambda e: self.scroll(-1))
            self.bind("<Button-5>", lambda e: self.scroll(1))

        def scroll(self, n):
            if len(self.disks) > 3:
                self.yview_scroll(n, "units")

        def focus_ring(self, on):
            self.focused = on
            self.draw()

        def fill_disks(self, disks):
            self.disks, self.selected = disks, None
            self.configure(scrollregion=(0, 0, px(584), px(self.ROW) * max(3, len(disks))),
                           yscrollincrement=px(self.ROW))
            self.yview_moveto(0)
            self.draw()

        def click(self, e):
            self.focus_set()
            self.pick(int(self.canvasy(e.y) // px(self.ROW)))

        def move(self, step):
            if self.disks:
                i = 0 if self.selected is None else self.selected + step
                self.pick(max(0, min(len(self.disks) - 1, i)))
                self.yview_moveto(max(0, self.selected - 2) / max(3, len(self.disks)))

        def pick(self, i):
            if 0 <= i < len(self.disks):
                self.selected = i
                self.draw()
                self.on_select()

        def draw(self):
            self.delete("all")
            if not self.disks:
                rrect(self, 1, 1, px(582), px(184), px(12), fill=C["bg"], outline=C["line"])
                self.create_text(px(292), px(80), text="No USB drive found", fill=C["text"], font=font(12, "bold"))
                self.create_text(px(292), px(108), text="Plug one in, then choose Refresh list",
                                 fill=C["muted"], font=font(10))
                return
            for i, d in enumerate(self.disks):
                y, on = i * px(self.ROW), i == self.selected
                rrect(self, 1, y+2, px(582), y+px(56), px(12),
                      fill=mix(C["card"], C["accent"], 0.13) if on else C["card"],
                      outline=C["accent"] if on else C["line"], width=2 if on else 1)
                # drive glyph: connector + body
                self.create_rectangle(px(22), y+px(14), px(32), y+px(22), outline=C["muted"], width=2)
                rrect(self, px(18), y+px(22), px(36), y+px(46), px(4), fill=C["accent"] if on else C["muted"], outline="")
                name = d["name"] if len(d["name"]) <= 38 else d["name"][:37] + "…"
                self.create_text(px(54), y+px(19), anchor="w", text=name, fill=C["text"], font=font(11, "bold"))
                self.create_text(px(54), y+px(40), anchor="w", text=d["path"], fill=C["muted"], font=font(9))
                self.create_text(px(530), y+px(29), anchor="e", text=fmt_size(d["size"]), fill=C["text"], font=font(11))
                self.create_oval(px(548), y+px(21), px(564), y+px(37), outline=C["accent"] if on else C["muted"], width=2)
                if on:
                    self.create_oval(px(552), y+px(25), px(560), y+px(33), fill=C["accent"], outline="")
            if self.focused:
                i = self.selected or 0
                rrect(self, px(4), i*px(self.ROW)+5, px(579), i*px(self.ROW)+px(53), px(10), fill="", outline=C["muted"])

    class BlockMap(tk.Canvas):
        """Progress shown as the drive's blocks filling up, plus a large percentage."""
        COLS, ROWS = 40, 6

        def __init__(self, parent):
            super().__init__(parent, width=px(584), height=px(176), bg=C["bg"], highlightthickness=0, bd=0)
            self.value = self.target = 0.0
            self.phase, self.job, self.tick = "write", None, 0
            self.num = self.create_text(0, px(30), anchor="w", text="0%", fill=C["text"], font=font(34, "bold"))
            self.tag = self.create_text(px(582), px(40), anchor="e", text="Writing", fill=C["muted"], font=font(11))
            self.cells = []
            for c in range(self.COLS):
                for r in range(self.ROWS):
                    x, y = px(c * 14.6), px(72 + r * 17)
                    self.cells.append(self.create_rectangle(x, y, x+px(11), y+px(13), outline="",
                                                            fill=C["line"]))

        def show(self, frac, phase):
            if phase != self.phase:
                self.phase, self.value = phase, 0.0
            if frac < 0:  # size unknown: a short band travels across the map
                self.tick += 5
                for i, cell in enumerate(self.cells):
                    self.itemconfig(cell, fill=C["accent"] if (i - self.tick * 3) % len(self.cells) < 24 else C["line"])
                self.itemconfig(self.num, text="…")
                return
            self.target = min(1.0, frac)
            if not self.job:
                self.step()

        def step(self):
            self.value += (self.target - self.value) * 0.25
            if abs(self.target - self.value) < 0.002:
                self.value = self.target
            verify = self.phase == "verify"
            full = self.value * len(self.cells)
            for i, cell in enumerate(self.cells):
                if verify:  # written blocks turn green as they are checked
                    col = C["ok"] if i < int(full) else mix(C["bg"], C["accent"], 0.4)
                else:
                    col = C["accent"] if i < int(full) else C["line"]
                if int(full) == i and self.value < 1:
                    col = mix(col, C["text"], 0.45)  # the block being worked on
                self.itemconfig(cell, fill=col)
            self.itemconfig(self.num, text=f"{int(self.value * 100)}%")
            self.itemconfig(self.tag, text="Verifying" if verify else "Writing")
            self.job = self.after(30, self.step) if self.value != self.target else None

        def destroy(self):
            if self.job:
                self.after_cancel(self.job)
            super().destroy()

    def logo(cv, x, y, d):
        """The CarryOS ring, the same mark as the tray and app icon."""
        cv.create_oval(x, y, x+d, y+d, fill=C["accent"], outline="")
        cv.create_oval(x+d*.28, y+d*.28, x+d*.72, y+d*.72, outline=C["on"], width=max(2, d/11))

    class Hero(tk.Canvas):
        """Welcome card: a drawn USB drive next to the version that will be written."""

        def __init__(self, parent):
            super().__init__(parent, width=px(584), height=px(156), bg=C["bg"], highlightthickness=0, bd=0)
            rrect(self, 1, 1, px(582), px(154), px(16), fill=C["card"], outline=C["line"])
            # soft accent panel behind the drive
            rrect(self, px(12), px(12), px(196), px(143), px(12), fill=mix(C["card"], C["accent"], .12), outline="")
            metal = mix(C["card"], C["text"], .35)
            rrect(self, px(140), px(60), px(178), px(96), px(4), fill=metal, outline="")
            for y in (68, 82):
                self.create_rectangle(px(158), px(y), px(168), px(y+6), fill=C["card"], outline="")
            rrect(self, px(32), px(50), px(146), px(106), px(14), fill=C["accent"], outline="")
            logo(self, px(46), px(63), px(30))
            self.create_text(px(86), px(78), anchor="w", text="CarryOS", fill=C["on"], font=font(9, "bold"))
            self.title = self.create_text(px(220), px(30), anchor="nw", fill=C["text"], font=font(15, "bold"), width=px(345))
            self.sub = self.create_text(px(220), px(76), anchor="nw", fill=C["muted"], font=font(10), width=px(345))

        def config(self, text):
            head, _, rest = text.partition("\n")
            self.itemconfig(self.title, text=head)
            self.update_idletasks()
            self.coords(self.sub, px(220), self.bbox(self.title)[3] + px(8))
            self.itemconfig(self.sub, text=rest.strip())

    class Stats(tk.Canvas):
        """Three live tiles under the block map."""

        def __init__(self, parent):
            super().__init__(parent, width=px(584), height=px(62), bg=C["bg"], highlightthickness=0, bd=0)
            self.values = []
            for i, name in enumerate(("Speed", "Elapsed", "Remaining")):
                x = px(i * 196)
                rrect(self, x+1, 1, x+px(190), px(60), px(10), fill=C["card"], outline=C["line"])
                self.create_text(x+px(14), px(18), anchor="w", text=name, fill=C["muted"], font=font(9))
                self.values.append(self.create_text(x+px(14), px(41), anchor="w", text="—",
                                                    fill=C["text"], font=font(13, "bold")))
            self.t0 = time.monotonic()
            self.job = None
            self.clock()

        def put(self, i, text):
            self.itemconfig(self.values[i], text=text)

        def clock(self):
            m, sec = divmod(int(time.monotonic() - self.t0), 60)
            self.put(1, f"{m}:{sec:02d}")
            self.job = self.after(1000, self.clock)

        def destroy(self):
            if self.job:
                self.after_cancel(self.job)
            super().destroy()

    class App(tk.Tk):
        def __init__(self):
            super().__init__()
            nonlocal S
            if not IS_MAC:
                S = max(1.0, self.winfo_fpixels("1i") / 96)
            self.title(APP_TITLE)
            self.geometry(f"{px(640)}x{px(580)}")
            self.asking = False
            self.stats = None
            self.set_icon()
            self.resizable(False, False)
            self.configure(bg=C["bg"])
            st = ttk.Style(self)
            st.theme_use("clam")
            st.configure(".", background=C["bg"], foreground=C["text"], font=font(10))
            st.configure("TCheckbutton", foreground=C["muted"], indicatorbackground=C["card"],
                         indicatorforeground=C["accent"], focuscolor=C["muted"], padding=2)
            st.map("TCheckbutton", background=[("active", C["bg"])], foreground=[("active", C["text"])])
            if IS_WIN and C["dark"]:  # dark title bar
                with contextlib.suppress(Exception):
                    self.update_idletasks()
                    hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
                    on = ctypes.c_int(1)
                    ctypes.windll.dwmapi.DwmSetWindowAttribute(
                        ctypes.c_void_p(hwnd), 20, ctypes.byref(on), ctypes.sizeof(on))
            self.manifest, self.disks = None, []
            self.stats_on = not STATS_OFF
            self.stats_var = tk.BooleanVar(value=self.stats_on)
            self.cancel = threading.Event()
            self.q = queue.Queue()
            self.busy = False
            self.hint_shown = False
            self.eta_phase, self.eta_start = None, (0.0, 0.0)
            self.tray = make_tray(self.q)
            if show_event:
                watch_show_event(show_event, self.q)

            self.steps = canvas(self, px(640), px(76))
            self.steps.pack()
            nav = ttk.Frame(self, padding=(px(28), 0, px(28), px(20)))
            nav.pack(side="bottom", fill="x")
            self.body = ttk.Frame(self, padding=(px(28), px(12), px(28), 0))
            self.body.pack(fill="both", expand=True)
            self.btn_close = Button(nav, text="Close", command=self.quit_app)
            self.btn_next = Button(nav, text="Next", primary=True)
            self.btn_back = Button(nav, text="Back")
            self.btn_close.pack(side="left")
            self.btn_next.pack(side="right")
            self.btn_back.pack(side="right", padx=px(8))
            self.protocol("WM_DELETE_WINDOW", self.on_window_close)
            if IS_MAC:  # Cmd+Q / Dock > Quit, and a click on the Dock icon
                self.createcommand("tk::mac::Quit", self.quit_app)
                self.createcommand("tk::mac::ReopenApplication", self.show_window)
            else:
                self.bind_all("<Control-q>", lambda e: self.quit_app())
            self.after(100, self.poll)
            self.step_welcome()

        # ---- helpers
        def clear(self):
            for w in self.body.winfo_children():
                w.destroy()

        def label(self, text, gap=10, muted=True, size=10):
            lb = ttk.Label(self.body, text=text, wraplength=px(580), justify="left",
                           foreground=C["muted" if muted else "text"], font=font(size))
            lb.pack(anchor="w", pady=(px(gap), 0))
            return lb

        def set_icon(self):
            n = 64
            img = tk.PhotoImage(width=n, height=n)
            for y in range(n):
                for x in range(n):
                    r = ((x - 31.5) ** 2 + (y - 31.5) ** 2) ** .5
                    if r <= 31:
                        img.put("#ffffff" if 11 <= r <= 17 else "#143c78", (x, y))
            self.icon_image = img
            self.iconphoto(True, img)

        def heading(self, step, text):
            self.clear()
            cv = self.steps
            cv.delete("all")
            logo(cv, px(28), px(12), px(24))
            cv.create_text(px(62), px(24), anchor="w", text=APP_TITLE, fill=C["text"], font=font(11, "bold"))
            cv.create_text(px(612), px(24), anchor="e", text="v" + APP_VERSION, fill=C["muted"], font=font(9))
            x = 28
            for i, name in enumerate(("Start", "USB drive", "Write", "Finish")):
                done, here = i < step or step == 3, i == step
                on = done or here
                cv.create_oval(px(x), px(46), px(x+22), px(68), fill=C["accent"] if on else C["bg"],
                               outline=C["accent"] if on else C["line"], width=2)
                if done:
                    cv.create_line(px(x+6), px(57), px(x+10), px(61), px(x+16), px(53), fill=C["on"], width=px(2))
                else:
                    cv.create_text(px(x+11), px(57), text=str(i+1), fill=C["on"] if here else C["muted"], font=font(9, "bold"))
                t = cv.create_text(px(x+30), px(57), anchor="w", text=name, fill=C["text"] if here else C["muted"],
                                   font=font(10, "bold" if here else "normal"))
                if i < 3:
                    cv.create_line(cv.bbox(t)[2] + px(10), px(57), px(x+146), px(57),
                                   fill=C["accent"] if i < step else C["line"], width=2)
                x += 156
            ttk.Label(self.body, text=text, font=font(19, "bold")).pack(anchor="w")

        def ask(self, title, text, yes, no="Go back"):
            """Themed yes/no dialog. The safe answer has the focus; Esc means no."""
            if self.asking:
                return False
            self.asking, answer = True, []
            d = tk.Toplevel(self, bg=C["bg"])
            d.title(APP_TITLE)
            d.resizable(False, False)
            d.transient(self)

            def close(value):
                answer.append(value)
                d.destroy()

            box = ttk.Frame(d, padding=px(24))
            box.pack()
            ttk.Label(box, text=title, font=font(14, "bold"), wraplength=px(360)).pack(anchor="w")
            ttk.Label(box, text=text, foreground=C["muted"], wraplength=px(360),
                      justify="left").pack(anchor="w", pady=(px(10), px(20)))
            row = ttk.Frame(box)
            row.pack(fill="x")
            Button(row, yes, lambda: close(True), primary=True).pack(side="right")
            safe = Button(row, no, lambda: close(False))
            safe.pack(side="right", padx=px(8))
            d.bind("<Escape>", lambda e: close(False))
            d.update_idletasks()
            d.geometry(f"+{self.winfo_rootx() + (self.winfo_width() - d.winfo_reqwidth()) // 2}"
                       f"+{self.winfo_rooty() + px(130)}")
            with contextlib.suppress(tk.TclError):
                d.wait_visibility()
                d.grab_set()
            safe.focus_set()
            self.wait_window(d)
            self.asking = False
            return bool(answer and answer[0])

        def nav(self, back=None, nxt=None, nxt_text="Next", close_text="Close"):
            self.btn_close.config(text=close_text)
            for btn, cmd, txt in ((self.btn_back, back, None), (self.btn_next, nxt, nxt_text)):
                if txt:
                    btn.config(text=txt)
                btn.config(command=cmd or (lambda: None))
                btn.state(["!disabled"] if cmd else ["disabled"])

        # ---- step 1: welcome
        def step_welcome(self):
            self.heading(0, APP_TITLE)
            self.label("This wizard downloads the system and writes it directly to your USB drive. "
                       "No temporary files are created on your computer.", size=11)
            self.info = Hero(self.body)
            self.info.pack(anchor="w", pady=(px(18), 0))
            self.info.config(text="Fetching version information...")
            if not STATS_OFF:
                ttk.Checkbutton(
                    self.body, variable=self.stats_var, command=self.stats_toggled,
                    text="Send anonymous usage statistics (only: started / finished / failed,\n"
                         "your OS and the USB size range - no names, no drive name or serial)",
                ).pack(anchor="w", pady=(px(24), 0))
            self.nav(nxt=None)
            if self.manifest:
                self.show_manifest()
            else:
                threading.Thread(target=self.fetch_manifest, daemon=True).start()
                ping(self.stats_on, "opened")

        def stats_toggled(self):
            self.stats_on = bool(self.stats_var.get())

        def fetch_manifest(self):
            try:
                self.q.put(("manifest", load_manifest()))
            except Exception as e:
                self.q.put(("manifest_error", str(e)))

        def show_manifest(self):
            m = self.manifest
            size = f"{fmt_size(m['size'])} image. " if m.get("size") else ""
            self.info.config(text=f"{m.get('name', 'CarryOS')} {m.get('version', '')}\n"
                                  f"{size}The drive is read back and checked after writing.")
            self.nav(nxt=self.step_disk)

        # ---- step 2: choose USB
        def step_disk(self):
            self.heading(1, "Select a USB drive")
            self.label("Only drives connected over USB are listed.", gap=4)
            self.lb = DiskPicker(self.body, lambda: self.btn_next.state(["!disabled"]))
            self.lb.pack(anchor="w", pady=(px(12), px(10)))
            row = ttk.Frame(self.body)
            row.pack(fill="x")
            Button(row, text="Refresh list", command=self.refresh_disks).pack(side="left")
            ttk.Label(row, text="All data on the selected drive will be erased.", font=font(10, "bold"),
                      foreground="#ff8a80" if C["dark"] else "#b3261e").pack(side="right")
            self.nav(back=self.step_welcome, nxt=self.confirm_and_start, nxt_text="Write")
            self.btn_next.state(["disabled"])
            self.refresh_disks()

        def refresh_disks(self):
            self.config(cursor="watch")
            self.update_idletasks()
            try:
                self.disks = list_usb_disks()
            except Exception as e:
                self.disks = []
                messagebox.showerror(APP_TITLE, f"Could not list disks:\n{e}")
            self.config(cursor="")
            self.lb.fill_disks(self.disks)
            self.btn_next.state(["disabled"])

        def confirm_and_start(self):
            sel = self.lb.selected
            if sel is None or sel >= len(self.disks):
                return
            disk = self.disks[sel]
            need = self.manifest.get("size")
            if need and disk["size"] < need:
                messagebox.showerror(APP_TITLE, f"This USB drive is too small. At least {fmt_size(need)} is required.")
                return
            if not self.ask(
                f"Erase {disk['name']}?",
                f"{fmt_size(disk['size'])}  ·  {disk['path']}\n\n"
                "Everything on this USB drive will be permanently deleted.",
                "Erase and write",
            ):
                return
            self.step_write(disk)

        # ---- step 3: writing
        def step_write(self, disk):
            self.heading(2, "Writing your drive")
            self.label(f"{disk['name']}  ·  {fmt_size(disk['size'])}", gap=4)
            self.bar = BlockMap(self.body)
            self.bar.pack(anchor="w", pady=(px(8), 0))
            self.stats = Stats(self.body)
            self.stats.pack(anchor="w", pady=(px(8), 0))
            self.status = self.label("Preparing...", muted=False, size=11)
            self.label("Do not unplug the USB drive or close this window until the process is finished.")
            self.nav(close_text="Cancel")
            self.cancel.clear()
            self.busy = True
            threading.Thread(target=self.worker, args=(disk,), daemon=True).start()

        def worker(self, disk):
            emit = lambda *a: self.q.put(a)
            on = self.stats_on
            ping(on, "started")
            try:
                with keep_awake():
                    if IS_LINUX and not is_admin():
                        write_via_helper(disk, emit, self.cancel)
                    else:
                        write_image(self.manifest, disk, emit, self.cancel)
                ping(on, "done", f"/writer/done-usb/{usb_bucket(disk['size'])}")
                self.q.put(("done",))
            except Cancelled:
                ping(on, "cancelled")
                self.q.put(("error", "Cancelled. The contents of the USB drive are now corrupt; you will need to write it again."))
            except Exception as e:
                ping(on, "failed", f"/writer/failed-reason/{fail_category(e)}")
                self.q.put(("error", str(e)))

        def poll(self):
            try:
                while True:
                    msg = self.q.get_nowait()
                    kind = msg[0]
                    if kind == "manifest":
                        self.manifest = msg[1]
                        self.show_manifest()
                    elif kind == "manifest_error":
                        self.info.config(text=f"Could not get version information:\n{msg[1]}\n\nCheck your internet connection.")
                        self.nav(nxt=self.reload_manifest, nxt_text="Retry")
                    elif kind == "status":
                        self.status.config(text=msg[1])
                    elif kind == "progress":
                        self.bar.show(msg[1], "verify" if msg[2].startswith("Verifying") else "write")
                        self.show_progress(msg[1], msg[2])
                    elif kind == "done":
                        self.busy = False
                        self.step_done()
                        self.set_tray("Done")
                        if self.tray and self.state() == "withdrawn":
                            self.tray.notify("The USB drive was written and verified.")
                        elif self.state() == "iconic":
                            self.show_window()
                    elif kind == "error":
                        self.busy = False
                        self.set_tray("Ready")
                        self.show_window()  # a dialog on a hidden window can get lost
                        messagebox.showerror(APP_TITLE, msg[1])
                        self.step_disk()
                    elif kind == "show":
                        self.show_window()
                    elif kind == "tray_cancel" and self.busy:
                        self.show_window()
                        if self.ask("Cancel writing?", "The USB drive will be left corrupt.", "Cancel writing", "Keep writing"):
                            self.cancel.set()
                    elif kind == "quit":
                        if self.quit_app():
                            return  # the window is gone, stop polling
            except queue.Empty:
                pass
            self.after(100, self.poll)

        def reload_manifest(self):
            self.info.config(text="Fetching version information...")
            self.nav(nxt=None)
            threading.Thread(target=self.fetch_manifest, daemon=True).start()

        # ---- step 4: done
        def step_done(self):
            self.heading(3, "Your USB drive is ready")
            mark = canvas(self.body, px(64), px(64))
            mark.create_oval(2, 2, px(62), px(62), fill=C["ok"], outline="")
            mark.create_line(px(19), px(33), px(28), px(42), px(46), px(23), width=px(5),
                             fill=C["bg"], capstyle="round", joinstyle="round")
            mark.pack(anchor="w", pady=(px(14), px(4)))
            if IS_MAC:
                self.label("The USB drive was written, verified and ejected. You can unplug it now.")
            else:
                self.label("The USB drive was written and verified. You can safely remove it.")
            self.label("To use it, shut down the computer, plug in the drive and open the boot menu at startup. "
                       "The setup wizard will greet you on first boot.", muted=False, size=11)
            keys = canvas(self.body, px(584), px(48))
            for i, k in enumerate(("Option",) if IS_MAC else ("F12", "F10", "F2", "Esc")):
                x = px(i * 78)
                rrect(keys, x+1, px(4), x+px(66), px(44), px(8), fill=C["line"], outline="")
                rrect(keys, x+1, px(2), x+px(66), px(39), px(8), fill=C["card"], outline=C["line"])
                keys.create_text(x+px(33), px(20), text=k, fill=C["text"], font=font(11, "bold"))
            keys.pack(anchor="w", pady=(px(14), px(4)))
            self.label("Hold this key while a Mac starts." if IS_MAC else
                       "The key depends on your computer. Try them in this order.", gap=2)
            if IS_WIN:
                self.label("If Windows says you need to format the disk, click CANCEL.")
            if IS_MAC:
                self.label("If macOS says the disk is not readable, click 'Ignore' - do NOT click 'Initialize'.")
            self.nav(close_text="Close")

        # ---- progress, tray and window
        def set_tray(self, status):
            if self.tray:
                self.tray.update(status, self.busy)

        def show_progress(self, frac, text):
            phase = "verify" if text.startswith("Verifying") else "write"
            now = time.monotonic()
            if frac >= 0:
                if phase != self.eta_phase:
                    self.eta_phase, self.eta_start = phase, (now, frac)
                t0, f0 = self.eta_start
                line = "Checking what was written" if phase == "verify" else "Downloading and writing"
                if now - t0 > 8 and frac > f0:
                    self.stats.put(2, fmt_eta((1 - frac) * (now - t0) / (frac - f0))
                                   .replace(" left", "").replace("less than a minute", "< 1 min"))
                short = f"{'Verifying' if phase == 'verify' else 'Writing'} {frac * 100:.0f}%"
            else:
                line, short = text, "Writing"
            speed = re.search(r"([\d.]+) MB/s", text)
            self.stats.put(0, f"{speed.group(1)} MB/s" if speed else "—")
            if phase != getattr(self, "shown_phase", None):
                self.shown_phase = phase
                self.stats.put(2, "—")
            self.status.config(text=line)
            self.set_tray(short)

        def show_window(self):
            self.deiconify()
            self.lift()
            self.attributes("-topmost", True)
            self.after(200, lambda: self.attributes("-topmost", False))
            self.focus_force()

        def on_window_close(self):
            """The title-bar X keeps the program running wherever it can be brought back."""
            if self.tray:
                self.withdraw()
                if not self.hint_shown:
                    self.hint_shown = True
                    self.tray.notify("Still running here. Right-click the icon to quit.")
            elif IS_MAC:
                self.iconify()  # stays in the Dock
            elif IS_LINUX and self.state() != "iconic":
                self.iconify()  # stays in the taskbar; closing it from there quits
            else:
                self.quit_app()

        def quit_app(self):
            """Really exits. True if the window was destroyed."""
            if self.busy:
                self.show_window()
                if not self.ask("Cancel writing?", "Writing is in progress. The USB drive will be left corrupt.",
                                "Cancel writing", "Keep writing"):
                    return False
                self.cancel.set()
            if self.tray:
                self.tray.stop()
            self.destroy()
            return True

    App().mainloop()


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--helper":
        run_helper(sys.argv[2])
        return
    # Linux: the window runs unprivileged; only the write helper is elevated.
    if IS_LINUX or is_admin():
        run_gui()
        return
    if relaunch_elevated():
        return
    try:
        import tkinter as tk
        from tkinter import messagebox
        r = tk.Tk()
        r.withdraw()
        messagebox.showerror(APP_TITLE, "Administrator permission was not granted. It is required to write to the USB drive.")
    except Exception:
        print("Administrator permission is required.", file=sys.stderr)


if __name__ == "__main__":
    main()
