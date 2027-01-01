"""CI: copies the version from the pushed tag (v1.2.3) into the sources before building."""
import os, re, sys

ref = os.environ.get("GITHUB_REF", "")
if not ref.startswith("refs/tags/v"):
    sys.exit(0)  # manual run: keep the version that is in the code
version = ref[len("refs/tags/v"):]
m = re.fullmatch(r"(\d+(?:\.\d+){0,3})(-[0-9A-Za-z.]+)?", version)
if not m:
    sys.exit("Tag must look like v1.2.3 or v1.2.3-beta1, got: " + version)
nums = (m.group(1).split(".") + ["0"] * 3)[:4]


def edit(path, pattern, repl):
    with open(path, encoding="utf-8") as f:
        text, n = re.subn(pattern, repl, f.read())
    if not n:
        sys.exit(f"Version line not found in {path}")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


edit("carryos_writer.py", r'APP_VERSION = "[^"]*"', f'APP_VERSION = "{version}"')
edit("windows_version.txt", r"(filevers|prodvers)=\([^)]*\)", rf"\1=({', '.join(nums)})")
edit("windows_version.txt", r"('(?:File|Product)Version', )'[^']*'", rf"\g<1>'{'.'.join(nums)}'")
print("Version set to", version)
