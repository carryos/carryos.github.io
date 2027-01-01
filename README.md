<div align="center">

<img src="assets/img/logo.png" alt="CarryOS" width="140">

# CarryOS

Bir USB belleğe sığan, şifreli ev dizinli, Debian 13 tabanlı taşınabilir Linux.<br>
A portable Debian 13 based Linux with an encrypted home directory, on a USB stick.

![Sürüm](https://img.shields.io/badge/CarryOS-1.0%20preview-orange)
![Writer](https://img.shields.io/badge/Writer-v1.2.0-blue)
![Base](https://img.shields.io/badge/Debian-13-a81d33)

[Website](https://carryos.github.io/) · [Download](https://github.com/carryos/carryos.github.io/releases/latest) · [Releases](https://github.com/carryos/carryos.github.io/releases) · [Discussions](https://github.com/carryos/carryos.github.io/discussions) · [Issues](https://github.com/carryos/carryos.github.io/issues)

[Türkçe](#türkçe) · [English](#english)

</div>

## CarryOS Writer

<p align="center">
<a href="assets/img/carryos-writer.png"><img src="assets/img/carryos-writer.png" alt="CarryOS Writer start screen" width="440"></a>
</p>
<p align="center">
<a href="assets/img/carryos-writer-usb.png"><img src="assets/img/carryos-writer-usb.png" alt="USB drive selection" width="300"></a>
<a href="assets/img/carryos-writer-write.png"><img src="assets/img/carryos-writer-write.png" alt="Writing progress" width="300"></a>
</p>

<!-- TODO: add desktop screenshot -->

## Türkçe

CarryOS’ta şifreli ev dizinin, masaüstün ve programların USB bellekle birlikte taşınır; ana bilgisayarın diskini kullanmaz.

> [!WARNING]
> CarryOS önizleme aşamasında. İlk açılış sihirbazı zaman zaman yanlış alarm verebilir ve her donanımda çalışacağı garanti değil. Emin olmadığın bir uyarı görürsen devam etme, metniyle birlikte [Issues](https://github.com/carryos/carryos.github.io/issues) sayfasından bildir.

### Özellikler

- LUKS2 (argon2id) ile şifrelenen ev dizini; sistem bölümleri şifreli değildir.
- İlk açılışta seçtiğin tek şifre hem hesabını hem şifreli depolamayı korur.
- Debian 13 tabanı, MATE masaüstü ve NetSurf tarayıcı.
- Ayarlar, belgeler ve kurulan programlar USB’de kalır.

### Kurulum

En az 16 GB bellek gerekir (USB 3.0 önerilir). **Yazma işlemi bellekteki her şeyi siler.**

1. [Releases](https://github.com/carryos/carryos.github.io/releases/latest) sayfasından CarryOS Writer’ı indir (Windows ve Linux).
2. Belleği seçip yazdır. Writer geçici imaj dosyası oluşturmadan yazar, ardından geri okuyup doğrular.
3. Bilgisayarı USB’den başlat (F12, F10, F9 veya Esc; Intel Mac’te Option).
4. İlk açılış sihirbazında kullanıcı adını ve şifreni belirle.

Writer’daki anonim kullanım istatistikleri varsayılan olarak açıktır; ayrıntılar [gizlilik sayfasında](https://carryos.github.io/pages/tr/privacy.html).

Elle kurulum için [carryos.img.gz](https://www.archive.org/download/carryos.img/carryos.img.gz) dosyasını indir, SHA-256 değerini [kurulum sayfasıyla](https://carryos.github.io/pages/tr/install.html) karşılaştır ve balenaEtcher, Rufus (DD modu) ya da `dd` ile yaz:

```bash
gunzip carryos.img.gz
sha256sum carryos.img
# sdX yerine kendi USB aygıtını yaz (lsblk ile kontrol et)
sudo dd if=carryos.img of=/dev/sdX bs=4M status=progress conv=fsync
```

### Uyumluluk

| Bileşen | Durum |
|---|---|
| x86-64 (64 bit) | Destekleniyor |
| UEFI (GPT) | Destekleniyor |
| Eski BIOS (MBR) | Deneysel |
| Secure Boot | Hazırlanıyor |
| Ağ (NetworkManager, Wi-Fi ve kablolu) | Destekleniyor |

### Sık sorulanlar

- **Bilgisayarımın diskine dokunur mu?** CarryOS ana diski kullanmaz; yine de yazarken doğru aygıtı seç.
- **Şifremi unutursam?** Şifreli ev dizini açılamaz, önemli dosyalarını yedekle.
- **Nasıl güncellerim?** `sudo apt update && sudo apt upgrade`

Belgeler: [Kurulum](https://carryos.github.io/pages/tr/install.html) · [Rehber](https://carryos.github.io/pages/tr/guide.html) · [Şifreleme](https://carryos.github.io/pages/tr/encryption.html) · [Sorun giderme](https://carryos.github.io/pages/tr/troubleshooting.html) · [Sürüm notları](https://carryos.github.io/pages/tr/changelog.html) · [Gizlilik](https://carryos.github.io/pages/tr/privacy.html)

## English

With CarryOS, your encrypted home directory, desktop and programs travel on a USB stick, and the host computer’s disk is not used.

> [!WARNING]
> CarryOS is a preview release. The first-boot wizard may sometimes show false positives, and it is not guaranteed to work on all hardware. If you see a warning you are unsure about, stop and report its exact text under [Issues](https://github.com/carryos/carryos.github.io/issues).

### Features

- Home directory encrypted with LUKS2 (argon2id); system partitions are not encrypted.
- One password, chosen on first boot, for both your account and the encrypted storage.
- Debian 13 base, MATE desktop and the NetSurf browser.
- Settings, documents and installed programs stay on the stick.

### Installation

You need a stick of at least 16 GB (USB 3.0 recommended). **Writing erases everything on it.**

1. Download CarryOS Writer for Windows or Linux from [Releases](https://github.com/carryos/carryos.github.io/releases/latest).
2. Select the stick and write it. Writer creates no temporary image file, then reads the stick back to verify it.
3. Boot from USB (F12, F10, F9 or Esc; Option on an Intel Mac).
4. Choose a username and password in the first-boot wizard.

Anonymous usage statistics in Writer are on by default; see the [privacy page](https://carryos.github.io/pages/privacy.html).

To install by hand, download [carryos.img.gz](https://www.archive.org/download/carryos.img/carryos.img.gz), compare its SHA-256 with the [install page](https://carryos.github.io/pages/install.html), and write it with balenaEtcher, Rufus (DD mode) or `dd`:

```bash
gunzip carryos.img.gz
sha256sum carryos.img
# replace sdX with your USB device (check with lsblk)
sudo dd if=carryos.img of=/dev/sdX bs=4M status=progress conv=fsync
```

### Compatibility

| Component | Status |
|---|---|
| x86-64 (64-bit) | Supported |
| UEFI (GPT) | Supported |
| Legacy BIOS (MBR) | Experimental |
| Secure Boot | In progress |
| Network (NetworkManager, Wi-Fi and wired) | Supported |

### FAQ

- **Does it touch my computer’s disk?** CarryOS does not use it; still, pick the right device when writing.
- **What if I forget my password?** The encrypted home cannot be opened, so keep backups.
- **How do I update it?** `sudo apt update && sudo apt upgrade`

Documentation: [Install](https://carryos.github.io/pages/install.html) · [Guide](https://carryos.github.io/pages/guide.html) · [Encryption](https://carryos.github.io/pages/encryption.html) · [Troubleshooting](https://carryos.github.io/pages/troubleshooting.html) · [Changelog](https://carryos.github.io/pages/changelog.html) · [Privacy](https://carryos.github.io/pages/privacy.html)

## Repository / Depo

This repository also holds the source of the website (plain HTML, CSS and JS, no build step; EN, TR, DE, ES). The site uses GoatCounter and Google AdSense.<br>
Bu depo web sitesinin de kaynağıdır.

```text
index.html    home page
pages/        subpages in four languages
assets/       styles, scripts, images, fonts
writer/       CarryOS Writer source
```

Local preview: `python3 -m http.server 8000`

## License / Lisans

See [LICENSE](LICENSE). The logos belong to the project owner; the fonts (Inter, Lora) are licensed under SIL OFL 1.1.<br>
Logolar proje sahibine aittir; yazı tipleri SIL OFL 1.1 lisanslıdır.
