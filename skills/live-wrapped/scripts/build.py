#!/usr/bin/env python3
"""
Zero-dependency builder for Live Wrapped.
- Embeds local NASA Black Marble earth texture and open-source display fonts
  (Archivo Black, Syne, Smiley Sans) directly into the standalone HTML.
- Compresses user ticket/photo images via macOS `sips` (or Pillow fallback) into Base64.
- Supports smart cover cropping (`coverCrop: [xPct, yPct, wPct, hPct]`) and
  poster fallback (`coverMode: "poster"`) while always keeping `ticketImage` intact
  for authentic proof inspection inside the detail sheet and lightbox.
- Computes Haversine distances, unique city/venue counts, total spend, year span, and milestones.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import json
import math
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

DATA_PLACEHOLDER = "/*__LIVE_WRAPPED_DATA__*/ {}"
EARTH_PLACEHOLDER = "/*__EARTH_TEXTURE_URI__*/ \"\""
TOPO_PLACEHOLDER = "/*__EARTH_TOPO_URI__*/ \"\""
FONTS_PLACEHOLDER = "/*__EMBEDDED_FONTS_CSS__*/"

SMILEY_MAX_EMBED_BYTES = 2_500_000


def haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def get_image_size_sips(sips: str, img_path: Path) -> tuple[int, int] | None:
    try:
        res = subprocess.run(
            [sips, "-g", "pixelWidth", "-g", "pixelHeight", str(img_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            return None
        mw = re.search(r"pixelWidth:\s*(\d+)", res.stdout)
        mh = re.search(r"pixelHeight:\s*(\d+)", res.stdout)
        if mw and mh:
            return int(mw.group(1)), int(mh.group(1))
    except OSError:
        pass
    return None


def compress_image_to_data_uri(
    img_path: Path,
    max_dim: int,
    quality: int,
    crop_pct: list[float] | None = None,
) -> str:
    try:
        exists = img_path.exists()
    except OSError as exc:
        print(f"[warn] Cannot access image ({exc}), falling back to poster cover: {img_path}", file=sys.stderr)
        return ""
    if not exists:
        print(f"[warn] Image not found, falling back to poster cover: {img_path}", file=sys.stderr)
        return ""

    sips = shutil.which("sips")
    if sips:
        with tempfile.TemporaryDirectory() as tmpdir:
            src_for_resize = img_path
            if crop_pct and len(crop_pct) == 4:
                dims = get_image_size_sips(sips, img_path)
                if dims:
                    iw, ih = dims
                    xp, yp, wp, hp = [float(v) for v in crop_pct]
                    ox = max(0, min(iw - 1, round(iw * xp)))
                    oy = max(0, min(ih - 1, round(ih * yp)))
                    cw = max(1, min(iw - ox, round(iw * wp)))
                    ch = max(1, min(ih - oy, round(ih * hp)))
                    cropped = Path(tmpdir) / f"cropped{img_path.suffix or '.png'}"
                    # Copy first so we never mutate user's source image
                    shutil.copy2(img_path, cropped)
                    res_crop = subprocess.run(
                        [sips, "--cropOffset", str(oy), str(ox), "--cropToHeightWidth", str(ch), str(cw), str(cropped)],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.PIPE,
                        check=False,
                    )
                    if res_crop.returncode == 0 and cropped.exists() and cropped.stat().st_size > 0:
                        src_for_resize = cropped

            out_file = Path(tmpdir) / "compressed.jpg"
            cmd = [
                sips,
                "-s", "format", "jpeg",
                "-s", "formatOptions", str(quality),
                "-Z", str(max_dim),
                str(src_for_resize),
                "--out", str(out_file),
            ]
            try:
                res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=False)
                if res.returncode == 0 and out_file.exists() and out_file.stat().st_size > 0:
                    b64 = base64.b64encode(out_file.read_bytes()).decode("ascii")
                    return f"data:image/jpeg;base64,{b64}"
            except OSError:
                pass

    # Optional Pillow fallback for Linux/Windows
    try:
        from io import BytesIO
        from PIL import Image  # type: ignore

        with Image.open(img_path) as im:
            im = im.convert("RGB")
            if crop_pct and len(crop_pct) == 4:
                iw, ih = im.size
                xp, yp, wp, hp = [float(v) for v in crop_pct]
                ox = max(0, min(iw - 1, round(iw * xp)))
                oy = max(0, min(ih - 1, round(ih * yp)))
                cw = max(1, min(iw - ox, round(iw * wp)))
                ch = max(1, min(ih - oy, round(ih * hp)))
                im = im.crop((ox, oy, ox + cw, oy + ch))
            im.thumbnail((max_dim, max_dim))
            buf = BytesIO()
            im.save(buf, format="JPEG", quality=quality, optimize=True)
            b64 = base64.b64encode(buf.getvalue()).decode("ascii")
            return f"data:image/jpeg;base64,{b64}"
    except Exception:
        pass

    mime, _ = mimetypes.guess_type(str(img_path))
    mime = mime or "image/png"
    try:
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    except OSError as exc:
        print(f"[warn] Failed to read image ({exc}), falling back to poster cover: {img_path}", file=sys.stderr)
        return ""
    return f"data:{mime};base64,{b64}"


def build_fonts_css(assets_dir: Path) -> str:
    blocks = []
    font_specs = [
        ("Archivo Black", "archivo-black.woff2", "400", "normal", False),
        ("Syne", "syne-800.woff2", "800", "normal", False),
        ("Smiley Sans", "smiley-sans.woff2", "400 900", "oblique", True),
    ]
    for family, filename, weight, style, is_cjk in font_specs:
        fp = assets_dir / filename
        if fp.exists() and fp.stat().st_size > 1000:
            sz = fp.stat().st_size
            if is_cjk and sz > SMILEY_MAX_EMBED_BYTES:
                print(f"[info] {filename} is {sz/1024:.0f} KB (> limit), using CDN fallback.", file=sys.stderr)
                blocks.append(
                    '@import url("https://cdn.jsdelivr.net/npm/font-smiley-sans@1.0.0/style.min.css");'
                )
                continue
            b64 = base64.b64encode(fp.read_bytes()).decode("ascii")
            blocks.append(
                f"@font-face {{\n"
                f"  font-family: '{family}';\n"
                f"  src: url('data:font/woff2;base64,{b64}') format('woff2');\n"
                f"  font-weight: {weight};\n"
                f"  font-style: {style};\n"
                f"  font-display: block;\n"
                f"}}"
            )
            print(f"[asset] Embedded font {family} ({sz/1024:.1f} KB)")
        elif is_cjk:
            blocks.append(
                '@import url("https://cdn.jsdelivr.net/npm/font-smiley-sans@1.0.0/style.min.css");'
            )
    return "\n".join(blocks)


def build_asset_uri(assets_dir: Path, filename: str, mime: str) -> str:
    fp = assets_dir / filename
    if not fp.exists() or fp.stat().st_size < 1000:
        print(f"[warn] Asset missing at {fp}", file=sys.stderr)
        return ""
    b64 = base64.b64encode(fp.read_bytes()).decode("ascii")
    print(f"[asset] Embedded {filename} ({fp.stat().st_size/1024:.1f} KB)")
    return f"data:{mime};base64,{b64}"


def enrich_data(data: dict, base_dir: Path, max_dim: int, quality: int) -> dict:
    meta = dict(data.get("meta") or {})
    shows = [dict(s) for s in (data.get("shows") or [])]

    shows.sort(key=lambda s: (str(s.get("date") or ""), str(s.get("time") or "")))

    for s in shows:
        raw_img = str(s.get("image") or "").strip()
        cover_mode = str(s.get("coverMode") or "").strip().lower()
        cover_crop = s.get("coverCrop")

        if raw_img.startswith("data:") or raw_img.startswith("http://") or raw_img.startswith("https://"):
            s["ticketImage"] = raw_img
            s["coverImage"] = "" if cover_mode == "poster" else raw_img
        elif raw_img:
            p = Path(raw_img)
            if not p.is_absolute():
                p = (base_dir / p).resolve()
            ticket_uri = compress_image_to_data_uri(p, max_dim=max_dim, quality=quality, crop_pct=None)
            s["ticketImage"] = ticket_uri
            if cover_mode == "poster":
                s["coverImage"] = ""
            elif isinstance(cover_crop, list) and len(cover_crop) == 4:
                s["coverImage"] = compress_image_to_data_uri(
                    p, max_dim=max_dim, quality=max(quality, 84), crop_pct=cover_crop
                )
            else:
                s["coverImage"] = ticket_uri
        else:
            s["ticketImage"] = ""
            s["coverImage"] = ""

        # Keep `image` populated with ticketImage for backward compatibility
        s["image"] = s["ticketImage"]

    hc = meta.get("homeCity")
    has_home = isinstance(hc, dict) and isinstance(hc.get("lat"), (int, float)) and isinstance(hc.get("lng"), (int, float))

    total_dist = 0.0
    total_spend = 0.0
    cities, venues, countries = set(), set(), set()
    years_set = set()
    months = Counter()
    parsed_dates = []

    for idx, s in enumerate(shows):
        if s.get("city"):
            cities.add(str(s["city"]))
        if s.get("venue"):
            venues.add(str(s["venue"]))
        countries.add(str(s.get("country") or "中国"))
        total_spend += float(s.get("price") or 0)

        date_str = str(s.get("date") or "")
        if len(date_str) >= 4 and date_str[:4].isdigit():
            years_set.add(int(date_str[:4]))
        if len(date_str) >= 7:
            months[date_str[:7].replace("-", ".")] += 1
        try:
            parsed_dates.append(dt.date.fromisoformat(date_str[:10]))
        except ValueError:
            pass

        lat = float(s.get("lat") or 0.0)
        lng = float(s.get("lng") or 0.0)
        if has_home:
            d = haversine_km(float(hc["lat"]), float(hc["lng"]), lat, lng)
            s["distanceFromHomeKm"] = round(d)
            if d > 40:
                total_dist += d
        else:
            if idx > 0:
                prev = shows[idx - 1]
                d = haversine_km(float(prev.get("lat") or 0.0), float(prev.get("lng") or 0.0), lat, lng)
                total_dist += d
                s["distanceFromHomeKm"] = round(d)
            else:
                s["distanceFromHomeKm"] = 0

    years = sorted(years_set)
    mode = str(meta.get("mode") or "auto").strip().lower()
    if mode == "single-year":
        is_multi = False
    elif mode == "multi-year":
        is_multi = True
    else:
        is_multi = len(years) > 1

    if not years:
        span_label = "2026"
    elif is_multi and len(years) > 1:
        span_label = f"{years[0]}–{years[-1]}"
    else:
        span_label = str(years[-1])

    if not meta.get("yearLabel"):
        meta["yearLabel"] = span_label

    span_days = max(1, (max(parsed_dates) - min(parsed_dates)).days) if len(parsed_dates) >= 2 else 0
    busiest_month = months.most_common(1)[0][0] if months else ""

    highlights = dict(data.get("highlights") or {})
    milestones = dict(highlights.get("milestones") or {})
    if shows:
        if not milestones.get("openingShowId"):
            milestones["openingShowId"] = shows[0].get("id", "")
        if not milestones.get("closingShowId"):
            milestones["closingShowId"] = shows[-1].get("id", "")
        if not milestones.get("farthestShowId"):
            farthest = max(shows, key=lambda x: x.get("distanceFromHomeKm", 0))
            milestones["farthestShowId"] = farthest.get("id", "")
    highlights["milestones"] = milestones

    computed = {
        "totalShows": len(shows),
        "totalCities": len(cities),
        "totalVenues": len(venues),
        "totalCountries": len(countries),
        "totalDistanceKm": round(total_dist),
        "distanceMode": "from-home" if has_home else "sequential",
        "totalSpend": round(total_spend, 2),
        "years": years,
        "isMultiYear": is_multi,
        "yearSpanLabel": span_label,
        "spanDays": span_days,
        "busiestMonth": busiest_month,
    }

    return {
        "meta": meta,
        "shows": shows,
        "highlights": highlights,
        "computed": computed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build standalone Live Wrapped HTML from JSON + template.")
    parser.add_argument("--data", required=True, help="Path to input JSON data file.")
    parser.add_argument("--output", required=True, help="Path to output standalone HTML file.")
    parser.add_argument(
        "--template",
        default=str(Path(__file__).resolve().parent.parent / "templates" / "wrapped.template.html"),
        help="Path to wrapped.template.html.",
    )
    parser.add_argument(
        "--assets",
        default=str(Path(__file__).resolve().parent.parent / "assets"),
        help="Path to skill assets directory (earth-night.jpg + woff2 fonts).",
    )
    parser.add_argument("--max-dim", type=int, default=900, help="Max image dimension in px (default 900).")
    parser.add_argument("--quality", type=int, default=82, help="JPEG quality 1-100 (default 82).")
    args = parser.parse_args()

    data_path = Path(args.data).resolve()
    tpl_path = Path(args.template).resolve()
    assets_dir = Path(args.assets).resolve()
    out_path = Path(args.output).resolve()

    raw_data = json.loads(data_path.read_text(encoding="utf-8"))
    enriched = enrich_data(raw_data, base_dir=data_path.parent, max_dim=args.max_dim, quality=args.quality)

    tpl = tpl_path.read_text(encoding="utf-8")
    if DATA_PLACEHOLDER not in tpl:
        print(f"[error] Placeholder {DATA_PLACEHOLDER!r} not found in {tpl_path}", file=sys.stderr)
        return 1

    earth_uri = build_asset_uri(assets_dir, "earth-night.jpg", "image/jpeg")
    topo_uri = build_asset_uri(assets_dir, "earth-topology.jpg", "image/jpeg")
    fonts_css = build_fonts_css(assets_dir)

    out_html = tpl
    if EARTH_PLACEHOLDER in out_html:
        out_html = out_html.replace(EARTH_PLACEHOLDER, json.dumps(earth_uri), 1)
    if TOPO_PLACEHOLDER in out_html:
        out_html = out_html.replace(TOPO_PLACEHOLDER, json.dumps(topo_uri), 1)
    if FONTS_PLACEHOLDER in out_html:
        out_html = out_html.replace(FONTS_PLACEHOLDER, fonts_css, 1)

    payload = json.dumps(enriched, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out_html = out_html.replace(DATA_PLACEHOLDER, payload, 1)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_html, encoding="utf-8")

    size_kb = out_path.stat().st_size / 1024
    c = enriched["computed"]
    print(f"Built: {out_path}")
    print(
        f"Stats: {c['totalShows']} shows · {c['totalCities']} cities · "
        f"{c['totalVenues']} venues · {c['totalDistanceKm']} km · "
        f"{enriched['meta'].get('currency', '¥')}{c['totalSpend']} · span {c['yearSpanLabel']}"
    )
    print(f"Size:  {size_kb:.1f} KB ({size_kb/1024:.2f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
