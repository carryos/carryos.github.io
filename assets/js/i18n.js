/* English is in the HTML; tr, de and es are below. */
window.CARRY_I18N = {
  "en": {
    "wr.h": "CarryOS Writer",
    "wr.ver": "Current version: v1.2.0 · Windows and Linux",
    "wr.p": "A four-step wizard that puts CarryOS on your USB drive.",
    "wr.l1": "Steps: Start → USB drive → Write → Finish",
    "wr.l2": "Writes straight to the USB drive, without a temporary image file",
    "wr.l3": "Reads the drive back and verifies it after writing",
    "wr.l4": "Writes CarryOS 1.0 (15.0 GB image)",
    "wr.l5": "Anonymous usage statistics are optional (on by default)",
    "wr.get": "Get CarryOS Writer",
    "wr.guide": "Installation guide",
    "wr.a1": "CarryOS Writer start screen showing CarryOS 1.0",
    "wr.a2": "CarryOS Writer USB drive selection screen",
    "wr.a3": "CarryOS Writer writing progress screen",
    "wr.c": "Screenshots: start, drive selection and writing. Click to enlarge.",
    "nav.why": "Idea",
    "nav.features": "Features",
    "nav.how": "Install",
    "nav.inside": "Inside the USB",
    "nav.compat": "Compatibility",
    "nav.faq": "FAQ",
    "nav.download": "Download",
    "ad.label": "Advertisement",
    "hero.eyebrow": "Preview release · Based on Debian 13",
    "hero.title": "<span class=\"line\"><span>Your computer,</span></span><span class=\"line\"><span class=\"serif grad\">in your pocket.</span></span>",
    "hero.lead": "CarryOS is a portable Linux that fits on a USB stick. Your encrypted home folder, desktop and apps come with you — boot it on any computer and it becomes yours.",
    "hero.cta1": "Get CarryOS Writer",
    "hero.cta2": "View on GitHub",
    "hero.f1": "Base",
    "hero.f2": "Encrypted home",
    "hero.f3": "Desktop",
    "hero.scroll": "Scroll",
    "why.k": "Idea",
    "why.text": "Computers are temporary. Your desktop isn't. CarryOS encrypts your home folder and puts it in your pocket. Wherever you boot it, that machine becomes yours.",
    "feat.k": "Features",
    "feat.h": "A tiny stick, <em class=\"serif grad\">a complete</em> desktop.",
    "feat.sub": "Every part serves one idea: your data stays with you, stays safe, and is ready the moment you boot.",
    "c1.t": "Encrypted home folder",
    "c1.p": "Your files are encrypted on the stick with LUKS2 (argon2id). Without your password, the drive is nothing but meaningless data.",
    "c1.tag": "unlocked at boot",
    "c2.t": "One password, one wizard",
    "c2.p": "On first boot you pick a username and a password. That password becomes your account password and also protects your encrypted storage.",
    "c3.t": "Debian 13 base",
    "c3.p": "A rock-solid, mature foundation. Thousands of packages, one apt command away.",
    "c4.t": "MATE",
    "c4.p": "A familiar desktop known for its classic layout and light resource use.",
    "c5.t": "Travels with you",
    "c5.p": "Your settings, documents and installed programs stay on the stick. It doesn't use the host computer's disk.",
    "c6.t": "UEFI and legacy BIOS",
    "c6.p": "Ready for UEFI computers via GPT. Support for older BIOS machines is a work in progress.",
    "c6.tag": "BIOS · experimental",
    "c7.t": "Light browser, full package archive",
    "c7.p": "Web access out of the box with NetSurf. Need a fuller browser? Install one with apt.",
    "how.k": "Install",
    "how.h": "How to install?",
    "s1.t": "Get CarryOS Writer",
    "s1.p": "Download the app for Windows or Linux from GitHub Releases.",
    "s2.t": "Write the stick",
    "s2.p": "Pick a USB stick of at least 16 GB. Writer downloads the image, writes it and verifies it.",
    "s3.t": "Boot from USB",
    "s3.p": "Open the boot menu at startup (F12, F10, Esc; Option on a Mac) and choose the stick.",
    "s4.t": "Finish the wizard",
    "s4.p": "Choose a username and password. Your encrypted storage is prepared and the login screen appears.",
    "code.t": "Linux / macOS",
    "code.copy": "Copy",
    "code.c1": "# manual way: unpack, then compare the checksum",
    "code.c2": "# write to the stick (replace sdX with your device)",
    "code.warn": "<b>Careful:</b> replace /dev/sdX with your own USB device (check with lsblk). dd erases the entire target device.",
    "in.k": "Inside the USB",
    "in.h": "How is the stick <em class=\"serif grad\">divided?</em>",
    "in.sub": "Example layout on a 64 GB stick. The encrypted home takes all the remaining space. Tap a partition to see what it does.",
    "fb.k": "First boot",
    "fb.h": "Type your password, <em class=\"serif grad\">the rest is automatic.</em>",
    "fb.p": "The wizard helps you get online, sets up your account and creates the encrypted storage with your password. From then on you sign in with the same password.",
    "fb.note": "The flow on the right is a simplified illustration, not the actual wizard screen.",
    "co.k": "Compatibility",
    "co.h": "Where does it <em class=\"serif grad\">run?</em>",
    "co.a": "Architecture",
    "co.ok": "Supported",
    "co.uefi": "Modern computers",
    "co.bios": "Older computers",
    "co.exp": "Experimental",
    "co.plan": "In progress",
    "co.net": "Network",
    "co.netv": "NetworkManager · Wi-Fi and wired",
    "co.usb": "Storage",
    "co.usbv": "16 GB or more · USB 3.0 recommended",
    "co.rec": "Recommended",
    "co.note": "Hardware varies enormously; we can't guarantee anything before you try it on your own machine. If you hit a problem, report it on GitHub.",
    "faq.k": "FAQ",
    "faq.h": "Things people <em class=\"serif grad\">ask.</em>",
    "q1.q": "Will it harm my computer's disk?",
    "q1.a": "CarryOS boots from the USB and installs itself onto the USB; it doesn't use the main disk. Still, pick the right device when writing the image: writing erases the entire target device.",
    "q2.q": "What if I forget my password?",
    "q2.a": "The encrypted home folder can't be opened without the password — that's the whole point of encryption. Keep separate backups of anything important.",
    "q3.q": "Which USB stick should I get?",
    "q3.a": "At least 16 GB, preferably USB 3.0 or faster. On sticks with slow write speeds, writing the image and the first setup can take a long time.",
    "q4.q": "Will it boot on every computer?",
    "q4.a": "It's meant to boot on most 64-bit UEFI computers. Older BIOS machines and some Macs may behave differently; see the Compatibility section.",
    "q5.q": "How do I update it or install new programs?",
    "q5.a": "It's Debian-based, so <code>sudo apt update &amp;&amp; sudo apt upgrade</code> in a terminal is enough. For new programs use <code>sudo apt install</code>.",
    "q6.q": "Where are the license and source code?",
    "q6.a": "CarryOS is MIT licensed. The source is on <a href=\"https://github.com/carryos/carryos.github.io\">GitHub</a>.",
    "dl.k": "Download",
    "dl.h": "Put it in your <em class=\"serif grad\">pocket.</em>",
    "dl.v": "Version",
    "dl.s": "Size",
    "dl.a": "Architecture",
    "ft.tag": "Your computer, in your pocket.",
    "ft.rel": "Release notes"
  },
  "dyn": {
    "tr": {
      "copy": "Kopyala",
      "copied": "Kopyalandı ✓",
      "files": [
        "~/belgeler/tez.odt",
        "~/fotoğraflar/2026/",
        "~/.ssh/id_ed25519",
        "~/projeler/carryos/",
        "~/.config/mate/"
      ],
      "usb": [
        {
          "n": "bios_grub",
          "s": "1 MB · ham",
          "p": "Eski BIOS'lu bilgisayarlarda GRUB'un çekirdeği burada durur. UEFI'de kullanılmaz."
        },
        {
          "n": "EFI (ESP)",
          "s": "512 MB · FAT32",
          "p": "UEFI'li bilgisayarların okuduğu önyükleme bölümü. Açılışı buradaki dosyalar başlatır."
        },
        {
          "n": "Sistem",
          "s": "≈ 13,5 GB · ext4",
          "p": "Debian 13 ve MATE masaüstü burada yaşar. apt ile kurduğun programlar da bu bölüme yazılır."
        },
        {
          "n": "Şifreli ev",
          "s": "kalan alan · LUKS2 + ext4",
          "p": "Belgelerin, fotoğrafların, ayarların. İlk açılışta sihirbaz belleğin kalan alanından oluşturur; şifren olmadan açılamaz."
        }
      ],
      "term": [
        {
          "t": "cmd",
          "x": "carryos-firstboot"
        },
        {
          "t": "ok",
          "x": "Ağ bağlantısı bulundu (Wi-Fi)"
        },
        {
          "t": "ask",
          "x": "Kullanıcı adı ›",
          "v": "kullanici"
        },
        {
          "t": "ask",
          "x": "Şifre ›",
          "v": "••••••••••"
        },
        {
          "t": "out",
          "x": "Depolama alanın oluşturuluyor…"
        },
        {
          "t": "bar"
        },
        {
          "t": "ok",
          "x": "Şifreli ev hazır  →  /home"
        },
        {
          "t": "ok",
          "x": "Hesap oluşturuldu"
        },
        {
          "t": "d",
          "x": "Giriş ekranına geçiliyor…"
        }
      ]
    },
    "en": {
      "copy": "Copy",
      "copied": "Copied ✓",
      "files": [
        "~/documents/thesis.odt",
        "~/photos/2026/",
        "~/.ssh/id_ed25519",
        "~/projects/carryos/",
        "~/.config/mate/"
      ],
      "usb": [
        {
          "n": "bios_grub",
          "s": "1 MB · raw",
          "p": "On older BIOS computers, GRUB's core image lives here. Not used on UEFI."
        },
        {
          "n": "EFI (ESP)",
          "s": "512 MB · FAT32",
          "p": "The boot partition UEFI computers read. The files here start the boot process."
        },
        {
          "n": "System",
          "s": "≈ 13.5 GB · ext4",
          "p": "Debian 13 and the MATE desktop live here. Programs you install with apt are written to this partition too."
        },
        {
          "n": "Encrypted home",
          "s": "remaining space · LUKS2 + ext4",
          "p": "Your documents, photos, settings. The wizard creates it from the rest of the stick on first boot; it can't be opened without your password."
        }
      ],
      "term": [
        {
          "t": "cmd",
          "x": "carryos-firstboot"
        },
        {
          "t": "ok",
          "x": "Network found (Wi-Fi)"
        },
        {
          "t": "ask",
          "x": "Username ›",
          "v": "user"
        },
        {
          "t": "ask",
          "x": "Password ›",
          "v": "••••••••••"
        },
        {
          "t": "out",
          "x": "Creating your storage…"
        },
        {
          "t": "bar"
        },
        {
          "t": "ok",
          "x": "Encrypted home ready  →  /home"
        },
        {
          "t": "ok",
          "x": "Account created"
        },
        {
          "t": "d",
          "x": "Switching to the login screen…"
        }
      ]
    },
    "de": {
      "copy": "Kopieren",
      "copied": "Kopiert ✓",
      "files": [
        "~/dokumente/arbeit.odt",
        "~/fotos/2026/",
        "~/.ssh/id_ed25519",
        "~/projects/carryos/",
        "~/.config/mate/"
      ],
      "usb": [
        {
          "n": "bios_grub",
          "s": "1 MB · raw",
          "p": "Bei altem BIOS liegt hier das GRUB-Kernimage. Unter UEFI ungenutzt."
        },
        {
          "n": "EFI (ESP)",
          "s": "512 MB · FAT32",
          "p": "Die Boot-Partition, die UEFI-Rechner lesen."
        },
        {
          "n": "System",
          "s": "≈ 13.5 GB · ext4",
          "p": "Hier liegen Debian 13, MATE und per apt installierte Programme."
        },
        {
          "n": "Verschlüsseltes Home",
          "s": "restlicher Platz · LUKS2 + ext4",
          "p": "Deine Dokumente, Fotos und Einstellungen. Ohne Passwort nicht lesbar."
        }
      ],
      "term": [
        {
          "t": "cmd",
          "x": "carryos-firstboot"
        },
        {
          "t": "ok",
          "x": "Netzwerk gefunden (WLAN)"
        },
        {
          "t": "ask",
          "x": "Benutzername ›",
          "v": "user"
        },
        {
          "t": "ask",
          "x": "Passwort ›",
          "v": "••••••••••"
        },
        {
          "t": "out",
          "x": "Speicher wird erstellt…"
        },
        {
          "t": "bar"
        },
        {
          "t": "ok",
          "x": "Verschlüsseltes Home bereit  →  /home"
        },
        {
          "t": "ok",
          "x": "Konto erstellt"
        },
        {
          "t": "d",
          "x": "Wechsel zur Anmeldung…"
        }
      ]
    },
    "es": {
      "copy": "Copiar",
      "copied": "Copiado ✓",
      "files": [
        "~/documentos/tesis.odt",
        "~/fotos/2026/",
        "~/.ssh/id_ed25519",
        "~/projects/carryos/",
        "~/.config/mate/"
      ],
      "usb": [
        {
          "n": "bios_grub",
          "s": "1 MB · raw",
          "p": "En equipos con BIOS antiguo aquí vive el núcleo de GRUB. No se usa con UEFI."
        },
        {
          "n": "EFI (ESP)",
          "s": "512 MB · FAT32",
          "p": "La partición de arranque que leen los equipos UEFI."
        },
        {
          "n": "Sistema",
          "s": "≈ 13.5 GB · ext4",
          "p": "Aquí están Debian 13, MATE y los programas instalados con apt."
        },
        {
          "n": "Carpeta cifrada",
          "s": "espacio restante · LUKS2 + ext4",
          "p": "Tus documentos, fotos y ajustes. No se abre sin tu contraseña."
        }
      ],
      "term": [
        {
          "t": "cmd",
          "x": "carryos-firstboot"
        },
        {
          "t": "ok",
          "x": "Red encontrada (Wi-Fi)"
        },
        {
          "t": "ask",
          "x": "Usuario ›",
          "v": "user"
        },
        {
          "t": "ask",
          "x": "Contraseña ›",
          "v": "••••••••••"
        },
        {
          "t": "out",
          "x": "Creando tu almacenamiento…"
        },
        {
          "t": "bar"
        },
        {
          "t": "ok",
          "x": "Carpeta cifrada lista  →  /home"
        },
        {
          "t": "ok",
          "x": "Cuenta creada"
        },
        {
          "t": "d",
          "x": "Pasando al inicio de sesión…"
        }
      ]
    }
  },
  "meta": {
    "tr": {
      "title": "CarryOS — Bilgisayarın, cebinde.",
      "desc": "CarryOS: bir USB belleğe sığan, şifreli ev dizinli, Debian 13 tabanlı taşınabilir Linux. Tak, aç, kendi masaüstünü kullan."
    },
    "en": {
      "title": "CarryOS — Your computer, in your pocket.",
      "desc": "CarryOS: a portable, Debian 13-based Linux with an encrypted home folder that fits on a USB stick. Plug in, boot, use your own desktop."
    },
    "de": {
      "title": "CarryOS — Dein Computer, in der Tasche.",
      "desc": "Tragbares Linux auf Debian-13-Basis mit verschlüsseltem Home-Ordner für den USB-Stick."
    },
    "es": {
      "title": "CarryOS — Tu ordenador, en el bolsillo.",
      "desc": "Linux portátil basado en Debian 13 con carpeta personal cifrada en una memoria USB."
    }
  },
  "tr": {
    "wr.h": "CarryOS Writer",
    "wr.ver": "Güncel sürüm: v1.2.0 · Windows ve Linux",
    "wr.p": "CarryOS’u USB belleğine yazan dört adımlı bir sihirbaz.",
    "wr.l1": "Adımlar: Start → USB drive → Write → Finish",
    "wr.l2": "Geçici imaj dosyası oluşturmadan doğrudan USB’ye yazar",
    "wr.l3": "Yazdıktan sonra belleği geri okuyup doğrular",
    "wr.l4": "CarryOS 1.0’ı yazar (15.0 GB imaj)",
    "wr.l5": "Anonim kullanım istatistikleri isteğe bağlıdır (varsayılan olarak açık)",
    "wr.get": "CarryOS Writer’ı indir",
    "wr.guide": "Kurulum rehberi",
    "wr.a1": "CarryOS 1.0’ı gösteren CarryOS Writer başlangıç ekranı",
    "wr.a2": "CarryOS Writer USB bellek seçme ekranı",
    "wr.a3": "CarryOS Writer yazma ilerleme ekranı",
    "wr.c": "Ekran görüntüleri: başlangıç, bellek seçimi ve yazma. Büyütmek için tıkla.",
    "nav.why": "Fikir",
    "nav.features": "Özellikler",
    "nav.how": "Kurulum",
    "nav.inside": "USB'nin içi",
    "nav.compat": "Uyumluluk",
    "nav.faq": "SSS",
    "nav.download": "İndir",
    "hero.eyebrow": "Önizleme sürümü · Debian 13 tabanlı",
    "hero.title": "<span class=\"line\"><span>Bilgisayarın,</span></span><span class=\"line\"><span class=\"serif grad\">cebinde.</span></span>",
    "hero.lead": "CarryOS, bir USB belleğe sığan taşınabilir bir Linux. Şifreli ev dizinin, masaüstün ve programların seninle gelir; hangi bilgisayarda açarsan orası senin olur.",
    "hero.cta1": "CarryOS Writer'ı indir",
    "hero.cta2": "GitHub'da incele",
    "hero.f1": "Taban",
    "hero.f2": "Şifreli ev",
    "hero.f3": "Masaüstü",
    "hero.scroll": "Kaydır",
    "why.text": "Bilgisayarlar geçici, masaüstün değil. CarryOS ev dizinini şifreler ve cebine koyar. Hangi makinede açarsan, orası senin bilgisayarın olur.",
    "feat.h": "Küçük bir bellek, <em class=\"serif grad\">tam bir</em> masaüstü.",
    "feat.sub": "Her parça tek bir fikre hizmet ediyor: verin yanında olsun, güvende kalsın, açtığın anda hazır olsun.",
    "c1.t": "Şifreli ev dizini",
    "c1.p": "Dosyaların USB'de LUKS2 ile şifrelenir (argon2id). Şifren olmadan bellek, anlamsız bir veri yığınından başka bir şey değildir.",
    "c1.tag": "açılışta açılır",
    "c2.t": "Tek şifre, tek sihirbaz",
    "c2.p": "İlk açılışta kullanıcı adını ve şifreni seçersin. Girdiğin şifre hem hesabın olur hem şifreli depolamanı korur.",
    "c3.t": "Debian 13 tabanı",
    "c3.p": "Köklü ve kararlı bir temel. Binlerce paket, apt ile bir komut uzağında.",
    "c4.t": "MATE",
    "c4.p": "Klasik düzeni ve düşük kaynak kullanımıyla bilinen, tanıdık bir masaüstü.",
    "c5.t": "Seninle taşınır",
    "c5.p": "Ayarların, belgelerin ve kurduğun programlar USB'de kalır. Ana bilgisayarın diskini kullanmaz.",
    "c6.t": "UEFI ve eski BIOS",
    "c6.p": "GPT ile UEFI'li bilgisayarlar için hazır. Eski BIOS'lu makineler için destek üzerinde çalışılıyor.",
    "c6.tag": "BIOS · deneysel",
    "c7.t": "Hafif tarayıcı, tam paket deposu",
    "c7.p": "NetSurf ile kutudan çıkar çıkmaz web. Daha kapsamlı bir tarayıcı mı gerekiyor? apt ile kur.",
    "ad.label": "Reklam",
    "how.h": "Nasıl kurulur?",
    "s1.t": "CarryOS Writer'ı indir",
    "s1.p": "Windows veya Linux uygulamasını GitHub Releases sayfasından indir.",
    "s2.t": "USB'ye yaz",
    "s2.p": "En az 16 GB bir bellek seç. Writer imajı indirir, yazar ve doğrular.",
    "s3.t": "USB'den başlat",
    "s3.p": "Bilgisayarı açarken boot menüsünü aç (F12, F10, Esc; Mac'te Option) ve belleği seç.",
    "s4.t": "Sihirbazı tamamla",
    "s4.p": "Kullanıcı adı ve şifreni seç. Şifreli depolaman hazırlanır, giriş ekranı gelir.",
    "code.t": "Linux / macOS",
    "code.copy": "Kopyala",
    "code.c1": "# elle kurulum: aç, sonra sağlama toplamını karşılaştır",
    "code.c2": "# belleğe yaz (sdX yerine kendi aygıtını yaz)",
    "code.warn": "<b>Dikkat:</b> /dev/sdX yerine kendi USB aygıtını yaz (lsblk ile bak). dd, hedef aygıtın tamamını siler.",
    "in.h": "Bellek <em class=\"serif grad\">nasıl</em> bölünüyor?",
    "in.sub": "64 GB'lık bir bellekte örnek yerleşim. Şifreli ev, kalan tüm alanı alır. Bir bölüme dokun, ne işe yaradığını gör.",
    "fb.h": "Şifreni yaz, <em class=\"serif grad\">gerisi otomatik.</em>",
    "fb.p": "Sihirbaz ağa bağlanmana yardım eder, hesabını kurar ve şifreli depolamayı senin şifrenle oluşturur. Bir daha her açılışta aynı şifreyle girersin.",
    "fb.note": "Yandaki akış sadeleştirilmiş bir ilüstrasyondur; gerçek sihirbaz ekranı değildir.",
    "co.h": "Nerede <em class=\"serif grad\">çalışır?</em>",
    "co.a": "Mimari",
    "co.ok": "Destekli",
    "co.uefi": "Modern bilgisayarlar",
    "co.bios": "Eski bilgisayarlar",
    "co.exp": "Deneysel",
    "co.plan": "Hazırlanıyor",
    "co.net": "Ağ",
    "co.netv": "NetworkManager · Wi-Fi ve kablolu",
    "co.usb": "Bellek",
    "co.usbv": "En az 16 GB · USB 3.0 önerilir",
    "co.rec": "Önerilen",
    "co.note": "Donanım çok çeşitli; kendi makinende denemeden garanti veremeyiz. Sorun yaşarsan GitHub'da bildir.",
    "faq.h": "Merak <em class=\"serif grad\">edilenler.</em>",
    "q1.q": "Bilgisayarımın diskine zarar verir mi?",
    "q1.a": "CarryOS USB'den açılır ve sistemi USB'ye kurar; ana diski kullanmaz. Yine de belleğe yazarken doğru aygıtı seç: yazma işlemi hedef aygıtın tamamını siler.",
    "q2.q": "Şifremi unutursam ne olur?",
    "q2.a": "Şifreli ev dizini şifre olmadan açılamaz; şifrelemenin amacı bu. Önemli dosyalarını ayrıca yedekle.",
    "q3.q": "Hangi USB belleği almalıyım?",
    "q3.a": "En az 16 GB, tercihen USB 3.0 ve üzeri. Yazma hızı düşük belleklerde imajı yazmak ve ilk kurulum uzun sürebilir.",
    "q4.q": "Her bilgisayarda açılır mı?",
    "q4.a": "UEFI'li çoğu 64 bit bilgisayarda açılması hedeflenir. Eski BIOS'lu makineler ve bazı Mac'ler farklı davranabilir; Uyumluluk bölümüne bak.",
    "q5.q": "Programları nasıl güncellerim ya da yenilerini kurarım?",
    "q5.a": "Debian tabanlı olduğu için terminalde <code>sudo apt update &amp;&amp; sudo apt upgrade</code> yeterli. Yeni programlar için <code>sudo apt install</code>.",
    "q6.q": "Lisans ve kaynak kodu nerede?",
    "q6.a": "CarryOS MIT lisanslıdır. Kaynak kodu <a href=\"https://github.com/carryos/carryos.github.io\">GitHub'da</a>.",
    "dl.h": "Cebine <em class=\"serif grad\">koy.</em>",
    "dl.v": "Sürüm",
    "dl.s": "Boyut",
    "dl.a": "Mimari",
    "ft.tag": "Bilgisayarın, cebinde.",
    "ft.rel": "Sürüm notları",
    "how.win": "<li><div><h3>CarryOS Writer'ı indir</h3><p>Windows uygulamasını <a href=\"https://github.com/carryos/carryos.github.io/releases/latest\">GitHub Releases</a> sayfasından indir. SmartScreen uyarırsa Daha fazla bilgi, sonra Yine de çalıştır.</p></div></li><li><div><h3>USB'ye yaz</h3><p>16 GB veya üzeri belleği tak ve seç. İçindeki her şey silinir.</p></div></li><li><div><h3>USB'den başlat</h3><p>Yeniden başlatırken F12, F10, F9 ya da Esc'ye bas ve USB'yi seç.</p></div></li><li><div><h3>Sihirbazı tamamla</h3><p>Kullanıcı adı ve şifre seç. Şifreli ev dizinin oluşturulur.</p></div></li>",
    "how.lin": "<li><div><h3>CarryOS Writer'ı indir</h3><p>AppImage dosyasını <a href=\"https://github.com/carryos/carryos.github.io/releases/latest\">GitHub Releases</a> sayfasından indir ve çalıştırma izni ver.</p></div></li><li><div><h3>USB'ye yaz</h3><p>Writer'da belleğini seç ya da aşağıdaki komutları kullan.</p></div></li><li><div><h3>USB'den başlat</h3><p>Yeniden başlatırken F12, F10, F9 ya da Esc'ye bas ve USB'yi seç.</p></div></li><li><div><h3>Sihirbazı tamamla</h3><p>Kullanıcı adı ve şifre seç. Şifreli ev dizinin oluşturulur.</p></div></li>",
    "how.mac": "<li><div><h3>Writer'ı kaynaktan çalıştır</h3><p>macOS uygulaması duraklatıldı. Depodan python3 writer/carryos_writer.py çalıştır ya da aşağıdaki komutları kullan.</p></div></li><li><div><h3>USB'ye yaz</h3><p>16 GB veya üzeri bellek kullan, aygıt adını iki kez kontrol et.</p></div></li><li><div><h3>Intel Mac'te başlat</h3><p>Açarken Option tuşunu basılı tut. Apple Silicon Mac'ler bu x86-64 imajı başlatamaz.</p></div></li><li><div><h3>Sihirbazı tamamla</h3><p>Kullanıcı adı ve şifre seç. Şifreli ev dizinin oluşturulur.</p></div></li>",
    "how.full": "Kurulum rehberinin tamamını oku",
    "hero.guide": "Rehber",
    "g.h": "Başlamadan önce oku",
    "g.0t": "USB belleğe kurulum",
    "g.0p": "İmajı doğrula, Windows, Linux ya da macOS'ta yaz ve başlat.",
    "g.1t": "LUKS2 şifreleme neyi korur?",
    "g.1p": "Neyi korur, neyi korumaz ve nasıl yedek alınır.",
    "g.2t": "USB açılmıyorsa",
    "g.2p": "Boot tuşları, Secure Boot, eski BIOS ve Wi-Fi.",
    "ft.guide": "Rehber",
    "ft.about": "Hakkında",
    "ft.contact": "İletişim",
    "ft.privacy": "Gizlilik",
    "ft.terms": "Koşullar",
    "dl.manual": "SHA-256 ve elle kurulum"
  },
  "de": {
    "wr.h": "CarryOS Writer",
    "wr.ver": "Aktuelle Version: v1.2.0 · Windows und Linux",
    "wr.p": "Ein Assistent in vier Schritten, der CarryOS auf deinen USB-Stick schreibt.",
    "wr.l1": "Schritte: Start → USB drive → Write → Finish",
    "wr.l2": "Schreibt direkt auf den Stick, ohne temporäre Image-Datei",
    "wr.l3": "Liest den Stick nach dem Schreiben zurück und prüft ihn",
    "wr.l4": "Schreibt CarryOS 1.0 (15,0-GB-Image)",
    "wr.l5": "Anonyme Nutzungsstatistik ist optional (standardmäßig aktiv)",
    "wr.get": "CarryOS Writer herunterladen",
    "wr.guide": "Installationsanleitung",
    "wr.a1": "Startbildschirm von CarryOS Writer mit CarryOS 1.0",
    "wr.a2": "USB-Stick-Auswahl in CarryOS Writer",
    "wr.a3": "Schreibfortschritt in CarryOS Writer",
    "wr.c": "Screenshots: Start, Laufwerksauswahl und Schreiben. Zum Vergrößern klicken.",
    "hero.guide": "Anleitung",
    "nav.how": "Installation",
    "nav.why": "Idee",
    "nav.features": "Funktionen",
    "nav.inside": "Im USB-Stick",
    "nav.compat": "Kompatibilität",
    "nav.faq": "FAQ",
    "nav.download": "Download",
    "hero.eyebrow": "Vorschauversion · Basiert auf Debian 13",
    "hero.title": "<span class=\"line\"><span>Dein Computer,</span></span><span class=\"line\"><span class=\"serif grad\">in der Tasche.</span></span>",
    "hero.lead": "CarryOS ist ein tragbares Linux, das auf einen USB-Stick passt. Dein verschlüsselter Home-Ordner, Desktop und Programme kommen mit. Starte es an einem Computer und er gehört dir.",
    "hero.cta1": "CarryOS Writer holen",
    "hero.f1": "Basis",
    "hero.f2": "Verschlüsseltes Home",
    "hero.f3": "Desktop",
    "hero.scroll": "Scrollen",
    "how.h": "Wie installiert man es?",
    "code.t": "Linux / macOS",
    "code.copy": "Kopieren",
    "code.c1": "# manuell: entpacken, dann Prüfsumme vergleichen",
    "code.c2": "# auf den Stick schreiben (sdX durch dein Gerät ersetzen)",
    "code.warn": "<b>Achtung:</b> Ersetze /dev/sdX durch deinen USB-Stick (mit lsblk prüfen). dd löscht das gesamte Zielgerät.",
    "how.full": "Zur vollständigen Anleitung",
    "why.text": "Computer sind austauschbar, dein Desktop nicht. CarryOS verschlüsselt deinen Home-Ordner und steckt ihn in deine Tasche. Wo du es startest, wird der Rechner zu deinem.",
    "feat.h": "Ein kleiner Stick, <em class=\"serif grad\">ein ganzer</em> Desktop.",
    "feat.sub": "Alles dient einer Idee: Deine Daten bleiben bei dir, sicher und beim Start bereit.",
    "c1.t": "Verschlüsselter Home-Ordner",
    "c1.p": "Deine Dateien werden auf dem Stick mit LUKS2 (argon2id) verschlüsselt. Ohne Passwort sind sie nur unlesbare Daten.",
    "c1.tag": "beim Start entsperrt",
    "c2.t": "Ein Passwort, ein Assistent",
    "c2.p": "Beim ersten Start wählst du Benutzername und Passwort. Es schützt dein Konto und deinen verschlüsselten Speicher.",
    "c3.t": "Debian-13-Basis",
    "c3.p": "Ein solides, bewährtes Fundament. Tausende Pakete, nur einen apt-Befehl entfernt.",
    "c4.t": "MATE",
    "c4.p": "Ein vertrauter Desktop mit klassischem Aufbau und geringem Ressourcenbedarf.",
    "c5.t": "Reist mit dir",
    "c5.p": "Einstellungen, Dokumente und Programme bleiben auf dem Stick. Die Festplatte des Rechners wird nicht genutzt.",
    "c6.t": "UEFI und altes BIOS",
    "c6.p": "Bereit für UEFI-Rechner mit GPT. An der Unterstützung für altes BIOS wird noch gearbeitet.",
    "c6.tag": "BIOS · experimentell",
    "c7.t": "Leichter Browser, volles Paketarchiv",
    "c7.p": "Mit NetSurf sofort im Web. Mehr gewünscht? Installiere einen Browser mit apt.",
    "ad.label": "Werbung",
    "in.h": "Wie ist der Stick <em class=\"serif grad\">aufgeteilt?</em>",
    "in.sub": "Beispiel für einen 64-GB-Stick. Das verschlüsselte Home nutzt den restlichen Platz. Tippe auf eine Partition.",
    "fb.h": "Passwort eingeben, <em class=\"serif grad\">der Rest läuft automatisch.</em>",
    "fb.p": "Der Assistent verbindet dich, richtet dein Konto ein und erstellt den verschlüsselten Speicher. Danach meldest du dich mit demselben Passwort an.",
    "fb.note": "Der Ablauf rechts ist eine vereinfachte Darstellung, nicht der echte Assistent.",
    "co.h": "Wo läuft <em class=\"serif grad\">es?</em>",
    "co.a": "Architektur",
    "co.ok": "Unterstützt",
    "co.uefi": "Moderne Rechner",
    "co.bios": "Ältere Rechner",
    "co.exp": "Experimentell",
    "co.plan": "In Arbeit",
    "co.net": "Netzwerk",
    "co.netv": "NetworkManager · WLAN und Kabel",
    "co.usb": "Speicher",
    "co.usbv": "Ab 16 GB · USB 3.0 empfohlen",
    "co.rec": "Empfohlen",
    "co.note": "Hardware ist sehr verschieden; ohne Test auf deinem Rechner können wir nichts garantieren. Probleme bitte auf GitHub melden.",
    "faq.h": "Häufige <em class=\"serif grad\">Fragen.</em>",
    "q1.q": "Schadet es meiner Festplatte?",
    "q1.a": "CarryOS startet vom USB-Stick und nutzt die interne Festplatte nicht. Wähle beim Schreiben trotzdem das richtige Gerät: Es wird komplett gelöscht.",
    "q2.q": "Und wenn ich mein Passwort vergesse?",
    "q2.a": "Ohne Passwort lässt sich das verschlüsselte Home nicht öffnen. Sichere wichtige Dateien separat.",
    "q3.q": "Welchen USB-Stick soll ich nehmen?",
    "q3.a": "Mindestens 16 GB, am besten USB 3.0 oder schneller. Langsame Sticks verlängern Schreiben und Einrichtung.",
    "q4.q": "Startet es auf jedem Computer?",
    "q4.a": "Es soll auf den meisten 64-Bit-UEFI-Rechnern starten. Altes BIOS und manche Macs können abweichen.",
    "q5.q": "Wie aktualisiere und installiere ich Programme?",
    "q5.a": "Im Terminal: <code>sudo apt update &amp;&amp; sudo apt upgrade</code>. Neue Programme mit <code>sudo apt install</code>.",
    "q6.q": "Wo sind Lizenz und Quellcode?",
    "q6.a": "CarryOS steht unter der MIT-Lizenz. Quellcode auf <a href=\"https://github.com/carryos/carryos.github.io\">GitHub</a>.",
    "g.h": "Vor dem Start lesen",
    "g.0t": "Auf USB-Stick installieren",
    "g.0p": "Image prüfen, unter Windows, Linux oder macOS schreiben, starten.",
    "g.1t": "Was LUKS2 schützt",
    "g.1p": "Was es abdeckt, was nicht, und wie du sicherst.",
    "g.2t": "Wenn der Stick nicht startet",
    "g.2p": "Boot-Tasten, Secure Boot, altes BIOS und WLAN.",
    "dl.h": "Steck ihn in die <em class=\"serif grad\">Tasche.</em>",
    "hero.cta2": "Auf GitHub ansehen",
    "dl.v": "Version",
    "dl.s": "Größe",
    "dl.a": "Architektur",
    "dl.manual": "SHA-256 und manuelle Installation",
    "ft.tag": "Dein Computer, in der Tasche.",
    "ft.rel": "Versionshinweise",
    "ft.guide": "Anleitung",
    "ft.about": "Über",
    "ft.contact": "Kontakt",
    "ft.privacy": "Datenschutz",
    "ft.terms": "Bedingungen",
    "how.win": "<li><div><h3>CarryOS Writer holen</h3><p>Lade die Windows-App von <a href=\"https://github.com/carryos/carryos.github.io/releases/latest\">GitHub Releases</a>. Warnt SmartScreen: Weitere Informationen, dann Trotzdem ausführen.</p></div></li><li><div><h3>Auf den Stick schreiben</h3><p>Stecke einen Stick ab 16 GB ein und wähle ihn. Alles darauf wird gelöscht.</p></div></li><li><div><h3>Vom Stick starten</h3><p>Neu starten, F12, F10, F9 oder Esc drücken und USB wählen.</p></div></li><li><div><h3>Assistent abschließen</h3><p>Wähle Benutzername und Passwort. Dein verschlüsseltes Home wird erstellt.</p></div></li>",
    "how.lin": "<li><div><h3>CarryOS Writer holen</h3><p>Lade das AppImage von <a href=\"https://github.com/carryos/carryos.github.io/releases/latest\">GitHub Releases</a> und mache es ausführbar.</p></div></li><li><div><h3>Auf den Stick schreiben</h3><p>Wähle den Stick im Writer oder nutze die Befehle unten.</p></div></li><li><div><h3>Vom Stick starten</h3><p>Neu starten, F12, F10, F9 oder Esc drücken und USB wählen.</p></div></li><li><div><h3>Assistent abschließen</h3><p>Wähle Benutzername und Passwort. Dein verschlüsseltes Home wird erstellt.</p></div></li>",
    "how.mac": "<li><div><h3>Writer aus dem Quellcode</h3><p>Die macOS-App pausiert. Starte python3 writer/carryos_writer.py aus dem Repository oder nutze die Befehle unten.</p></div></li><li><div><h3>Auf den Stick schreiben</h3><p>Stick ab 16 GB verwenden und den Gerätenamen doppelt prüfen.</p></div></li><li><div><h3>Auf Intel-Mac starten</h3><p>Beim Start die Wahltaste halten. Apple-Silicon-Macs können dieses x86-64-Image nicht starten.</p></div></li><li><div><h3>Assistent abschließen</h3><p>Wähle Benutzername und Passwort. Dein verschlüsseltes Home wird erstellt.</p></div></li>"
  },
  "es": {
    "wr.h": "CarryOS Writer",
    "wr.ver": "Versión actual: v1.2.0 · Windows y Linux",
    "wr.p": "Un asistente de cuatro pasos que graba CarryOS en tu memoria USB.",
    "wr.l1": "Pasos: Start → USB drive → Write → Finish",
    "wr.l2": "Graba directamente en la USB, sin archivo de imagen temporal",
    "wr.l3": "Vuelve a leer la memoria y la verifica al terminar",
    "wr.l4": "Graba CarryOS 1.0 (imagen de 15,0 GB)",
    "wr.l5": "Las estadísticas anónimas son opcionales (activadas por defecto)",
    "wr.get": "Descargar CarryOS Writer",
    "wr.guide": "Guía de instalación",
    "wr.a1": "Pantalla inicial de CarryOS Writer con CarryOS 1.0",
    "wr.a2": "Selección de memoria USB en CarryOS Writer",
    "wr.a3": "Progreso de grabación en CarryOS Writer",
    "wr.c": "Capturas: inicio, selección de unidad y grabación. Haz clic para ampliar.",
    "hero.guide": "Guía",
    "nav.how": "Instalación",
    "nav.why": "Idea",
    "nav.features": "Funciones",
    "nav.inside": "Dentro del USB",
    "nav.compat": "Compatibilidad",
    "nav.faq": "Preguntas",
    "nav.download": "Descargar",
    "hero.eyebrow": "Versión preliminar · Basado en Debian 13",
    "hero.title": "<span class=\"line\"><span>Tu ordenador,</span></span><span class=\"line\"><span class=\"serif grad\">en el bolsillo.</span></span>",
    "hero.lead": "CarryOS es un Linux portátil que cabe en una memoria USB. Tu carpeta personal cifrada, tu escritorio y tus programas van contigo. Arráncalo en un ordenador y será tuyo.",
    "hero.cta1": "Obtener CarryOS Writer",
    "hero.f1": "Base",
    "hero.f2": "Carpeta cifrada",
    "hero.f3": "Escritorio",
    "hero.scroll": "Bajar",
    "how.h": "¿Cómo se instala?",
    "code.t": "Linux / macOS",
    "code.copy": "Copiar",
    "code.c1": "# manual: descomprime y compara la suma",
    "code.c2": "# escribe en la memoria (cambia sdX por tu dispositivo)",
    "code.warn": "<b>Cuidado:</b> cambia /dev/sdX por tu dispositivo USB (compruébalo con lsblk). dd borra todo el destino.",
    "how.full": "Leer la guía completa",
    "why.text": "Los ordenadores son pasajeros, tu escritorio no. CarryOS cifra tu carpeta personal y la mete en tu bolsillo. Donde lo arranques, ese equipo será tuyo.",
    "feat.h": "Una memoria pequeña, <em class=\"serif grad\">un escritorio</em> completo.",
    "feat.sub": "Todo sirve a una idea: tus datos van contigo, seguros y listos al arrancar.",
    "c1.t": "Carpeta personal cifrada",
    "c1.p": "Tus archivos se cifran en la memoria con LUKS2 (argon2id). Sin tu contraseña son datos ilegibles.",
    "c1.tag": "se abre al arrancar",
    "c2.t": "Una contraseña, un asistente",
    "c2.p": "En el primer arranque eliges usuario y contraseña. Protege tu cuenta y tu almacenamiento cifrado.",
    "c3.t": "Base Debian 13",
    "c3.p": "Una base sólida y madura. Miles de paquetes a un comando apt.",
    "c4.t": "MATE",
    "c4.p": "Un escritorio familiar, de diseño clásico y bajo consumo.",
    "c5.t": "Viaja contigo",
    "c5.p": "Ajustes, documentos y programas quedan en la memoria. No usa el disco del equipo.",
    "c6.t": "UEFI y BIOS antiguo",
    "c6.p": "Listo para equipos UEFI con GPT. El soporte para BIOS antiguos está en desarrollo.",
    "c6.tag": "BIOS · experimental",
    "c7.t": "Navegador ligero, todo el repositorio",
    "c7.p": "Web desde el primer momento con NetSurf. ¿Necesitas más? Instala otro con apt.",
    "ad.label": "Publicidad",
    "in.h": "¿Cómo se <em class=\"serif grad\">divide</em> la memoria?",
    "in.sub": "Ejemplo con una memoria de 64 GB. La carpeta cifrada ocupa el resto. Toca una partición.",
    "fb.h": "Escribe tu contraseña, <em class=\"serif grad\">el resto es automático.</em>",
    "fb.p": "El asistente te conecta, crea tu cuenta y el almacenamiento cifrado. Después entras con la misma contraseña.",
    "fb.note": "El flujo de la derecha es una ilustración simplificada, no la pantalla real.",
    "co.h": "¿Dónde <em class=\"serif grad\">funciona?</em>",
    "co.a": "Arquitectura",
    "co.ok": "Compatible",
    "co.uefi": "Equipos modernos",
    "co.bios": "Equipos antiguos",
    "co.exp": "Experimental",
    "co.plan": "En desarrollo",
    "co.net": "Red",
    "co.netv": "NetworkManager · Wi-Fi y cable",
    "co.usb": "Memoria",
    "co.usbv": "16 GB o más · USB 3.0 recomendado",
    "co.rec": "Recomendado",
    "co.note": "El hardware varía mucho; no podemos garantizar nada sin que lo pruebes. Si falla, avísanos en GitHub.",
    "faq.h": "Preguntas <em class=\"serif grad\">frecuentes.</em>",
    "q1.q": "¿Dañará mi disco?",
    "q1.a": "CarryOS arranca desde la memoria y no usa el disco principal. Aun así, elige bien el dispositivo al escribir: se borra por completo.",
    "q2.q": "¿Y si olvido la contraseña?",
    "q2.a": "Sin contraseña no se puede abrir la carpeta cifrada. Guarda copias aparte de lo importante.",
    "q3.q": "¿Qué memoria USB necesito?",
    "q3.a": "Al menos 16 GB, mejor USB 3.0 o superior. Con memorias lentas todo tarda más.",
    "q4.q": "¿Arranca en cualquier ordenador?",
    "q4.a": "Está pensado para la mayoría de equipos UEFI de 64 bits. BIOS antiguos y algunos Mac pueden variar.",
    "q5.q": "¿Cómo actualizo o instalo programas?",
    "q5.a": "En una terminal: <code>sudo apt update &amp;&amp; sudo apt upgrade</code>. Para instalar: <code>sudo apt install</code>.",
    "q6.q": "¿Dónde están la licencia y el código?",
    "q6.a": "CarryOS tiene licencia MIT. El código está en <a href=\"https://github.com/carryos/carryos.github.io\">GitHub</a>.",
    "g.h": "Lee antes de empezar",
    "g.0t": "Instalar en una memoria USB",
    "g.0p": "Verifica la imagen, escríbela desde Windows, Linux o macOS y arranca.",
    "g.1t": "Qué protege LUKS2",
    "g.1p": "Qué cubre, qué no y cómo hacer copias.",
    "g.2t": "Si la memoria no arranca",
    "g.2p": "Teclas de arranque, Secure Boot, BIOS y Wi-Fi.",
    "dl.h": "Llévalo en el <em class=\"serif grad\">bolsillo.</em>",
    "hero.cta2": "Ver en GitHub",
    "dl.v": "Versión",
    "dl.s": "Tamaño",
    "dl.a": "Arquitectura",
    "dl.manual": "SHA-256 e instalación manual",
    "ft.tag": "Tu ordenador, en el bolsillo.",
    "ft.rel": "Notas de versión",
    "ft.guide": "Guía",
    "ft.about": "Acerca de",
    "ft.contact": "Contacto",
    "ft.privacy": "Privacidad",
    "ft.terms": "Condiciones",
    "how.win": "<li><div><h3>Consigue CarryOS Writer</h3><p>Descarga la app de Windows desde <a href=\"https://github.com/carryos/carryos.github.io/releases/latest\">GitHub Releases</a>. Si SmartScreen avisa: Más información y Ejecutar de todas formas.</p></div></li><li><div><h3>Escribe la memoria</h3><p>Conecta una memoria de 16 GB o más y selecciónala. Se borrará todo.</p></div></li><li><div><h3>Arranca desde la memoria</h3><p>Reinicia, pulsa F12, F10, F9 o Esc y elige el USB.</p></div></li><li><div><h3>Termina el asistente</h3><p>Elige usuario y contraseña. Se crea tu carpeta cifrada.</p></div></li>",
    "how.lin": "<li><div><h3>Consigue CarryOS Writer</h3><p>Descarga el AppImage desde <a href=\"https://github.com/carryos/carryos.github.io/releases/latest\">GitHub Releases</a> y hazlo ejecutable.</p></div></li><li><div><h3>Escribe la memoria</h3><p>Elige la memoria en Writer o usa los comandos de abajo.</p></div></li><li><div><h3>Arranca desde la memoria</h3><p>Reinicia, pulsa F12, F10, F9 o Esc y elige el USB.</p></div></li><li><div><h3>Termina el asistente</h3><p>Elige usuario y contraseña. Se crea tu carpeta cifrada.</p></div></li>",
    "how.mac": "<li><div><h3>Ejecuta Writer desde el código</h3><p>La app de macOS está en pausa. Ejecuta python3 writer/carryos_writer.py del repositorio o usa los comandos de abajo.</p></div></li><li><div><h3>Escribe la memoria</h3><p>Usa una memoria de 16 GB o más y revisa el nombre del dispositivo.</p></div></li><li><div><h3>Arranca en un Mac Intel</h3><p>Mantén Opción al encender. Los Mac con Apple Silicon no arrancan esta imagen x86-64.</p></div></li><li><div><h3>Termina el asistente</h3><p>Elige usuario y contraseña. Se crea tu carpeta cifrada.</p></div></li>"
  }
};
