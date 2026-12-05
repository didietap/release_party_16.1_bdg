# Take the Leap 16.1: Yang Baru & Mode Immutable

Bilingual (EN · ID) presentation deck for an openSUSE Leap 16.1 release party,
presented by **Didiet Agus Pambudiono** (SRE / DevOps Engineer).
All formats carry the same content and the openSUSE green branding.

The deck opens with a short bilingual intro section — what openSUSE is, the
Indonesian community (opensuse.id), what we have done, how to pick a distro,
and openSUSE Leap vs. Tumbleweed — before moving into the Leap 16.1 release
highlights.

## Files

| File | Format | Notes |
|------|--------|-------|
| `openSUSE-Leap-16.1-Release-Party.md` | Markdown | Marp-compatible source (`---` separates slides). Edit this as the "source of truth". |
| `openSUSE-Leap-16.1-Release-Party.html` | HTML | Self-contained **Reveal.js** slideshow. Open in any browser (needs internet for the CDN). |
| `openSUSE-Leap-16.1-Release-Party.pptx` | PowerPoint | 16:9 deck, opens in LibreOffice Impress / MS PowerPoint. |
| `openSUSE-Leap-16.1-Release-Party.pdf` | PDF | 16:9 PDF export, good for sharing/printing. |
| `build_pptx.py` | Python | Generator for the `.pptx`. Re-run to rebuild after edits. |

## How to use

- **Present in a browser:** open `openSUSE-Leap-16.1-Release-Party.html` (press `F` for fullscreen, `Esc` for overview, arrow keys to navigate).
- **Present in Impress/PowerPoint:** open the `.pptx`.
- **Regenerate the PPTX** after editing content:
  ```bash
  python3 build_pptx.py          # requires: pip install python-pptx
  ```
- **Render the Markdown with Marp** (optional):
  ```bash
  npx @marp-team/marp-cli openSUSE-Leap-16.1-Release-Party.md -o deck.pdf
  ```

## Event

- **Venue:** Garuda Spark Innovation Hub Bandung
- **Date:** Dec 5, 2026
- **Time:** 01.00PM - 05.00PM (GMT +7)
- **Organizer:** KLuB, openSUSE-ID

## Presenter

- **Didiet Agus Pambudiono** — SRE / DevOps Engineer
- GitHub — <https://github.com/didietap>
- LinkedIn — <https://www.linkedin.com/in/didiet-a-pambudiono>
- Email — <pambudiono@opensuse.org>
- Telegram — [@didiet_ap](https://t.me/didiet_ap)

## Sources

- openSUSE News — "Leap Heads Into Release Candidate Phase" (2026-09-24)
- openSUSE Roadmap — Leap 16.1 schedule (GA 2026-11-03)
- get.opensuse.org/leap/16.1
- openSUSE News — "People of openSUSE: Masim Sugianto" (openSUSE-ID, 2007)
- openSUSE News — openSUSE.Asia Summit 2016 / 2019 / 2026 (Indonesia)
