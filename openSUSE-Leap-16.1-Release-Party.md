---
marp: true
theme: default
paginate: true
backgroundColor: #FFFFFF
color: #173F4F
header: "openSUSE Leap 16.1 Release Party"
footer: "openSUSE Leap 16.1 Release Party · Didiet Agus Pambudiono"
style: |
  section {
    font-family: 'Segoe UI', 'Noto Sans', 'Ubuntu', sans-serif;
  }
  h1, h2, h3 {
    color: #73BA25;
  }
  h1 {
    color: #173F4F;
  }
  strong {
    color: #73BA25;
  }
  table {
    font-size: 0.6em;
  }
  th {
    background: #73BA25;
    color: #FFFFFF;
  }
---

# Take the Leap 16.1
## Yang Baru & Mode Immutable
### What's New & the New Immutable Mode

**Garuda Spark Innovation Hub Bandung** · **Dec 5, 2026** · **01.00PM - 05.00PM (GMT +7)**
*KLuB, openSUSE-ID*

**Didiet Agus Pambudiono**
*SRE / DevOps Engineer*

---

<!-- _class: lead -->

# Selamat Datang · Welcome

Apa itu openSUSE Leap 16.1, apa yang baru, dan kenapa kita merayakannya.
*What openSUSE Leap 16.1 is, what's new, and why we're celebrating.*

---

# Tentang Saya · About Me

**Didiet Agus Pambudiono** — SRE / DevOps Engineer

- **Kerja / Work:** Vibe Coder Full Stack & DevSecOps Engineer @ Friendsure.tech
- **Daily driver:** openSUSE Tumbleweed
- **Homelab IaC:** Proxmox + Terraform + Ansible
- **Platform & Monitoring:** Kubernetes, GitLab CI, Prometheus
- **Container:** Podman, Buildah, Docker

---

# Rundown Acara · Agenda

| # | Topik / Topic |
|---|---|
| 1 | Apa itu openSUSE & Komunitas · *What is openSUSE & Community* |
| 2 | Memilih Distro: Leap vs Tumbleweed · *Choosing a Distro: Leap vs Tumbleweed* |
| 3 | Leap 16.1 Sekilas & Mode Immutable · *Leap 16.1 at a Glance & Immutable Mode* |
| 4 | Desktop, Server & Pembaruan Paket · *Desktop, Server & Package Updates* |
| 5 | Siklus Hidup, Arsitektur & Instalasi · *Lifecycle, Architectures & Install* |
| 6 | Migrasi dari Leap 16.0 · *Upgrading from Leap 16.0* |
| 7 | Ikut Berkontribusi · *Get Involved* |
| 8 | Install Fest & Tanya Jawab · *Install Fest & Q&A* |

---

# Apa itu openSUSE?
### What is openSUSE?

- Proyek open source global yang dikembangkan komunitas, didukung SUSE.
  *A global community-driven open-source project, backed by SUSE.*
- Dimulai dari SUSE Linux (1990-an); proyek openSUSE dimulai 2005.
  *Started from SUSE Linux (1990s); the openSUSE project began in 2005.*
- Filosofi kebebasan, transparansi, & kolaborasi untuk desktop, server, dev, dan container.
  *Freedom, transparency, and open collaboration for desktops, servers, dev, and containers.*

Keluarga distribusi / *distribution family*:
- **Tumbleweed** — rolling release
- **Leap** — rilis reguler yang stabil / *stable regular release*
- **Slowroll** — di antara keduanya / *in between*
- **MicroOS / Aeon** — immutable, container-focused

---

# Komunitas openSUSE Indonesia
### opensuse.id · the Indonesian openSUSE community

- Komunitas openSUSE Indonesia (openSUSE-ID) mulai dibentuk 2007.
  *The Indonesian openSUSE community (openSUSE-ID) started in 2007.*
- Dijalankan oleh sukarelawan untuk pengguna openSUSE di seluruh Indonesia.
  *Run by volunteers for openSUSE users across Indonesia.*
- Situs & kanal: opensuse.id, media sosial (<https://www.facebook.com/groups/opensuse.indonesia>), dan grup Telegram (<https://t.me/openSUSE_ID>).
  *Site & channels: opensuse.id, social media (<https://www.facebook.com/groups/opensuse.indonesia>), and Telegram group (<https://t.me/openSUSE_ID>).*
- Terbuka untuk siapa saja — pengguna baru sangat disambut.
  *Open to everyone — newcomers are very welcome.*

---

# Apa yang sudah kami lakukan?
### What have we done?

- Menggelar openSUSE.Asia Summit: Yogyakarta 2016, Bali 2019, Yogyakarta 2026.
  *Hosted openSUSE.Asia Summit: Yogyakarta 2016, Bali 2019, Yogyakarta 2026.*
- Meetup, workshop, dan install fest di berbagai kota.
  *Meetups, workshops, and install fests in various cities.*
- Terjemahan, dokumentasi, paket (OBS), dan laporan bug.
  *Translations, documentation, packages (OBS), and bug reports.*
- Mendampingi pengguna baru beralih ke perangkat lunak bebas.
  *Helping newcomers move to free and open-source software.*

---

# Memilih Distro Linux
### Selecting a Linux Distro

- Stabilitas vs fitur terbaru — seberapa sering sistem berubah?
  *Stability vs latest features — how often should the system change?*
- Siklus dukungan & pembaruan keamanan.
  *Support lifecycle and security updates.*
- Kemudahan instalasi, dokumentasi, dan ekosistem paket.
  *Ease of installation, documentation, and package ecosystem.*
- Kebutuhan: desktop, server, pengembang, atau host container.
  *Needs: desktop, server, developer, or container host.*

---

# openSUSE Leap
### Stabil & andal · stable & dependable

- **Hibrida**: sumber SUSE Linux Enterprise (SLE) + kontribusi komunitas.
  *Hybrid: SUSE Linux Enterprise (SLE) sources + community contributions.*
- Stabilitas kelas enterprise dengan kebebasan komunitas — ideal untuk desktop, dev, & server.
  *Enterprise-grade stability with community freedom — ideal for desktops, dev, & servers.*
- **Dukungan diperpanjang 24 bulan** dengan pembaruan maintenance.
  *Extended 24-month support with maintenance updates.*
- **Leap 16.1** — rilis terbaru (GA 3 November 2026).
  *Leap 16.1 — the latest release (GA November 3, 2026).*

---

# openSUSE Tumbleweed
### Rolling release · selalu terbaru

- Rolling release — pembaruan terus-menerus tanpa rilis besar.
  *Rolling release — continuous updates, no big-bang releases.*
- Aplikasi, kernel, dan driver terbaru lebih cepat tersedia.
  *Latest apps, kernel, and drivers available sooner.*
- Cocok untuk desktop, pengembang, dan early adopters.
  *Great for desktops, developers, and early adopters.*
- Daily driver pembicara — used, tested, and loved.
  *The speaker's daily driver — used, tested, and loved.*

---

# Leap 16.1 Sekilas
### Leap 16.1 at a Glance

- **GA: 3 November 2026** (selaras dengan SLES 16.1).
  *GA November 3, 2026 (aligned with SLES 16.1).*
- **Mode Immutable pertama** untuk Leap.
  *First Immutable Mode for Leap.*
- Rangkaian pembaruan desktop, server, dan pengembang.
  *A wave of desktop, server, and developer updates.*
- Installer modern **Agama**.
  *The modern Agama installer.*

---

# Fitur Unggulan: Mode Immutable
### Headline Feature: Immutable Mode

- **Read-only root** + pembaruan transaksional.
  *Read-only root + transactional updates.*
- **Menggantikan Leap Micro** (tidak ada Leap Micro 6.3 / 7.0).
  *Replaces Leap Micro (no Leap Micro 6.3 or 7.0).*
- Ditargetkan untuk **host container & VM**.
  *Targeted at container & VM hosts.*
- Pilih lewat installer; konfigurasi awal dengan **Ignition** / **Combustion**.
  *Choose it in the installer; first-boot config with Ignition / Combustion.*

---

# Desktop: KDE Plasma
### (Lompatan terbesar · the biggest jump)

- **Plasma 6.6** (naik dari 6.4) — dua rilis fitur Plasma.
  *Plasma 6.6 (up from 6.4) — two Plasma feature releases.*
- **KDE Frameworks 6.25** (dari 6.16) — sembilan rilis.
  *KDE Frameworks 6.25 (from 6.16) — nine releases.*
- **Qt 6.11** (dari 6.9).
  *Qt 6.11 (from 6.9).*

---

# Desktop: GNOME & lainnya
### Desktop: GNOME & others

- **GNOME 48.8** — tetap di GNOME 48.
  *GNOME 48.8 — stays on GNOME 48.*
- **LXQt 2.4** (naik dari 2.2).
  *LXQt 2.4 (up from 2.2).*
- **PipeWire 1.6.8** untuk audio/video modern.
  *PipeWire 1.6.8 for modern audio/video.*

---

# Pembaruan Paket
### Package Updates (16.0 → 16.1)

| Paket / Package | Leap 16.0 | Leap 16.1 |
|---|---|---|
| KDE Plasma | 6.4.2 | 6.6.4 |
| KDE Frameworks | 6.16.0 | 6.25.0 |
| Qt | 6.9.1 | 6.11.0 |
| GNOME Shell | 48.4 | 48.8 |
| LibreOffice | 25.2.5 | 26.2.5 |
| PipeWire | 1.4.6 | 1.6.8 |
| NetworkManager | 1.52.0 | 1.54.3 |
| GRUB | 2.12 | 2.14 |

---

# Server & Pengembang
### Server & Developer

| Paket / Package | Leap 16.0 | Leap 16.1 |
|---|---|---|
| QEMU | 10.0.13 | 11.0.3 |
| Podman | 5.4.2 | 5.8.2 |
| LLVM | 19 | 21 |
| PHP | 8.4.24 | 8.5.8 |
| MariaDB | 11.8.8 | 12.3.2 |
| Samba | 4.22.11 | 4.23.10 |
| Git | 2.51.0 | 2.53.0 |

- QEMU naik ke major baru, MariaDB ke seri 12, PHP ke 8.5.
  *QEMU jumps to a new major, MariaDB to the 12 series, PHP to 8.5.*

---

# Siklus Hidup & Dukungan
### Lifecycle & Support

- **24 bulan** dukungan komunitas.
  *24 months of community support.*
- Rilis **selaras dengan SLES 16.1** → pembaruan maintenance mengalir langsung ke Leap.
  *Released in sync with SLES 16.1 → maintenance updates flow directly to Leap.*
- Tidak ada jeda antara rilis dan pembaruan pertama.
  *No gap between release and first updates.*

---

# Arsitektur & Kebutuhan Sistem
### Architectures & System Requirements

- Arsitektur / *architectures*: **x86_64 (v2+)**, **aarch64**, **ppc64le**, **s390x**
- Kebutuhan minimum / *minimum requirements*:
  - Prosesor dual-core 2 GHz, minimal **x86-64-v2** (32-bit `ia32` nonaktif default)
    *Dual-core 2 GHz CPU, minimum x86-64-v2 (legacy 32-bit ia32 disabled by default).*
  - RAM 2 GB (+ beban kerja) & Disk 40 GB+
    *2 GB RAM (+ workload) & 40 GB+ disk.*
  - Port DVD / USB untuk media instalasi
    *DVD / USB port for installation media.*

---

# Cara Mendapatkan & Instal
### Getting & Installing

- Unduh dari / *Download from*: **get.opensuse.org/leap/16.1**
- **Offline image** (~4.2 GiB) — direkomendasikan.
  *Recommended.*
- **Network image** (~739 MiB) — hemat bandwidth.
  *Bandwidth-friendly.*
- **Immutable self-install**, Minimal VM, dan OEM images.
  *Also Minimal VM and OEM images.*
- Verifikasi dengan **checksum** & **GPG signature**.
  *Verify with checksum & GPG signature.*

---

# Mirror ISO Lokal Indonesia
### Indonesian local servers for openSUSE Leap 16.1 ISOs

| Penyedia · Provider | Lokasi · Location | URL Mirror |
|---|---|---|
| Komunitas openSUSE-ID | Jakarta | <https://download.opensuse.id/distribution/leap/16.1/> |
| KLAS (Arek Suroboyo) | Surabaya | <https://buaya.klas.or.id/opensuse/distribution/leap/16.1/> |
| Biznet Gio Cloud | Indonesia | <https://mirror.biznetgio.com/opensuse/> |
| Universitas Gadjah Mada | Yogyakarta | <https://repo.ugm.ac.id/iso/opensuse/> |
| UDINUS (Pinguin) | Semarang | <https://pinguin.dinus.ac.id/iso/opensuse/> |

- MirrorCache otomatis memilih rute terdekat lewat `get.opensuse.org/leap/16.1` — daftar lengkap di `mirrors.opensuse.org`.
  *MirrorCache auto-routes to the nearest mirror via `get.opensuse.org/leap/16.1` — full list at `mirrors.opensuse.org`.*

---

# Migrasi dari Leap 16.0
### Upgrading from Leap 16.0

- Gunakan **`opensuse-migration-tool`** (direkomendasikan) dari sistem yang berjalan.
  *Use `opensuse-migration-tool` (recommended) from the running system.*
- Atau **Online Upgrade** dengan `zypper` (upgrade offline DVD/USB tidak tersedia di Agama).
  *Or Online Upgrade with `zypper` (offline DVD/USB upgrade is removed in Agama).*
- Petunjuk: `en.opensuse.org/SDB:System_upgrade`
  *Guide at `en.opensuse.org/SDB:System_upgrade`.*

---

# Ikut Berkontribusi
### Get Involved

- **Coba Leap 16.1** dan laporkan bug ke Bugzilla.
  *Try Leap 16.1 and report bugs to Bugzilla.*
- Bantu **terjemahan**, **dokumentasi**, **paket** (OBS), dan **acara**.
  *Help with translation, documentation, packaging (OBS), and events.*
- Dapatkan **openSUSE Kudos** badge.
  *Earn an openSUSE Kudos badge.*

---

# Install Fest!
### (Sesi instalasi bersama · group install session)

- Bawa laptop, kita **install bareng** Leap 16.1.
  *Bring your laptop — let's install Leap 16.1 together.*
- Coba **Immutable Mode** atau desktop favoritmu.
  *Try Immutable Mode or your favourite desktop.*
- Butuh bantuan? Tanya komunitas.
  *Need help? Ask the community.*

---

# Kontak · Get in Touch

- **GitHub** — https://github.com/didietap
- **LinkedIn** — https://www.linkedin.com/in/didiet-a-pambudiono
- **Email** — pambudiono@opensuse.org
- **Telegram** — [@didiet_ap](https://t.me/didiet_ap)

> Mohon perkenalkan diri saat pertama kali menghubungi. / Please introduce yourself the first time you contact me.

---

# Terima Kasih · Thank You
## Q&A

**Didiet Agus Pambudiono** · SRE / DevOps Engineer

**openSUSE Leap 16.1** — Stabil, Bebas, dan Siap.
*Stable, free, and ready.*

- get.opensuse.org · news.opensuse.org · KLuB, openSUSE-ID
