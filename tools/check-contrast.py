#!/usr/bin/env python3
"""WCAG 2.2 contrast ratio checker and hue-preserving color adjuster.

Supports:
  - Single pair check:   python tools/check-contrast.py --fg "#0F172A" --bg "#F8FAFC"
  - CSS token audit:     python tools/check-contrast.py --css path/to/tokens.css
  - JSON palette audit:  python tools/check-contrast.py --palette path/to/palette.json
"""

from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
RGB_RE = re.compile(
    r"^rgba?\(\s*(\d{1,3})\s*[,\s]\s*(\d{1,3})\s*[,\s]\s*(\d{1,3})(?:\s*[,/]\s*[\d.%]+)?\s*\)$",
    re.IGNORECASE,
)


def parse_color(value: str) -> Tuple[int, int, int]:
    """Parse #RGB, #RRGGBB, or rgb(r, g, b) into an (r, g, b) 0-255 tuple."""
    raw = value.strip()
    m_hex = HEX_RE.match(raw)
    if m_hex:
        h = m_hex.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

    m_rgb = RGB_RE.match(raw)
    if m_rgb:
        r, g, b = (int(m_rgb.group(i)) for i in (1, 2, 3))
        if all(0 <= c <= 255 for c in (r, g, b)):
            return r, g, b

    raise ValueError(f"Unsupported color format: {value!r}")


def rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def _channel_luminance(c: int) -> float:
    s = c / 255.0
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: Tuple[int, int, int]) -> float:
    r, g, b = rgb
    return (
        0.2126 * _channel_luminance(r)
        + 0.7152 * _channel_luminance(g)
        + 0.0722 * _channel_luminance(b)
    )


def contrast_ratio(fg: Tuple[int, int, int], bg: Tuple[int, int, int]) -> float:
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    return (lighter + 0.05) / (darker + 0.05)


def suggest_passing_fg(
    fg: Tuple[int, int, int], bg: Tuple[int, int, int], target: float = 4.5
) -> Optional[str]:
    """Find the nearest hue-preserving lightness adjustment of `fg` passing `target`."""
    if contrast_ratio(fg, bg) >= target:
        return rgb_to_hex(fg)

    h, l, s = colorsys.rgb_to_hls(fg[0] / 255.0, fg[1] / 255.0, fg[2] / 255.0)
    bg_lum = relative_luminance(bg)

    best_rgb: Optional[Tuple[int, int, int]] = None
    best_dist = 999.0

    # Search both darker and lighter directions in fine 0.005 increments
    directions = (-1, 1) if bg_lum > 0.5 else (1, -1)
    for step_dir in directions:
        for i in range(1, 201):
            cand_l = l + step_dir * (i / 200.0)
            if not (0.0 <= cand_l <= 1.0):
                break
            r, g, b = colorsys.hls_to_rgb(h, cand_l, s)
            cand_rgb = (round(r * 255), round(g * 255), round(b * 255))
            if contrast_ratio(cand_rgb, bg) >= target:
                dist = abs(cand_l - l)
                if dist < best_dist:
                    best_dist = dist
                    best_rgb = cand_rgb
                break

    if best_rgb is not None:
        return rgb_to_hex(best_rgb)

    # Fallback to pure black or white if hue cannot reach target
    black_ratio = contrast_ratio((0, 0, 0), bg)
    white_ratio = contrast_ratio((255, 255, 255), bg)
    return "#000000" if black_ratio >= white_ratio else "#FFFFFF"


def evaluate_pair(
    label: str, fg_str: str, bg_str: str, target: float = 4.5
) -> Dict[str, object]:
    fg_rgb = parse_color(fg_str)
    bg_rgb = parse_color(bg_str)
    ratio = contrast_ratio(fg_rgb, bg_rgb)
    passed = ratio >= target
    suggestion = None if passed else suggest_passing_fg(fg_rgb, bg_rgb, target)
    return {
        "label": label,
        "fg": rgb_to_hex(fg_rgb),
        "bg": rgb_to_hex(bg_rgb),
        "ratio": round(ratio, 2),
        "aa_large_ui": ratio >= 3.0,
        "aa_normal": ratio >= 4.5,
        "aaa_normal": ratio >= 7.0,
        "target": target,
        "passed": passed,
        "suggested_fg": suggestion,
    }


def extract_css_blocks(css_text: str) -> List[Tuple[str, Dict[str, str]]]:
    """Extract custom-property scopes (e.g. :root, [data-theme='dark']) from CSS."""
    cleaned = re.sub(r"/\*.*?\*/", "", css_text, flags=re.DOTALL)
    blocks: List[Tuple[str, Dict[str, str]]] = []
    block_re = re.compile(r"([^{}@]+)\{([^{}]+)\}")
    var_re = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);")

    for match in block_re.finditer(cleaned):
        selector = " ".join(match.group(1).split())
        body = match.group(2)
        tokens: Dict[str, str] = {}
        for var_match in var_re.finditer(body):
            name = var_match.group(1).strip()
            val = var_match.group(2).strip()
            if HEX_RE.match(val) or RGB_RE.match(val):
                tokens[name] = val
        if tokens:
            blocks.append((selector, tokens))
    return blocks


SEMANTIC_PAIRS = [
    ("text-primary on background", "--color-text-primary", "--color-background", 4.5),
    ("text-secondary on background", "--color-text-secondary", "--color-background", 4.5),
    ("text-muted on background", "--color-text-muted", "--color-background", 4.5),
    ("text-primary on surface", "--color-text-primary", "--color-surface", 4.5),
    ("text-secondary on surface", "--color-text-secondary", "--color-surface", 4.5),
    ("primary-foreground on primary", "--color-primary-foreground", "--color-primary", 4.5),
    ("primary on background (UI/link)", "--color-primary", "--color-background", 3.0),
    ("focus on background", "--color-focus", "--color-background", 3.0),
    ("danger on surface", "--color-danger", "--color-surface", 4.5),
]


def evaluate_token_map(
    scope: str, tokens: Dict[str, str], default_target: float
) -> List[Dict[str, object]]:
    # Normalize keys so both "--color-primary" and "primary" work seamlessly
    norm: Dict[str, str] = {}
    for k, v in tokens.items():
        norm[k] = v
        if not k.startswith("--color-"):
            norm[f"--color-{k.replace('_', '-')}"] = v

    results: List[Dict[str, object]] = []
    for label, fg_key, bg_key, pair_target in SEMANTIC_PAIRS:
        if fg_key in norm and bg_key in norm:
            target = max(pair_target, default_target) if pair_target >= 4.5 else pair_target
            results.append(
                evaluate_pair(f"[{scope}] {label}", norm[fg_key], norm[bg_key], target)
            )
    return results


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute WCAG 2.2 contrast ratios and suggest hue-preserving fixes."
    )
    parser.add_argument("--fg", help="Foreground color (#HEX or rgb(r,g,b))")
    parser.add_argument("--bg", help="Background color (#HEX or rgb(r,g,b))")
    parser.add_argument("--css", type=Path, help="CSS file containing :root color tokens")
    parser.add_argument("--palette", type=Path, help="JSON file with token maps or pairs")
    parser.add_argument(
        "--target",
        type=float,
        default=4.5,
        help="Target contrast ratio for normal text (default: 4.5)",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--no-fail",
        action="store_true",
        help="Always exit 0 even when pairs fail target contrast",
    )
    args = parser.parse_args(argv)

    results: List[Dict[str, object]] = []

    if args.fg and args.bg:
        results.append(evaluate_pair("fg on bg", args.fg, args.bg, args.target))
    elif args.css:
        css_text = args.css.read_text(encoding="utf-8")
        for selector, tokens in extract_css_blocks(css_text):
            results.extend(evaluate_token_map(selector, tokens, args.target))
    elif args.palette:
        data = json.loads(args.palette.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "pairs" in data:
            for item in data["pairs"]:
                results.append(
                    evaluate_pair(
                        item.get("label", "pair"),
                        item["fg"],
                        item["bg"],
                        float(item.get("target", args.target)),
                    )
                )
        elif isinstance(data, dict):
            # Could be single token map or named palettes
            if any(isinstance(v, dict) for v in data.values()):
                for name, sub in data.items():
                    if isinstance(sub, dict):
                        flat = {k: v for k, v in sub.items() if isinstance(v, str)}
                        results.extend(evaluate_token_map(name, flat, args.target))
            else:
                flat = {k: v for k, v in data.items() if isinstance(v, str)}
                results.extend(evaluate_token_map("palette", flat, args.target))
    else:
        parser.error("Provide --fg and --bg, or --css <file>, or --palette <json>.")

    if not results:
        print("No valid foreground/background color pairs found.", file=sys.stderr)
        return 1

    all_passed = all(bool(r["passed"]) for r in results)

    if args.json:
        print(json.dumps({"passed": all_passed, "results": results}, indent=2))
    else:
        print(f"{'Pair':<44} {'FG':<9} {'BG':<9} {'Ratio':>7}  {'AA':<4} {'AAA':<4} {'Status'}")
        print("-" * 94)
        for r in results:
            aa = "PASS" if r["aa_normal"] else ("LRG" if r["aa_large_ui"] else "FAIL")
            aaa = "PASS" if r["aaa_normal"] else "----"
            status = "PASS" if r["passed"] else f"FAIL -> try {r['suggested_fg']}"
            print(
                f"{str(r['label']):<44} {r['fg']:<9} {r['bg']:<9} "
                f"{r['ratio']:>6.2f}:1 {aa:<4} {aaa:<4} {status}"
            )

    return 0 if (all_passed or args.no_fail) else 1


if __name__ == "__main__":
    raise SystemExit(main())
