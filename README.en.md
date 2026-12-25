# Live Wrapped — Annual Live Concert Recap Agent Skill

[简体中文](./README.md) | **English**

> Turn scattered concert tickets, souvenir stubs, and live photos (Damai, Maoyan, ShowStart, Ticketmaster, or plain text lists) into a single-file, zero-dependency, offline-ready **Spotify Wrapped 2026–style** interactive Story HTML — complete with a **3D liquid soundwave globe**, 4 thermal skins, and per-slide `1080×1920` PNG poster export.

![Live Wrapped Preview](docs/preview.jpg)

MIT License · Works with **Claude Code / Antigravity / Cursor / Codex / OpenClaw**

---

## ✨ Highlights

- **WebGL Thermal Topographic Contour Engine**: Native GLSL fragment shader rendering liquid thermal color bands, delicate topographic isolines, and film grain across 4 palettes (`PRISM` / `CORAL` / `ICE LIME` / `LAVENDER`) with minimalist editorial typography.
- **Offline Embedded Display Fonts**: Bundles **Smiley Sans**, **Archivo Black**, and **Syne 800** locally as Base64 `@font-face` so both live slides and exported `1080×1920` Canvas posters match identically offline.
- **Interactive 3D Thermal Soundwave Globe (Slide 3)**:
  - 48 pure straight horizontal glowing soundwave bars clipped to abstracted continent silhouettes (built offline from `earth-topology.jpg` and `earth-night.jpg` — no ocean clutter, no flight arcs): cobalt / violet / magenta ambient waves with 60fps liquid breathing, surging into magenta / tangerine / acid-lime acoustic ripples around concert cities.
  - Regional auto-framing based on your shows (East Asia, Southeast Asia, Europe/Americas, Oceania, etc.), staggered photo and label pop-ins, all-zoom pin collision avoidance with hairline white anchor ticks, 4-stop smooth zoom, acid-lime cluster count badges, and artist / year filter `FlyTo`.
- **Offline Privacy-First Photo Pipeline**:
  - **Zero external music API calls** — no network timeouts, no mismatched artist portraits, and no portrait copyright risks. Everything builds and runs completely offline.
  - Souvenir tickets and live photos automatically strip phone status bars and app chrome (`coverCrop`). Plain white order screenshots or text-only entries (`coverMode: "poster"`) gracefully fall back to dark Swiss-editorial **city-code covers** (`GZ` / `HK` / `SH` / `BJ`), while tapping any card or lightbox always preserves the **full original ticket screenshot** as proof.
- **7 Full-Bleed Slides + Per-Slide PNG Export + Thermal Receipt**: Includes opening show cover, animated mega-stats with a thermal receipt modal, 3D soundwave globe, holographic tilted trading card, editorial ticket collage wall, geometric persona totem with "Your Year as a Book", and a 4-skin final poster with automatic **Top 5 Artists** ranking. **Every single slide (1–7)** exports natively as a `1080×1920` 9:16 PNG (frosted `保存` pill on Slides 1–6; swatch bar & export CTA on Slide 7).
- **Smart Single-Year & Multi-Year Adaptation**: Automatically renders `2026 LIVE WRAPPED` when all tickets share one year, or keeps every ticket as `2025–2026 LIVE WRAPPED` with in-globe year filtering when tickets span multiple years.

---

## 🚀 Quick Start (3 Steps)

1. Install the skill into your agent:

```bash
# Option A: One-line CLI install
npx skills add Shawnxyxy/live-wrapped-skill

# Option B: Clone and copy manually
git clone https://github.com/Shawnxyxy/live-wrapped-skill.git
cd live-wrapped-skill
cp -r skills/live-wrapped ~/.claude/skills/   # Claude Code
cp -r skills/live-wrapped ~/.agents/skills/   # Antigravity / Universal
```

2. Send your ticket screenshots, physical ticket photos, live shots, or a plain text list to your agent and say: **"Create my Live Wrapped concert recap."**
3. Double-click the generated single-file HTML to swipe offline, drag and zoom the 3D soundwave globe, switch 4 thermal skins on the final slide, and save **any slide** as a crisp `1080×1920` PNG poster.

> 💡 You can also repurpose the exact same schema in one prompt for **Travel / Cinema / Sports / Dining Wrapped** — see [schema.md](./skills/live-wrapped/references/schema.md).

## 🛠️ Manual CLI Build

```bash
python3 skills/live-wrapped/scripts/build.py \
  --data examples/demo-data.json \
  --output examples/demo-2026-live-wrapped.html
```

---

## 📂 Repository Structure

```text
live-wrapped-skill/
├── README.md                          # Simplified Chinese README
├── README.en.md                       # English README
├── LICENSE                            # MIT License
├── docs/
│   └── preview.jpg                    # 4-panel horizontal showcase banner
├── examples/
│   ├── assets/                        # Desensitized sample ticket screenshots
│   ├── demo-data.json                 # Sample dataset (2 stubs + 5 real venues)
│   └── demo-2026-live-wrapped.html    # Ready-to-open offline single-file demo
└── skills/live-wrapped/
    ├── SKILL.md                       # Agent workflow instructions
    ├── assets/                        # Offline earth silhouette masks & SIL OFL fonts
    ├── references/
    │   ├── spotify-design.md          # Visual system & design guardrails
    │   └── schema.md                  # JSON schema & cross-domain guide
    ├── scripts/build.py               # Zero-dependency image packer & builder
    └── templates/wrapped.template.html
```

## 📜 Credits & License

- **Earth at Night & Earth Topology**: NASA Earth Observatory (Public Domain, used offline as land-silhouette masks)
- **Smiley Sans**: atelier-anchor (SIL OFL 1.1)
- **Archivo Black & Syne**: Fontsource / Google Fonts (SIL OFL 1.1)
- Code & Template: [MIT License](./LICENSE)
