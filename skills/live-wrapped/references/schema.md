# Live Wrapped JSON Schema

The `wrapped.template.html` consumes a single JSON object injected at `window.__LIVE_WRAPPED_DATA__`. `scripts/build.py` validates, enriches computed metrics, compresses local images into Base64 data URIs, and embeds the final JSON directly into the standalone HTML.

## Top-Level Structure

```json
{
  "meta": {
    "title": "LIVE WRAPPED",
    "subtitle": "你的线下演出现场年度档案",
    "userName": "@yourname",
    "mode": "auto",
    "yearLabel": "",
    "domain": "live",
    "homeCity": {
      "name": "深圳",
      "enName": "Shenzhen",
      "lat": 22.5431,
      "lng": 114.0579
    },
    "currency": "¥"
  },
  "shows": [ ... ],
  "highlights": {
    "topArtist": {
      "name": "祁紫檀",
      "enName": "Qi Zitan",
      "showCount": 1,
      "cities": ["深圳"],
      "powerScore": 968,
      "featuredShowId": "qizitan-sz-2026",
      "quote": "在海上世界的夜色与灯海里，把整座城市的孤独唱成合唱。"
    },
    "persona": {
      "code": "TYPE-04 // CROSS-CITY DRIFTER",
      "titleEn": "CROSS-CITY LIVE DRIFTER",
      "titleZh": "跨城奔赴现场漫游者",
      "description": "从大湾区 Livehouse 到太平洋彼岸的体育馆，你把每一张票根都活成了真实的坐标。",
      "bookTitle": "声浪与登机牌",
      "bookSubtitle": "在散场后的晚风里收集每一座城的回响",
      "traits": ["跨城特种兵", "Livehouse 信徒", "夜间星图玩家"]
    },
    "featuredCardIds": [],
    "milestones": {
      "openingShowId": "",
      "farthestShowId": "",
      "busiestPeriodLabel": "2026 Q2–Q4",
      "closingShowId": ""
    }
  }
}
```

## Field Reference

### `meta`
| Field | Type | Notes |
| :--- | :--- | :--- |
| `title` | string | Main display title (default `"LIVE WRAPPED"`). |
| `subtitle` | string | Localized subtitle shown on Page 1 & Page 7. |
| `userName` | string | Optional handle displayed on the Page 2 thermal receipt (omitted from Page 1 cover and Page 7 poster for minimal editorial cleanliness). |
| `mode` | `"auto" \| "single-year" \| "multi-year"` | Default `"auto"`. Automatically detects whether all dates fall in one year (`2026`) or span multiple years (`2025–2026`). |
| `yearLabel` | string | Optional override. When empty, `build.py` sets `"2026"` for single-year or `"2025–2026"` for multi-year. |
| `domain` | `"live" \| "travel" \| "cinema" \| "sports" \| "food"` | Default `"live"`. Allows generalizing labels/copy effortlessly. |
| `homeCity` | object \| null | `{ name, enName, lat, lng }` WGS-84. When present, Haversine distance sums `homeCity → away show` (one-way 奔赴距离); if omitted, sums sequential show-to-show legs. |
| `currency` | string | Default `"¥"`. |

### `shows[]`
| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `id` | string | Yes | Unique slug. |
| `artist` | string | Yes | Primary artist / event name (Chinese or local). |
| `artistEn` | string | No | English subtitle / romanization. |
| `tour` | string | Yes | Tour / edition title. |
| `city` | string | Yes | City name in Chinese (e.g. `"广州"`). |
| `cityEn` | string | No | City name in English (e.g. `"Guangzhou"`). |
| `country` | string | No | Country/region (default `"中国"`). |
| `venue` | string | Yes | Exact venue name (e.g. `"MAO Livehouse 深圳·海上世界"`). |
| `lat` | number | Yes | **Verified WGS-84 latitude of the exact venue** (NOT city hall/center). |
| `lng` | number | Yes | **Verified WGS-84 longitude of the exact venue**. |
| `date` | string | Yes | ISO `YYYY-MM-DD` (exact ticket date, never fabricated). |
| `time` | string | No | `HH:mm`. |
| `seat` | string | No | Seat, section, or ticket tier (`"看台1区 3排17号"`, `"VIP 站票"`). |
| `price` | number | No | Face/paid value in `meta.currency` (`0` if gift/free). |
| `platform` | string | No | `"大麦"`, `"猫眼"`, `"秀动"`, `"Ticketmaster"`, `"实体票"`, etc. |
| `venueType` | string | No | `"arena" \| "livehouse" \| "festival" \| "dome" \| "hall"`. |
| `image` | string | No | Local path (relative to JSON or absolute) or `data:` URI for a user-uploaded live photo, stub, or ticket screenshot. Preserved intact as `ticketImage` for proof inspection inside detail sheet & lightbox. Never scraped from external music APIs. |
| `coverCrop` | `[x, y, w, h]` | No | Optional normalized crop rect (`0–1`) used by `scripts/build.py` to strip phone status bars / app chrome for `coverImage` (cards, globe pins, posters). |
| `coverMode` | `"auto" \| "poster"` | No | Use `"poster"` on white-background order screenshots so cards, globe pins, and filter avatars fall back to a crisp dark Swiss-editorial city-code cover (`GZ`, `HK`, `SH`, `BJ`, etc.) while keeping the full original order as `ticketImage`. |
| `accentColor` | string | No | Optional hex color used for cover aura & pin glow. |
| `note` | string | No | One-line memory note shown in ticket detail sheet. |

### `computed` (Auto-populated by `scripts/build.py`)
- `totalShows`: number
- `totalCities`: number (unique cities)
- `totalVenues`: number (unique venues)
- `totalCountries`: number (unique countries)
- `totalDistanceKm`: integer (Haversine sum)
- `distanceMode`: `"from-home"` | `"sequential"`
- `totalSpend`: number (rounded to 2 decimals)
- `years`: sorted integer array (e.g. `[2025, 2026]`)
- `isMultiYear`: boolean
- `yearSpanLabel`: string (e.g. `"2025–2026"` or `"2026"`)
- `spanDays`: integer (days between earliest and latest show)
- `busiestMonth`: string (e.g. `"2026.10"`)
- Each show also receives `distanceFromHomeKm` (integer).

## Generalizing to Other Domains

The exact same schema & template can wrap other life experiences with a single prompt:
- **Travel Wrapped (`domain: "travel"`)**: `artist` → 目的地/主题, `tour` → 行程名, `venue` → 核心地标/酒店, `platform` → 机票/酒店平台.
- **Cinema Wrapped (`domain: "cinema"`)**: `artist` → 导演/主演, `tour` → 影片名, `venue` → 影院厅号, `platform` → 猫眼电影/淘票票.
- **Sports Wrapped (`domain: "sports"`)**: `artist` → 对阵主队/赛事, `tour` → 赛季轮次, `venue` → 球场名称.
- **Dining Wrapped (`domain: "food"`)**: `artist` → 餐厅名, `tour` → 菜系/招牌菜, `venue` → 商圈门店.
