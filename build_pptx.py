#!/usr/bin/env python3
"""Generate an openSUSE Leap 16.1 Release Party presentation (.pptx)."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ---- Brand palette ---------------------------------------------------------
GREEN      = RGBColor(0x73, 0xBA, 0x25)   # openSUSE green
GREEN_DARK = RGBColor(0x5C, 0x99, 0x1B)
INK        = RGBColor(0x17, 0x3F, 0x4F)   # dark slate teal
INK_SOFT   = RGBColor(0x3E, 0x6B, 0x7C)
TEAL       = RGBColor(0x35, 0xB9, 0xAB)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
PAPER_TINT = RGBColor(0xF2, 0xF8, 0xE9)
DARK_BG    = RGBColor(0x14, 0x3A, 0x48)
DARK_BG2   = RGBColor(0x1D, 0x5B, 0x46)

FONT = "Segoe UI"
SW, SH = Inches(13.333), Inches(7.5)

prs = Presentation()
prs.slide_width = SW
prs.slide_height = SH
BLANK = prs.slide_layouts[6]
_slide_no = 0


# ---- helpers ---------------------------------------------------------------
def add_slide(bg=WHITE):
    global _slide_no
    _slide_no += 1
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    r.fill.solid(); r.fill.fore_color.rgb = bg
    r.line.fill.background(); r.shadow.inherit = False
    return s


def _rect(slide, l, t, w, h, fill, line=None):
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    r.fill.solid(); r.fill.fore_color.rgb = fill
    if line is None:
        r.line.fill.background()
    else:
        r.line.color.rgb = line; r.line.width = Pt(1)
    r.shadow.inherit = False
    return r


def _tb(slide, l, t, w, h, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(l, t, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    return box, tf


def _run(p, text, size, color, bold=False, italic=False, name=FONT):
    r = p.add_run(); r.text = text
    f = r.font
    f.name = name; f.size = Pt(size); f.color.rgb = color
    f.bold = bold; f.italic = italic
    return r


def header(slide, kicker, title, subtitle=None):
    tf = _tb(slide, Inches(0.7), Inches(0.5), Inches(11.9), Inches(0.4))[1]
    p = tf.paragraphs[0]
    _run(p, kicker.upper(), 13, GREEN_DARK, bold=True)
    tf = _tb(slide, Inches(0.7), Inches(0.92), Inches(11.9), Inches(1.0))[1]
    p = tf.paragraphs[0]
    _run(p, title, 34, INK, bold=True)
    if subtitle:
        p2 = tf.add_paragraph()
        _run(p2, subtitle, 20, GREEN_DARK, italic=True)
    _rect(slide, Inches(0.7), Inches(2.0), Inches(2.2), Pt(5), GREEN)


def bullets(slide, top, items, left=Inches(0.7), width=Inches(11.9),
            size_en=20, size_id=15):
    box, tf = _tb(slide, left, top, width, Inches(4.5))
    first = True
    for orig, trans in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(2)
        p.line_spacing = 1.02
        _run(p, "•  " + orig, size_en, INK)
        p2 = tf.add_paragraph()
        p2.space_after = Pt(11)
        p2.line_spacing = 1.02
        _run(p2, "      " + trans, size_id, INK_SOFT, italic=True)
    return tf


def plain_bullets(slide, top, items, left=Inches(0.7), width=Inches(11.9),
                  size=20, bullet="•  "):
    box, tf = _tb(slide, left, top, width, Inches(4.0))
    first = True
    for it in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(9)
        p.line_spacing = 1.08
        _run(p, bullet + it, size, INK)
    return tf


def footer(slide, n=None):
    tf = _tb(slide, Inches(0.7), Inches(7.0), Inches(8.6), Inches(0.3))[1]
    _run(tf.paragraphs[0], "openSUSE Leap 16.1 Release Party · Didiet Agus Pambudiono",
         11, GREEN_DARK)
    tf = _tb(slide, Inches(12.2), Inches(7.0), Inches(0.5), Inches(0.3))[1]
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    _run(p, str(_slide_no), 11, INK_SOFT)


def table_slide(slide, rows, top=Inches(2.3), width=Inches(11.9),
                col0=Inches(5.5), colx=Inches(3.2), col_widths=None,
                font_size=17):
    n_rows = len(rows)
    height = Inches(0.42 * n_rows)
    gt = slide.shapes.add_table(n_rows, 3, Inches(0.7), top, width, height)
    table = gt.table
    table.horz_banding = False
    table.first_row = False
    widths = col_widths or [col0, colx, colx]
    for ci, w in enumerate(widths):
        table.columns[ci].width = w
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.cell(ri, ci)
            cell.margin_left = Inches(0.12)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            if ri == 0:
                cell.fill.solid(); cell.fill.fore_color.rgb = GREEN
                _run(p, val, 18, WHITE, bold=True)
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = PAPER_TINT if ri % 2 == 0 else WHITE
                if ci == 0:
                    _run(p, val, font_size, INK, bold=True)
                elif ci == 2:
                    _run(p, val, font_size, GREEN_DARK, bold=True)
                else:
                    _run(p, val, font_size, INK_SOFT)
    return table


# ---- Slide 1: Title --------------------------------------------------------
s = add_slide()
_rect(s, 0, 0, SW, SH, DARK_BG)
_rect(s, 0, Inches(6.9), SW, Inches(0.6), GREEN)
_rect(s, 0, Inches(6.75), SW, Inches(0.15), TEAL)
tf = _tb(s, Inches(0.9), Inches(1.35), Inches(11.5), Inches(2.1))[1]
p = tf.paragraphs[0]; _run(p, "Take the Leap 16.1", 60, WHITE, bold=True)
p = tf.add_paragraph(); _run(p, "Yang Baru & Mode Immutable", 32, GREEN)
tf = _tb(s, Inches(0.9), Inches(3.75), Inches(11.5), Inches(0.8))[1]
p = tf.paragraphs[0]
_run(p, "What's New & the New Immutable Mode", 26, RGBColor(0xDF, 0xF0, 0xCB))
tf = _tb(s, Inches(0.9), Inches(4.85), Inches(11.5), Inches(0.8))[1]
p = tf.paragraphs[0]
_run(p, "Garuda Spark Innovation Hub Bandung  ·  Dec 5, 2026  ·  01.00PM - 05.00PM (GMT +7)",
     20, WHITE, bold=True)
p = tf.add_paragraph()
_run(p, "KLuB, openSUSE-ID", 15, RGBColor(0xBF, 0xD8, 0xB0), italic=True)
tf = _tb(s, Inches(0.9), Inches(5.95), Inches(11.5), Inches(0.7))[1]
p = tf.paragraphs[0]
_run(p, "Didiet Agus Pambudiono", 22, WHITE, bold=True)
p = tf.add_paragraph()
_run(p, "SRE / DevOps Engineer", 16, RGBColor(0xBF, 0xD8, 0xB0), italic=True)

# ---- Slide 2: Welcome ------------------------------------------------------
s = add_slide()
header(s, "Welcome", "Selamat Datang · Welcome")
tf = _tb(s, Inches(0.7), Inches(2.4), Inches(11.9), Inches(3.0))[1]
p = tf.paragraphs[0]
_run(p, "Apa itu openSUSE Leap 16.1, apa yang baru, dan kenapa kita merayakannya.",
     26, INK, bold=True)
p = tf.add_paragraph(); p.space_before = Pt(14)
_run(p, "What openSUSE Leap 16.1 is, what's new, and why we're celebrating.",
     20, INK_SOFT, italic=True)
footer(s)

# ---- Slide 3: About Me -----------------------------------------------------
s = add_slide()
header(s, "Presenter", "Tentang Saya · About Me")
tf = _tb(s, Inches(0.7), Inches(2.4), Inches(11.9), Inches(0.6))[1]
p = tf.paragraphs[0]
_run(p, "Didiet Agus Pambudiono", 26, INK, bold=True)
_run(p, "  —  SRE / DevOps Engineer", 20, GREEN_DARK, italic=True)
plain_bullets(s, Inches(3.15), [
    "Kerja / Work: Vibe Coder Full Stack & DevSecOps Engineer @ Friendsure.tech",
    "Daily driver: openSUSE Tumbleweed",
    "Homelab IaC: Proxmox + Terraform + Ansible",
    "Platform & Monitoring: Kubernetes, GitLab CI, Prometheus",
    "Container: Podman, Buildah, Docker",
])
footer(s)

# ---- Slide 4: Agenda -------------------------------------------------------
s = add_slide()
header(s, "Agenda", "Rundown Acara · Agenda")
left = [
    ("Apa itu openSUSE & Komunitas", "What is openSUSE & Community"),
    ("Memilih Distro: Leap vs Tumbleweed", "Choosing a Distro: Leap vs Tumbleweed"),
    ("Leap 16.1 Sekilas & Mode Immutable", "Leap 16.1 at a Glance & Immutable Mode"),
    ("Desktop, Server & Pembaruan Paket", "Desktop, Server & Package Updates"),
]
right = [
    ("Siklus Hidup, Arsitektur & Instalasi", "Lifecycle, Architectures & Install"),
    ("Migrasi dari Leap 16.0", "Upgrading from Leap 16.0"),
    ("Ikut Berkontribusi", "Get Involved"),
    ("Install Fest & Tanya Jawab", "Install Fest & Q&A"),
]
bullets(s, Inches(2.4), left, left=Inches(0.7), width=Inches(5.7), size_en=18, size_id=14)
bullets(s, Inches(2.4), right, left=Inches(6.9), width=Inches(5.7), size_en=18, size_id=14)
footer(s)

# ---- Slide 5: What is openSUSE ---------------------------------------------
s = add_slide()
header(s, "Pengantar · Introduction", "Apa itu openSUSE?", "What is openSUSE?")
bullets(s, Inches(2.35), [
    ("Proyek open source global yang dikembangkan komunitas, didukung SUSE.",
     "A global community-driven open-source project, backed by SUSE."),
    ("Dimulai dari SUSE Linux (1990-an); proyek openSUSE dimulai 2005.",
     "Started from SUSE Linux (1990s); the openSUSE project began in 2005."),
    ("Filosofi kebebasan, transparansi, & kolaborasi untuk desktop, server, dev, dan container.",
     "Freedom, transparency, and open collaboration for desktops, servers, dev, and containers."),
], size_en=19, size_id=14)
tf = _tb(s, Inches(0.7), Inches(5.35), Inches(11.9), Inches(1.2))[1]
p = tf.paragraphs[0]
_run(p, "Keluarga distribusi  ·  ", 18, INK, bold=True)
_run(p, "distribution family", 16, INK_SOFT, italic=True)
p = tf.add_paragraph(); p.space_before = Pt(8)
for label in ["Tumbleweed (rolling)", "Leap (stabil)", "Slowroll", "MicroOS / Aeon (immutable)"]:
    _run(p, label + "    ", 17, GREEN_DARK, bold=True)
footer(s)

# ---- Slide 6: openSUSE Indonesia -------------------------------------------
s = add_slide()
header(s, "Komunitas · Community", "Komunitas openSUSE Indonesia",
       "opensuse.id · the Indonesian openSUSE community")
bullets(s, Inches(2.4), [
    ("Komunitas openSUSE Indonesia (openSUSE-ID) mulai dibentuk 2007.",
     "The Indonesian openSUSE community (openSUSE-ID) started in 2007."),
    ("Dijalankan oleh sukarelawan untuk pengguna openSUSE di seluruh Indonesia.",
     "Run by volunteers for openSUSE users across Indonesia."),
    ("Situs & kanal: opensuse.id, media sosial (https://www.facebook.com/groups/opensuse.indonesia), dan grup Telegram (https://t.me/openSUSE_ID).",
     "Site & channels: opensuse.id, social media (https://www.facebook.com/groups/opensuse.indonesia), and Telegram group (https://t.me/openSUSE_ID)."),
    ("Terbuka untuk siapa saja — pengguna baru sangat disambut.",
     "Open to everyone — newcomers are very welcome."),
])
footer(s)

# ---- Slide 7: What have we done --------------------------------------------
s = add_slide()
header(s, "Perjalanan · Journey", "Apa yang sudah kami lakukan?", "What have we done?")
bullets(s, Inches(2.4), [
    ("Menggelar openSUSE.Asia Summit: Yogyakarta 2016, Bali 2019, Yogyakarta 2026.",
     "Hosted openSUSE.Asia Summit: Yogyakarta 2016, Bali 2019, Yogyakarta 2026."),
    ("Meetup, workshop, dan install fest di berbagai kota.",
     "Meetups, workshops, and install fests in various cities."),
    ("Terjemahan, dokumentasi, paket (OBS), dan laporan bug.",
     "Translations, documentation, packages (OBS), and bug reports."),
    ("Mendampingi pengguna baru beralih ke perangkat lunak bebas.",
     "Helping newcomers move to free and open-source software."),
])
footer(s)

# ---- Slide 8: Selecting a distro -------------------------------------------
s = add_slide()
header(s, "Pemilihan · Choosing", "Memilih Distro Linux", "Selecting a Linux Distro")
bullets(s, Inches(2.4), [
    ("Stabilitas vs fitur terbaru — seberapa sering sistem berubah?",
     "Stability vs latest features — how often should the system change?"),
    ("Siklus dukungan & pembaruan keamanan.",
     "Support lifecycle and security updates."),
    ("Kemudahan instalasi, dokumentasi, dan ekosistem paket.",
     "Ease of installation, documentation, and package ecosystem."),
    ("Kebutuhan: desktop, server, pengembang, atau host container.",
     "Needs: desktop, server, developer, or container host."),
])
footer(s)

# ---- Slide 9: openSUSE Leap ------------------------------------------------
s = add_slide()
header(s, "Pilihan · Option", "openSUSE Leap", "Stabil & andal · stable & dependable")
bullets(s, Inches(2.4), [
    ("Hibrida: sumber SUSE Linux Enterprise (SLE) + kontribusi komunitas.",
     "Hybrid: SUSE Linux Enterprise (SLE) sources + community contributions."),
    ("Stabilitas kelas enterprise dengan kebebasan komunitas — ideal untuk desktop, dev, & server.",
     "Enterprise-grade stability with community freedom — ideal for desktops, dev, & servers."),
    ("Dukungan diperpanjang 24 bulan dengan pembaruan maintenance.",
     "Extended 24-month support with maintenance updates."),
    ("Leap 16.1 — rilis terbaru (GA 3 November 2026).",
     "Leap 16.1 — the latest release (GA November 3, 2026)."),
], size_en=19, size_id=14)
footer(s)

# ---- Slide 10: openSUSE Tumbleweed -----------------------------------------
s = add_slide()
header(s, "Pilihan · Option", "openSUSE Tumbleweed", "Rolling release · selalu terbaru")
bullets(s, Inches(2.4), [
    ("Rolling release — pembaruan terus-menerus tanpa rilis besar.",
     "Rolling release — continuous updates, no big-bang releases."),
    ("Aplikasi, kernel, dan driver terbaru lebih cepat tersedia.",
     "Latest apps, kernel, and drivers available sooner."),
    ("Cocok untuk desktop, pengembang, dan early adopters.",
     "Great for desktops, developers, and early adopters."),
    ("Daily driver pembicara — used, tested, and loved.",
     "The speaker's daily driver — used, tested, and loved."),
])
footer(s)

# ---- Slide 11: At a glance -------------------------------------------------
s = add_slide()
header(s, "Release", "Leap 16.1 Sekilas", "Leap 16.1 at a Glance")
bullets(s, Inches(2.4), [
    ("GA: 3 November 2026 (selaras dengan SLES 16.1).",
     "GA November 3, 2026 (aligned with SLES 16.1)."),
    ("Mode Immutable pertama untuk Leap.",
     "First Immutable Mode for Leap."),
    ("Rangkaian pembaruan desktop, server, dan pengembang.",
     "A wave of desktop, server, and developer updates."),
    ("Installer modern Agama.",
     "The modern Agama installer."),
])
footer(s)

# ---- Slide 12: Immutable Mode ----------------------------------------------
s = add_slide()
header(s, "Headline Feature", "Mode Immutable", "Immutable Mode")
bullets(s, Inches(2.4), [
    ("Read-only root + pembaruan transaksional.",
     "Read-only root + transactional updates."),
    ("Menggantikan Leap Micro (tidak ada Leap Micro 6.3 / 7.0).",
     "Replaces Leap Micro (no Leap Micro 6.3 or 7.0)."),
    ("Ditargetkan untuk host container & VM.",
     "Targeted at container & VM hosts."),
    ("Pilih lewat installer; konfigurasi awal dengan Ignition / Combustion.",
     "Choose it in the installer; first-boot config with Ignition / Combustion."),
])
footer(s)

# ---- Slide 13: KDE ---------------------------------------------------------
s = add_slide()
header(s, "Desktop", "KDE Plasma", "Lompatan terbesar · the biggest jump")
bullets(s, Inches(2.4), [
    ("Plasma 6.6 (naik dari 6.4) — dua rilis fitur Plasma.",
     "Plasma 6.6 (up from 6.4) — two Plasma feature releases."),
    ("KDE Frameworks 6.25 (dari 6.16) — sembilan rilis.",
     "KDE Frameworks 6.25 (from 6.16) — nine releases."),
    ("Qt 6.11 (dari 6.9).",
     "Qt 6.11 (from 6.9)."),
])
footer(s)

# ---- Slide 14: GNOME & others ----------------------------------------------
s = add_slide()
header(s, "Desktop", "GNOME & lainnya", "GNOME & others")
bullets(s, Inches(2.4), [
    ("GNOME 48.8 — tetap di GNOME 48.",
     "GNOME 48.8 — stays on GNOME 48."),
    ("LXQt 2.4 (naik dari 2.2).",
     "LXQt 2.4 (up from 2.2)."),
    ("PipeWire 1.6.8 untuk audio/video modern.",
     "PipeWire 1.6.8 for modern audio/video."),
])
footer(s)

# ---- Slide 15: Package table (desktop) -------------------------------------
s = add_slide()
header(s, "Package Updates", "Pembaruan Paket (16.0 → 16.1)")
table_slide(s, [
    ["Paket · Package", "16.0", "16.1"],
    ["KDE Plasma", "6.4.2", "6.6.4"],
    ["KDE Frameworks", "6.16.0", "6.25.0"],
    ["Qt", "6.9.1", "6.11.0"],
    ["GNOME Shell", "48.4", "48.8"],
    ["LibreOffice", "25.2.5", "26.2.5"],
    ["PipeWire", "1.4.6", "1.6.8"],
    ["NetworkManager", "1.52.0", "1.54.3"],
    ["GRUB", "2.12", "2.14"],
])
footer(s)

# ---- Slide 16: Package table (server) --------------------------------------
s = add_slide()
header(s, "Server & Developer", "Server & Pengembang")
table_slide(s, [
    ["Paket · Package", "16.0", "16.1"],
    ["QEMU", "10.0.13", "11.0.3"],
    ["Podman", "5.4.2", "5.8.2"],
    ["LLVM", "19", "21"],
    ["PHP", "8.4.24", "8.5.8"],
    ["MariaDB", "11.8.8", "12.3.2"],
    ["Samba", "4.22.11", "4.23.10"],
    ["Git", "2.51.0", "2.53.0"],
])
tf = _tb(s, Inches(0.7), Inches(6.2), Inches(11.9), Inches(0.6))[1]
p = tf.paragraphs[0]
_run(p, "QEMU naik ke major baru, MariaDB ke seri 12, PHP ke 8.5.  ",
     16, INK, bold=True)
_run(p, "·  QEMU jumps to a new major, MariaDB to the 12 series, PHP to 8.5.",
     14, INK_SOFT, italic=True)
footer(s)

# ---- Slide 17: Lifecycle ---------------------------------------------------
s = add_slide()
header(s, "Support", "Siklus Hidup & Dukungan", "Lifecycle & Support")
bullets(s, Inches(2.4), [
    ("24 bulan dukungan komunitas.",
     "24 months of community support."),
    ("Rilis selaras dengan SLES 16.1 → pembaruan maintenance mengalir langsung ke Leap.",
     "Released in sync with SLES 16.1 → maintenance updates flow directly to Leap."),
    ("Tidak ada jeda antara rilis dan pembaruan pertama.",
     "No gap between release and first updates."),
])
footer(s)

# ---- Slide 18: Architectures -----------------------------------------------
s = add_slide()
header(s, "Platforms", "Arsitektur & Kebutuhan Sistem",
       "Architectures & System Requirements")
tf = _tb(s, Inches(0.7), Inches(2.35), Inches(11.9), Inches(0.9))[1]
p = tf.paragraphs[0]
_run(p, "Arsitektur  ·  ", 18, INK, bold=True)
_run(p, "architectures", 16, INK_SOFT, italic=True)
p = tf.add_paragraph(); p.space_before = Pt(6)
_run(p, "x86_64 (v2+)    aarch64    ppc64le    s390x", 22, GREEN_DARK, bold=True)
bullets(s, Inches(3.55), [
    ("Prosesor dual-core 2 GHz, minimal x86-64-v2 (32-bit ia32 nonaktif default).",
     "Dual-core 2 GHz CPU, minimum x86-64-v2 (legacy 32-bit ia32 disabled by default)."),
    ("RAM 2 GB (+ beban kerja) & Disk 40 GB+.",
     "2 GB RAM (+ workload) & 40 GB+ disk."),
    ("Port DVD / USB untuk media instalasi.",
     "DVD / USB port for installation media."),
], size_en=19, size_id=14)
footer(s)

# ---- Slide 19: Download ----------------------------------------------------
s = add_slide()
header(s, "Install", "Cara Mendapatkan & Instal", "Getting & Installing")
bullets(s, Inches(2.3), [
    ("Unduh dari get.opensuse.org/leap/16.1.",
     "Download from get.opensuse.org/leap/16.1."),
    ("Offline image (~4.2 GiB) — direkomendasikan.",
     "Recommended."),
    ("Network image (~739 MiB) — hemat bandwidth.",
     "Bandwidth-friendly."),
    ("Immutable self-install, Minimal VM, dan OEM images.",
     "Also Minimal VM and OEM images."),
    ("Verifikasi dengan checksum & GPG signature.",
     "Verify with checksum & GPG signature."),
], size_en=18, size_id=14)
footer(s)

# ---- Slide 20: Indonesia Local Mirrors -------------------------------------
s = add_slide()
header(s, "Install · Mirror Lokal", "Mirror ISO Lokal Indonesia",
       "Indonesian local servers for openSUSE Leap 16.1 ISOs")
table_slide(s, [
    ["Penyedia · Provider", "Lokasi · Location", "URL Mirror"],
    ["Komunitas openSUSE-ID", "Jakarta", "https://download.opensuse.id/distribution/leap/16.1/"],
    ["KLAS (Arek Suroboyo)", "Surabaya", "https://buaya.klas.or.id/opensuse/distribution/leap/16.1/"],
    ["Biznet Gio Cloud", "Indonesia", "https://mirror.biznetgio.com/opensuse/"],
    ["Universitas Gadjah Mada", "Yogyakarta", "https://repo.ugm.ac.id/iso/opensuse/"],
    ["UDINUS (Pinguin)", "Semarang", "https://pinguin.dinus.ac.id/iso/opensuse/"],
], top=Inches(2.35), col_widths=[Inches(3.4), Inches(2.2), Inches(6.3)], font_size=15)
tf = _tb(s, Inches(0.7), Inches(5.75), Inches(11.9), Inches(0.9))[1]
p = tf.paragraphs[0]
_run(p, "MirrorCache otomatis memilih rute terdekat lewat get.opensuse.org/leap/16.1 — daftar lengkap di mirrors.opensuse.org.",
     15, INK, bold=True)
p2 = tf.add_paragraph(); p2.space_before = Pt(4)
_run(p2, "MirrorCache auto-routes to the nearest mirror via get.opensuse.org/leap/16.1 — full list at mirrors.opensuse.org.",
     14, INK_SOFT, italic=True)
footer(s)

# ---- Slide 21: Upgrade -----------------------------------------------------
s = add_slide()
header(s, "Upgrade", "Migrasi dari Leap 16.0", "Upgrading from Leap 16.0")
bullets(s, Inches(2.4), [
    ("Gunakan opensuse-migration-tool (direkomendasikan) dari sistem yang berjalan.",
     "Use opensuse-migration-tool (recommended) from the running system."),
    ("Atau Online Upgrade dengan zypper (upgrade offline DVD/USB tidak tersedia di Agama).",
     "Or Online Upgrade with zypper (offline DVD/USB upgrade is removed in Agama)."),
    ("Petunjuk: en.opensuse.org/SDB:System_upgrade",
     "Guide at en.opensuse.org/SDB:System_upgrade."),
], size_en=19, size_id=14)
footer(s)

# ---- Slide 22: Get involved ------------------------------------------------
s = add_slide()
header(s, "Community", "Ikut Berkontribusi", "Get Involved")
bullets(s, Inches(2.4), [
    ("Coba Leap 16.1 dan laporkan bug ke Bugzilla.",
     "Try Leap 16.1 and report bugs to Bugzilla."),
    ("Bantu terjemahan, dokumentasi, paket (OBS), dan acara.",
     "Help with translation, documentation, packaging (OBS), and events."),
    ("Dapatkan openSUSE Kudos badge.",
     "Earn an openSUSE Kudos badge."),
])
footer(s)

# ---- Slide 23: Install fest ------------------------------------------------
s = add_slide()
header(s, "Install Fest", "Install Fest!",
       "Sesi instalasi bersama · group install session")
bullets(s, Inches(2.4), [
    ("Bawa laptop, kita install bareng Leap 16.1.",
     "Bring your laptop — let's install Leap 16.1 together."),
    ("Coba Immutable Mode atau desktop favoritmu.",
     "Try Immutable Mode or your favourite desktop."),
    ("Butuh bantuan? Tanya komunitas.",
     "Need help? Ask the community."),
])
footer(s)

# ---- Slide 24: Get in Touch ------------------------------------------------
s = add_slide()
header(s, "Contact", "Kontak · Get in Touch")
plain_bullets(s, Inches(2.5), [
    "GitHub — https://github.com/didietap",
    "LinkedIn — https://www.linkedin.com/in/didiet-a-pambudiono",
    "Email — pambudiono@opensuse.org",
    "Telegram — @didiet_ap",
])
tf = _tb(s, Inches(0.7), Inches(4.8), Inches(11.9), Inches(0.6))[1]
p = tf.paragraphs[0]
_run(p, "Mohon perkenalkan diri saat pertama kali menghubungi.  ",
     15, INK, italic=True)
_run(p, "·  Please introduce yourself the first time you contact me.",
     14, INK_SOFT, italic=True)
footer(s)

# ---- Slide 25: Thanks ------------------------------------------------------
s = add_slide()
_rect(s, 0, 0, SW, SH, DARK_BG2)
_rect(s, 0, Inches(6.9), SW, Inches(0.6), GREEN)
_rect(s, 0, Inches(6.75), SW, Inches(0.15), TEAL)
tf = _tb(s, Inches(0.9), Inches(1.7), Inches(11.5), Inches(2.2))[1]
p = tf.paragraphs[0]; _run(p, "Terima Kasih", 60, WHITE, bold=True)
p = tf.add_paragraph(); _run(p, "Thank You · Q&A", 34, GREEN)
tf = _tb(s, Inches(0.9), Inches(3.9), Inches(11.5), Inches(1.8))[1]
p = tf.paragraphs[0]
_run(p, "openSUSE Leap 16.1", 24, WHITE, bold=True)
_run(p, "  —  Stabil, Bebas, dan Siap.", 22, WHITE)
p = tf.add_paragraph(); p.space_before = Pt(6)
_run(p, "Stable, free, and ready.", 18, RGBColor(0xDF, 0xF0, 0xCB), italic=True)
p = tf.add_paragraph(); p.space_before = Pt(12)
_run(p, "Didiet Agus Pambudiono", 20, WHITE, bold=True)
_run(p, "  ·  SRE / DevOps Engineer", 17, RGBColor(0xDF, 0xF0, 0xCB), italic=True)
tf = _tb(s, Inches(0.9), Inches(5.9), Inches(11.5), Inches(0.6))[1]
p = tf.paragraphs[0]
_run(p, "get.opensuse.org · news.opensuse.org · KLuB, openSUSE-ID",
     16, RGBColor(0xBF, 0xD8, 0xB0))

out = "openSUSE-Leap-16.1-Release-Party.pptx"
prs.save(out)
print("Saved", out, "with", len(prs.slides), "slides")
