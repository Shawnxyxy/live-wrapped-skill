# Spotify Wrapped 2026 Visual System (v3)

This document defines the authentic **Spotify Wrapped 2026** visual language fused with an **Abstracted Straight-Line Liquid Soundwave 3D Globe** for `Live Wrapped`.

## 1. Four Core Pillars (Why v3 Looks Like Official Spotify Wrapped 2026)

1. **WebGL Liquid Thermal Topographic Contour Shader**:
   - Full-bleed GLSL fragment shader (`createThermalRenderer`) using 2-stage domain-warped simplex noise folded into crisp **thermal heat-map color bands**, subtle topographic elevation isolines, and analog film grain — NOT thin wireframe strokes or flat colors.
   - 4 switchable palettes:
     - `PRISM` (P1 & Skin 1): `#06060C` → `#1A2AFF` → `#F21E5F` → `#FF6B1A` → `#E2FF3E`
     - `CORAL` (P2 & Skin 2): `#0E040A` → `#B81142` → `#FF3314` → `#FF8A1F` → `#FFF1A8`
     - `ICE LIME` (P4 & Skin 3): `#050A1E` → `#1A3BFF` → `#00D4FF` → `#D8FF3E` → `#F4FFBA`
     - `LAVENDER` (P6 & Skin 4): `#0B0520` → `#6E3BFF` → `#BE80FF` → `#FF47B3` → `#FFB56B`
2. **Embedded Condensed Slanted Display Fonts (SIL OFL 1.1)**:
   - **Smiley Sans (得意黑)** (`assets/smiley-sans.woff2`): naturally condensed & oblique Chinese poster font.
   - **Archivo Black** (`assets/archivo-black.woff2`) & **Syne 800** (`assets/syne-800.woff2`): bold slanted Spotify 2026 display numerals & wordmarks.
   - Embedded offline as Base64 `@font-face` so both DOM slides and `1080×1920` Canvas 2D posters render identically offline.
3. **Full-Bleed Gig-Poster Editorial Layouts (Zero SaaS Dashboard Boxes)**:
   - Raw oversized numerals & titles pressed directly onto the thermal field with subtle legibility scrims and crisp horizontal hairline rules — no grey rounded card grids.
4. **WebGL Thermal Soundwave 3D Globe (Page 3 — Deeply Unified with Spotify 2026 PRISM)**:
   - Set against a **dark thermal editorial backdrop** (`#05050B` with subtle breathing PRISM atmospheric blooms and faint architectural topographic contour rings — no planetarium starfield).
   - Ray-casted dark obsidian-indigo glass sphere with a thermal PRISM Fresnel rim (electric cobalt ↔ hot magenta with acid-lime crest) and **zero ocean clutter** and **zero flight arcs**.
   - **48-band pure straight horizontal glowing soundwave bars** clipped to abstracted continent silhouettes (built offline from `assets/earth-topology.jpg` + `assets/earth-night.jpg` **red channel only**).
   - **60fps liquid motion**: crossing wave bar-thickness breathing, flowing cobalt → violet → magenta light currents, and outward concert-city acoustic ripples igniting magenta → tangerine → acid-lime (`#E2FF3E`).
   - Sharp editorial `44×44` (`6px` radius) white-bordered photo bubbles, acid-lime `#E2FF3E` cluster badges with dark ink numerals, **all-zoom collision avoidance** with delicate white anchor leader ticks, bottom-left Smiley Sans poster title (`你的现场声浪星图`) + mono stats, and a crisp hairline segmented zoom/reset bar.

## 2. Photo Hygiene & Offline Fallback Policy (Option B)

- **Strictly offline / user-owned imagery**: never call external music platform APIs to scrape artist portraits or album covers.
- **Souvenir / poster screenshots & live photos**: crop out iPhone status bars & app chrome via `coverCrop: [xPct, yPct, wPct, hPct]` for `coverImage`; keep the full screenshot as `ticketImage` for detail sheet & lightbox proof.
- **White-background order screenshots or text-only entries** (`coverMode: "poster"` or empty `image`): automatically render a `480×480` **dark Swiss-editorial city-code typographic cover** (`GZ`, `HK`, `SH`, `BJ`, etc.) with micro-grid and 5 equalizer bars — crisp, cohesive, zero cartoon blobs — while clicking any card/pin still opens the authentic original order screenshot (`ticketImage`).

## 3. Asset Credits & Licenses

- **Earth at Night (Black Marble) & Earth Topology**: Public Domain (NASA Earth Observatory / `three-globe` mirror).
- **Smiley Sans (得意黑)**: SIL Open Font License 1.1 (`atelier-anchor/smiley-sans`).
- **Archivo Black & Syne**: SIL Open Font License 1.1 (Fontsource / Google Fonts).
