#!/usr/bin/env python3
"""Local offline screenshot/image-to-palette extractor.

Uses Pillow + numpy deterministic k-means clustering strictly locally (never
uploads private images). Separates dominant background/surface neutrals from
saturated UI accents, verifies WCAG contrast, and proposes 3 coordinated
palette variations.

Usage:
  python tools/extract-palette.py screenshot.png
  python tools/extract-palette.py screenshot.png --format css
  python tools/extract-palette.py screenshot.png --clusters 8 --json
"""

from __future__ import annotations

import argparse
import colorsys
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import numpy as np
    from PIL import Image
except ImportError as exc:  # pragma: no cover
    print(
        f"Missing required dependency ({exc}). Install with: pip install pillow numpy",
        file=sys.stderr,
    )
    raise SystemExit(2)


def rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(
        max(0, min(255, int(rgb[0]))),
        max(0, min(255, int(rgb[1]))),
        max(0, min(255, int(rgb[2]))),
    )


def _channel_lum(c: int) -> float:
    s = c / 255.0
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def rel_luminance(rgb: Tuple[int, int, int]) -> float:
    return 0.2126 * _channel_lum(rgb[0]) + 0.7152 * _channel_lum(rgb[1]) + 0.0722 * _channel_lum(rgb[2])


def contrast(c1: Tuple[int, int, int], c2: Tuple[int, int, int]) -> float:
    l1, l2 = rel_luminance(c1), rel_luminance(c2)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def hls_to_rgb255(h: float, l: float, s: float) -> Tuple[int, int, int]:
    r, g, b = colorsys.hls_to_rgb(h % 1.0, max(0.0, min(1.0, l)), max(0.0, min(1.0, s)))
    return (round(r * 255), round(g * 255), round(b * 255))


def ensure_contrast(fg: Tuple[int, int, int], bg: Tuple[int, int, int], target: float = 4.5) -> Tuple[int, int, int]:
    if contrast(fg, bg) >= target:
        return fg
    h, l, s = colorsys.rgb_to_hls(fg[0] / 255.0, fg[1] / 255.0, fg[2] / 255.0)
    bg_is_light = rel_luminance(bg) > 0.45
    step_dir = -1 if bg_is_light else 1
    for i in range(1, 201):
        cand_l = l + step_dir * (i / 200.0)
        if not (0.0 <= cand_l <= 1.0):
            break
        cand = hls_to_rgb255(h, cand_l, s)
        if contrast(cand, bg) >= target:
            return cand
    return (15, 23, 42) if bg_is_light else (248, 250, 252)


def kmeans_palette(pixels: np.ndarray, k: int = 8, seed: int = 42, iters: int = 20) -> List[Dict[str, object]]:
    """Deterministic k-means clustering over Nx3 float32 pixel array."""
    n = pixels.shape[0]
    k = max(2, min(k, n))
    rng = np.random.default_rng(seed)

    # K-means++ deterministic seeding
    centroids = np.empty((k, 3), dtype=np.float32)
    first_idx = int(rng.integers(0, n))
    centroids[0] = pixels[first_idx]
    dist_sq = np.full(n, np.inf, dtype=np.float32)
    for c_idx in range(1, k):
        d = np.sum((pixels - centroids[c_idx - 1]) ** 2, axis=1)
        dist_sq = np.minimum(dist_sq, d)
        total = float(np.sum(dist_sq))
        if total <= 1e-6:
            centroids[c_idx] = pixels[int(rng.integers(0, n))]
        else:
            probs = dist_sq / total
            chosen = int(rng.choice(n, p=probs))
            centroids[c_idx] = pixels[chosen]

    labels = np.zeros(n, dtype=np.int32)
    for _ in range(iters):
        # Compute squared Euclidean distance to each centroid
        dists = np.sum((pixels[:, None, :] - centroids[None, :, :]) ** 2, axis=2)
        new_labels = np.argmin(dists, axis=1)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
        for c_idx in range(k):
            mask = labels == c_idx
            if np.any(mask):
                centroids[c_idx] = pixels[mask].mean(axis=0)

    clusters: List[Dict[str, object]] = []
    for c_idx in range(k):
        count = int(np.sum(labels == c_idx))
        if count == 0:
            continue
        share = count / n
        rgb = tuple(int(round(v)) for v in centroids[c_idx])
        h, l, s = colorsys.rgb_to_hls(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0)
        clusters.append(
            {
                "rgb": rgb,
                "hex": rgb_to_hex(rgb),
                "share": round(share, 4),
                "hue": round(h * 360.0, 1),
                "lightness": round(l, 3),
                "saturation": round(s, 3),
            }
        )
    clusters.sort(key=lambda item: item["share"], reverse=True)
    return clusters


def build_palette_option(
    name: str,
    rationale: str,
    bg: Tuple[int, int, int],
    surface: Tuple[int, int, int],
    primary: Tuple[int, int, int],
    secondary: Tuple[int, int, int],
    accent: Tuple[int, int, int],
) -> Dict[str, object]:
    is_dark = rel_luminance(bg) < 0.25
    bh, bl, bs = colorsys.rgb_to_hls(bg[0] / 255.0, bg[1] / 255.0, bg[2] / 255.0)
    ph, pl, ps = colorsys.rgb_to_hls(primary[0] / 255.0, primary[1] / 255.0, primary[2] / 255.0)

    surface_elevated = hls_to_rgb255(bh, min(1.0, bl + 0.08) if is_dark else min(1.0, bl + 0.03), min(bs, 0.14))
    muted = hls_to_rgb255(bh, min(0.95, bl + 0.09) if is_dark else max(0.05, bl - 0.06), min(bs, 0.14))
    border = hls_to_rgb255(bh, min(0.9, bl + 0.16) if is_dark else max(0.1, bl - 0.14), min(bs, 0.14))

    text_primary_raw = (240, 244, 248) if is_dark else (17, 24, 39)
    text_secondary_raw = (176, 188, 198) if is_dark else (75, 85, 99)

    text_primary = ensure_contrast(text_primary_raw, bg, 7.0)
    text_primary = ensure_contrast(text_primary, surface, 4.5)
    text_secondary = ensure_contrast(text_secondary_raw, bg, 4.5)
    text_secondary = ensure_contrast(text_secondary, surface, 4.5)

    primary_hover = hls_to_rgb255(ph, min(0.85, pl + 0.07) if is_dark else max(0.12, pl - 0.07), ps)
    on_white = contrast((255, 255, 255), primary)
    on_dark = contrast((11, 18, 21), primary)
    primary_fg = (255, 255, 255) if on_white >= on_dark else (11, 18, 21)
    if contrast(primary_fg, primary) < 4.5:
        primary = ensure_contrast(primary, primary_fg, 4.5)
        primary_hover = hls_to_rgb255(ph, min(0.85, pl + 0.07) if is_dark else max(0.12, pl - 0.07), ps)

    focus = ensure_contrast(primary, bg, 3.0)

    tokens = {
        "--color-primary": rgb_to_hex(primary),
        "--color-primary-hover": rgb_to_hex(primary_hover),
        "--color-primary-foreground": rgb_to_hex(primary_fg),
        "--color-secondary": rgb_to_hex(secondary),
        "--color-accent": rgb_to_hex(accent),
        "--color-background": rgb_to_hex(bg),
        "--color-surface": rgb_to_hex(surface),
        "--color-surface-elevated": rgb_to_hex(surface_elevated),
        "--color-muted": rgb_to_hex(muted),
        "--color-text-primary": rgb_to_hex(text_primary),
        "--color-text-secondary": rgb_to_hex(text_secondary),
        "--color-border": rgb_to_hex(border),
        "--color-focus": rgb_to_hex(focus),
        "--color-danger": "#F87171" if is_dark else "#B91C1C",
    }
    checks = {
        "text_on_bg": round(contrast(text_primary, bg), 2),
        "secondary_text_on_bg": round(contrast(text_secondary, bg), 2),
        "button_fg_on_primary": round(contrast(primary_fg, primary), 2),
        "focus_on_bg": round(contrast(focus, bg), 2),
    }
    return {"name": name, "mode": "dark" if is_dark else "light", "rationale": rationale, "tokens": tokens, "contrast": checks}


def extract_from_image(image_path: Path, k: int = 8) -> Dict[str, object]:
    with Image.open(image_path) as img:
        rgba_img = img.convert("RGBA")
        rgba_img.thumbnail((160, 160))
        arr = np.asarray(rgba_img, dtype=np.float32).reshape(-1, 4)
        opaque = arr[arr[:, 3] >= 128.0][:, :3]
        pixels = opaque if opaque.shape[0] > 0 else arr[:, :3]

    # Deduplicate check so single-color images never fail k-means seeding
    unique_count = int(np.unique(pixels.astype(np.uint8), axis=0).shape[0])
    effective_k = max(1, min(k, unique_count))
    if effective_k == 1:
        rgb = tuple(int(round(v)) for v in pixels[0])
        h, l, s = colorsys.rgb_to_hls(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0)
        clusters = [
            {
                "rgb": rgb,
                "hex": rgb_to_hex(rgb),
                "share": 1.0,
                "hue": round(h * 360.0, 1),
                "lightness": round(l, 3),
                "saturation": round(s, 3),
            }
        ]
    else:
        clusters = kmeans_palette(pixels, k=effective_k, seed=42)
    # Filter insignificant noise clusters (< 1.5% coverage) when enough clusters exist
    meaningful = [c for c in clusters if c["share"] >= 0.015] or clusters[:3]

    # Dominant neutral/large area -> likely canvas background
    bg_cluster = meaningful[0]
    bg_rgb: Tuple[int, int, int] = bg_cluster["rgb"]  # type: ignore[assignment]

    # Pick highest-chroma cluster distinct from background as primary candidate
    accent_candidates = sorted(
        meaningful,
        key=lambda c: (float(c["saturation"]) * (1.0 - abs(float(c["lightness"]) - 0.45)), float(c["share"])),
        reverse=True,
    )
    primary_rgb: Tuple[int, int, int] = accent_candidates[0]["rgb"]  # type: ignore[assignment]
    if contrast(primary_rgb, bg_rgb) < 1.3 and len(accent_candidates) > 1:
        primary_rgb = accent_candidates[1]["rgb"]  # type: ignore[assignment]

    ph, pl, ps = colorsys.rgb_to_hls(primary_rgb[0] / 255.0, primary_rgb[1] / 255.0, primary_rgb[2] / 255.0)
    bh, bl, bs = colorsys.rgb_to_hls(bg_rgb[0] / 255.0, bg_rgb[1] / 255.0, bg_rgb[2] / 255.0)

    # Secondary & complementary accent derivations
    secondary_rgb = (
        accent_candidates[1]["rgb"]
        if len(accent_candidates) > 1 and accent_candidates[1]["rgb"] != bg_rgb
        else hls_to_rgb255((ph + 0.08) % 1.0, 0.35, max(0.25, ps * 0.65))
    )
    accent_comp = hls_to_rgb255((ph + 0.42) % 1.0, 0.48, max(0.35, min(0.75, ps)))

    # Surface adjacent to extracted bg
    surface_grounded = (
        hls_to_rgb255(bh, min(0.99, bl + 0.04), min(bs, 0.08))
        if rel_luminance(bg_rgb) >= 0.25
        else hls_to_rgb255(bh, min(0.22, bl + 0.05), min(bs, 0.14))
    )

    # Generate 3 distinct coordinated options
    option_1 = build_palette_option(
        "Option 1: Grounded Reference Extraction",
        "Preserves the dominant backdrop and primary accent sampled from your image with WCAG-verified text and focus tokens.",
        bg=bg_rgb,
        surface=surface_grounded,
        primary=primary_rgb,
        secondary=secondary_rgb,  # type: ignore[arg-type]
        accent=accent_comp,
    )

    option_2 = build_palette_option(
        "Option 2: Warm Neutral Editorial",
        "Anchors your extracted primary hue on clean warm-ivory paper surfaces for crisp readability and calm brand focus.",
        bg=(247, 245, 240),
        surface=(255, 255, 255),
        primary=hls_to_rgb255(ph, min(0.42, max(0.26, pl)), max(0.35, ps)),
        secondary=hls_to_rgb255(ph, 0.22, min(0.25, ps * 0.5)),
        accent=hls_to_rgb255((ph + 0.12) % 1.0, 0.46, max(0.35, min(0.68, ps))),
    )

    option_3 = build_palette_option(
        "Option 3: Deep Tinted Dark Surface",
        "Adapts your extracted hue to stepped charcoal-tinted dark surfaces with lifted primary luminosity for low-glare dark UIs.",
        bg=hls_to_rgb255(ph, 0.06, 0.16),
        surface=hls_to_rgb255(ph, 0.10, 0.16),
        primary=hls_to_rgb255(ph, 0.62, max(0.45, min(0.78, ps))),
        secondary=hls_to_rgb255((ph + 0.08) % 1.0, 0.72, 0.22),
        accent=hls_to_rgb255((ph + 0.48) % 1.0, 0.64, 0.55),
    )

    return {
        "source_image": str(image_path),
        "extracted_clusters": [
            {"hex": c["hex"], "share": c["share"], "hue": c["hue"], "saturation": c["saturation"]}
            for c in meaningful
        ],
        "palettes": [option_1, option_2, option_3],
    }


def format_css(palette: Dict[str, object]) -> str:
    lines = [f"/* {palette['name']} ({palette['mode']}) */", ":root {"]
    tokens: Dict[str, str] = palette["tokens"]  # type: ignore[assignment]
    for k, v in tokens.items():
        lines.append(f"  {k}: {v};")
    lines.append("}")
    return "\n".join(lines)


def format_markdown(report: Dict[str, object]) -> str:
    lines = [
        f"# Local Palette Extraction: `{Path(str(report['source_image'])).name}`",
        "",
        "## Dominant Extracted Clusters",
        "| Hex | Coverage | Hue | Saturation |",
        "| --- | ---: | ---: | ---: |",
    ]
    for c in report["extracted_clusters"]:  # type: ignore[index]
        lines.append(
            f"| `{c['hex']}` | {c['share'] * 100:.1f}% | {c['hue']}° | {c['saturation']:.2f} |"
        )
    lines.append("")
    for pal in report["palettes"]:  # type: ignore[index]
        lines.append(f"## {pal['name']} (`{pal['mode']}`)")
        lines.append(str(pal["rationale"]))
        lines.append("")
        lines.append("```css")
        lines.append(format_css(pal))
        lines.append("```")
        c_info = pal["contrast"]
        lines.append(
            f"Contrast: text/bg `{c_info['text_on_bg']}:1`, "
            f"secondary/bg `{c_info['secondary_text_on_bg']}:1`, "
            f"button `{c_info['button_fg_on_primary']}:1`, "
            f"focus `{c_info['focus_on_bg']}:1`."
        )
        lines.append("")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Locally extract dominant colors from an image and generate 3 WCAG-checked palettes."
    )
    parser.add_argument("image", type=Path, help="Path to local PNG/JPEG/WEBP screenshot or image")
    parser.add_argument("--clusters", type=int, default=8, help="Number of k-means color clusters (default: 8)")
    parser.add_argument("--format", choices=["markdown", "css", "json"], default="markdown")
    parser.add_argument("--json", action="store_true", help="Shorthand for --format json")
    args = parser.parse_args(argv)

    if not args.image.is_file():
        print(f"Image file not found: {args.image}", file=sys.stderr)
        return 1

    report = extract_from_image(args.image, k=args.clusters)
    out_fmt = "json" if args.json else args.format

    if out_fmt == "json":
        print(json.dumps(report, indent=2))
    elif out_fmt == "css":
        palettes = report["palettes"]
        print("\n\n".join(format_css(p) for p in palettes))  # type: ignore[arg-type]
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
