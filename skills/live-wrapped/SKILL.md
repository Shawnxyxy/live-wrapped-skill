---
name: live-wrapped
description: Generate a Spotify Wrapped 2026-inspired interactive annual live-music recap (single-file offline HTML + interactive 3D Abstracted Straight-Line Liquid Soundwave Globe + thermal receipt + holographic artist trading card + 4-skin 1080×1920 PNG poster export) from concert tickets, screenshots, physical stubs, live photos, or text lists. Trigger whenever the user asks for an annual concert/livehouse/festival summary, 演出年度总结, 演出年报, 演唱会总结, 现场年度报告, live wrapped, concert wrapped, or wants to turn tickets into a Wrapped-style shareable story or poster.
---

# Live Wrapped Skill

Turn scattered live-music tickets (Damai 大麦, Maoyan 猫眼, ShowStart 秀动, Ticketmaster, physical stubs, live photos, or plain text lists) into a single-file, zero-dependency, Spotify Wrapped 2026-aesthetic interactive Story HTML — complete with an **interactive 3D Abstracted Straight-Line Liquid Soundwave Globe** and native Canvas `1080×1920` PNG poster export. Zero external network calls at build time or runtime.

Before generating output, read:
- [references/spotify-design.md](references/spotify-design.md) — visual system, palette tokens, typography, and aesthetic red lines.
- [references/schema.md](references/schema.md) — exact JSON schema and domain generalization guide.

---

## Workflow

### Step 1: Multimodal Visual Ticket Extraction (NO Regex OCR)
Read every ticket screenshot, souvenir card, physical ticket photo, or text list **directly with your own multimodal vision**. Never write fragile regex/OCR scripts.

Extract for each show:
- `artist` & `artistEn` (if applicable)
- `tour` (exact tour/edition title)
- `city`, `cityEn`, `country`
- `venue` (exact full venue name, e.g., `MAO Livehouse 深圳·海上世界`, NOT just `深圳`)
- `date` (`YYYY-MM-DD`, exact date from ticket — **never fabricate or shift dates**)
- `time` (`HH:mm`, if visible)
- `seat` (section/row/seat or VIP ticket tier/serial number)
- `price` (numeric paid/face value)
- `platform` (`大麦`, `猫眼`, `秀动`, `Ticketmaster`, `实体票`, etc.)
- `venueType` (`arena` | `livehouse` | `festival` | `dome` | `hall`)
- `image` (local absolute path to the user's ticket/photo so it embeds cleanly in the HTML)
- `coverCrop` (`[xPct, yPct, wPct, hPct]`, optional — when a screenshot is a souvenir ticket surrounded by iPhone status bars/app buttons, visually pick the clean central artwork rectangle so cards & globe pins look editorial)
- `coverMode` (`"poster"`, optional — use on white-background app order screenshots so cards, globe pins, and artist filter avatars show a clean dark Swiss-editorial city-code poster such as `GZ`, `HK`, `SH`, `BJ` while preserving the full real order screenshot for click-to-inspect proof in detail sheets & lightboxes!)
- `note` (optional concise one-line highlight memory)

**Avatar & Cover Policy (Strict Offline — Option B):**
- **NEVER call external music platform APIs** (iTunes, Deezer, Spotify, etc.) to scrape artist portraits or album covers.
- All visuals come strictly from user-uploaded live photos, physical stubs, or cropped souvenir tickets (`coverCrop`).
- When a show only has a plain order screenshot (`coverMode: "poster"`) or no image (`image: ""`), let the template automatically fall back to its dark Swiss-editorial city-code cover (`GZ`, `HK`, `SH`, `BJ`, etc.).
- If a critical field (like price or seat) is truly absent, use `0` / `""` rather than inventing fake values.

### Step 2: Smart Date-Span Adaptation
Never silently drop a user's ticket!
1. **All tickets fall in one year** (e.g., all `2026`): generate a single-year report (`2026 LIVE WRAPPED`).
2. **Tickets span multiple years** (e.g., `2025` and `2026`) and user did NOT restrict the year: keep **all** tickets and automatically set multi-year mode (`2025–2026 LIVE WRAPPED`), enabling year filtering inside the Page 3 3D globe.
3. **User explicitly said "只要 2026 年度总结"**, yet uploaded tickets from earlier years: ask **one concise question** confirming whether to keep them all as a multi-year archive (e.g., `2025–2026 合集`) or filter strictly to `2026`.

### Step 3: Strict WGS-84 Venue Coordinate Verification
Every show's `lat` and `lng` MUST be the **verified WGS-84 coordinates of the exact venue building** — **NEVER fall back to a city center or city hall**:
- Example: `MAO Livehouse 深圳·海上世界` MUST be `22.4860, 113.9117` (Nanshan Shekou Sea World), **NOT** Futian Civic Center (`22.5431, 114.0579`).
- Example: `广州亚运城综合体育馆` is `22.9442, 113.4770` (Panyu), **NOT** Tianhe CBD.
- Double-check ambiguous venue names (e.g., cities with multiple MAO Livehouse branches) via web search or knowledge before finalizing JSON.

Ask the user for their `homeCity` only if helpful and unknown; otherwise infer the most frequent home hub or leave `homeCity: null` (the builder automatically switches to sequential city-to-city distance).

### Step 4: Write Editorial Copy, Trading Card & Persona
Generate sharp, Spotify Wrapped 2026-style bilingual copy (punchy, rhythmic, zero cliché paragraphs):
- `highlights.topArtist`: highlight the artist with the highest show count (or most memorable real-ticket souvenir card), with `featuredShowId`.
- `highlights.featuredCardIds` (optional): array of up to 3 show IDs for Page 4's Trading Cards. Leave empty/omitted for automatic objective selection (`开年第一场 / 开篇第一场` → `最远奔赴` → `年尾最后一场 / 收官现场`), or populate whenever the user asks to swap specific shows onto Page 4 and rebuild.
- `highlights.persona`: tailor based on the real data:
  - Many cross-city/overseas legs → `CROSS-CITY LIVE DRIFTER · 跨城奔赴现场漫游者`
  - Mostly Livehouses → `MIDNIGHT LIVEHOUSE KEEPER · 深夜现场守夜人`
  - Mostly arenas/domes → `STADIUM ANTHEM ARCHITECT · 万人合唱共振体`
  - Balanced/festivals → `ACOUSTIC NOMAD · 声浪巡礼漫游者`
- Include `bookTitle` & `bookSubtitle` for Spotify 2026's **"Your Year as a Book"** card (e.g., `《声浪与登机牌》`).

### Step 5: Build the Standalone HTML (Use `scripts/build.py`, Do NOT Rewrite Template)
Write the JSON file (e.g., `live-wrapped-data.json`) and run:

```bash
python3 <skill_dir>/scripts/build.py \
  --data live-wrapped-data.json \
  --output 2026-live-wrapped.html
```

Why? `scripts/build.py`:
- Inlines the skill's bundled public-domain `earth-night.jpg` and `earth-topology.jpg` textures (used solely offline as land-silhouette masks for the WebGL **Soundwave Globe** — zero runtime network requests) and open-source display fonts (`Smiley Sans` / `Archivo Black` / `Syne`).
- Uses Python 3 stdlib + macOS `sips` (or Pillow fallback) to compress user-provided images (`max-dim 900`, JPEG `82%`), apply optional `coverCrop`, and embed Base64 data URIs (`coverImage` + full `ticketImage`).
- Computes exact Haversine distance, unique cities/venues, total spend, year span, and milestones.
- Injects safely into `templates/wrapped.template.html` so design quality never drifts across runs.

Only edit `wrapped.template.html` directly if the user explicitly asks for custom styling, new slides, or a different color skin.

### Step 6: Deliver & Generalize
Return the generated single-file HTML path and a concise summary of stats (shows, cities, venues, distance, spend, year span). Remind the user they can:
- Double-click the HTML offline to swipe all 7 slides.
- Drag & zoom the Page 3 **3D Thermal Soundwave Globe** (regional auto-framing, staggered photo/city pop-in, 4-stop zoom, artist/year filtering, automatic all-zoom pin collision avoidance with anchor leader ticks, and click-to-inspect ticket detail sheets — clicking acid-lime cluster badges zooms in to split nearby venues).
- Open the Page 2 **观演小票** thermal receipt easter egg.
- Switch 4 Spotify 2026 skins on Page 7 (with automatic **Top 5 Artists** ranking by show count), and export **any of the 7 slides** as a native `1080×1920` 9:16 HD PNG poster for Xiaohongshu / Moments (Pages 1–6 via the top-right `保存` pill, Page 7 via the bottom swatch bar & `保存海报` button).

To repurpose into **Travel / Cinema / Sports / Dining Wrapped**, update `meta.domain`, `meta.title`, `meta.subtitle`, and map fields per `references/schema.md`.
