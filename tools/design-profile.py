#!/usr/bin/env python3
"""Project design profile manager (.design/profile.json & .design/tokens.css).

Preserves approved visual direction, color tokens, typography, and animation
preferences across pages and sessions—and enforces strict overwrite protection
so an existing design system is NEVER replaced without explicit user approval.

Usage:
  python tools/design-profile.py show --path .
  python tools/design-profile.py init --path . --name "My App" --direction editorial --primary "#0F6B52"
  python tools/design-profile.py init --path . --name "My App" --direction minimal --approve-overwrite
  python tools/design-profile.py export-css --path . --stdout
"""

from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple


HEX_COLOR_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def _parse_hex(value: str) -> Optional[Tuple[int, int, int]]:
    m = HEX_COLOR_RE.match(value.strip())
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*(max(0, min(255, int(c))) for c in rgb))


def _channel_lum(c: int) -> float:
    s = c / 255.0
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def _rel_lum(rgb: Tuple[int, int, int]) -> float:
    return 0.2126 * _channel_lum(rgb[0]) + 0.7152 * _channel_lum(rgb[1]) + 0.0722 * _channel_lum(rgb[2])


def _contrast(c1: Tuple[int, int, int], c2: Tuple[int, int, int]) -> float:
    l1, l2 = _rel_lum(c1), _rel_lum(c2)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def _ensure_min_contrast(fg: Tuple[int, int, int], bg: Tuple[int, int, int], target: float) -> Tuple[int, int, int]:
    if _contrast(fg, bg) >= target:
        return fg
    h, l, s = colorsys.rgb_to_hls(fg[0] / 255.0, fg[1] / 255.0, fg[2] / 255.0)
    step_dir = -1 if _rel_lum(bg) > 0.45 else 1
    for i in range(1, 201):
        cand_l = l + step_dir * (i / 200.0)
        if not (0.0 <= cand_l <= 1.0):
            break
        r, g, b = colorsys.hls_to_rgb(h, cand_l, s)
        cand = (round(r * 255), round(g * 255), round(b * 255))
        if _contrast(cand, bg) >= target:
            return cand
    return (15, 23, 42) if _rel_lum(bg) > 0.45 else (248, 250, 252)


def _calibrate_tokens(tokens: Dict[str, str], primary: Optional[str], background: Optional[str], surface: Optional[str]) -> Dict[str, str]:
    out = dict(tokens)
    if background:
        bg_rgb = _parse_hex(background)
        if bg_rgb is None:
            raise ValueError(f"Invalid background HEX color: {background!r}")
        out["--color-background"] = _rgb_to_hex(bg_rgb)
        if _rel_lum(bg_rgb) < 0.25:
            out["--color-text-primary"] = "#ECF3F0"
            out["--color-text-secondary"] = "#A7B7B0"
            out["--color-border"] = "#25332E"
            out["--color-danger"] = "#F87171"
            if not surface:
                h, l, s = colorsys.rgb_to_hls(bg_rgb[0] / 255.0, bg_rgb[1] / 255.0, bg_rgb[2] / 255.0)
                r, g, b = colorsys.hls_to_rgb(h, min(0.22, l + 0.05), min(0.18, s))
                out["--color-surface"] = _rgb_to_hex((round(r * 255), round(g * 255), round(b * 255)))
    if surface:
        sf_rgb = _parse_hex(surface)
        if sf_rgb is None:
            raise ValueError(f"Invalid surface HEX color: {surface!r}")
        out["--color-surface"] = _rgb_to_hex(sf_rgb)

    bg_final = _parse_hex(out["--color-background"]) or (247, 245, 240)
    sf_final = _parse_hex(out["--color-surface"]) or (255, 255, 255)

    if primary:
        p_rgb = _parse_hex(primary)
        if p_rgb is None:
            raise ValueError(f"Invalid primary HEX color: {primary!r}")
        bg_is_dark = _rel_lum(bg_final) < 0.25
        # Step 1: Ensure primary passes >= 3.0:1 UI/link contrast against background
        p_rgb = _ensure_min_contrast(p_rgb, bg_final, 3.0)
        # Step 2: Pick optimal button text polarity; if needed, push lightness further in the same direction
        # so BOTH primary-on-bg >= 3.0 AND primary-fg-on-primary >= 4.5 hold simultaneously.
        fg_rgb = (5, 32, 24) if bg_is_dark else (255, 255, 255)
        alt_fg = (255, 255, 255) if bg_is_dark else (5, 32, 24)
        if _contrast(alt_fg, p_rgb) >= 4.5 and _contrast(alt_fg, p_rgb) > _contrast(fg_rgb, p_rgb):
            fg_rgb = alt_fg
        elif _contrast(fg_rgb, p_rgb) < 4.5:
            p_rgb = _ensure_min_contrast(p_rgb, fg_rgb, 4.5)
        p_hex = _rgb_to_hex(p_rgb)
        h, l, s = colorsys.rgb_to_hls(p_rgb[0] / 255.0, p_rgb[1] / 255.0, p_rgb[2] / 255.0)
        hover_l = min(0.88, l + 0.07) if bg_is_dark else max(0.10, l - 0.07)
        hr, hg, hb = colorsys.hls_to_rgb(h, hover_l, s)
        hover_hex = _rgb_to_hex((round(hr * 255), round(hg * 255), round(hb * 255)))
        focus_rgb = _ensure_min_contrast(p_rgb, bg_final, 3.0)
        out["--color-primary"] = p_hex
        out["--color-primary-hover"] = hover_hex
        out["--color-primary-foreground"] = _rgb_to_hex(fg_rgb)
        out["--color-focus"] = _rgb_to_hex(focus_rgb)

    # Guarantee text & danger readability on both background and surface
    tp = _parse_hex(out["--color-text-primary"]) or (20, 27, 24)
    ts = _parse_hex(out["--color-text-secondary"]) or (72, 84, 78)
    dg = _parse_hex(out["--color-danger"]) or (185, 28, 28)
    out["--color-text-primary"] = _rgb_to_hex(_ensure_min_contrast(_ensure_min_contrast(tp, bg_final, 4.5), sf_final, 4.5))
    out["--color-text-secondary"] = _rgb_to_hex(_ensure_min_contrast(_ensure_min_contrast(ts, bg_final, 4.5), sf_final, 4.5))
    out["--color-danger"] = _rgb_to_hex(_ensure_min_contrast(dg, sf_final, 4.5))
    return out


DEFAULT_TOKENS: Dict[str, str] = {
    "--color-primary": "#0F6B52",
    "--color-primary-hover": "#0C5642",
    "--color-primary-foreground": "#FFFFFF",
    "--color-secondary": "#2E3833",
    "--color-accent": "#B48A3E",
    "--color-background": "#F7F5F0",
    "--color-surface": "#FFFFFF",
    "--color-surface-elevated": "#FFFDF9",
    "--color-muted": "#ECE8DF",
    "--color-text-primary": "#141B18",
    "--color-text-secondary": "#48544E",
    "--color-border": "#DDD7CB",
    "--color-focus": "#0F6B52",
    "--color-danger": "#B91C1C",
}

TYPOGRAPHY_PRESETS: Dict[str, Dict[str, str]] = {
    "minimal": {"display": "IBM Plex Sans", "body": "IBM Plex Sans", "mono": "IBM Plex Mono"},
    "editorial": {"display": "Instrument Serif", "body": "Plus Jakarta Sans", "mono": "IBM Plex Mono"},
    "apple-inspired": {"display": "Plus Jakarta Sans", "body": "Plus Jakarta Sans", "mono": "JetBrains Mono"},
    "cinematic": {"display": "Space Grotesk", "body": "DM Sans", "mono": "JetBrains Mono"},
    "playful": {"display": "Bricolage Grotesque", "body": "DM Sans", "mono": "Fira Code"},
    "brutalist": {"display": "Syne", "body": "Space Grotesk", "mono": "IBM Plex Mono"},
    "luxury": {"display": "Cormorant Garamond", "body": "Plus Jakarta Sans", "mono": "IBM Plex Mono"},
    "futuristic": {"display": "Space Grotesk", "body": "Geist", "mono": "JetBrains Mono"},
    "hand-drawn": {"display": "Plus Jakarta Sans", "body": "DM Sans", "mono": "IBM Plex Mono"},
    "immersive": {"display": "Space Grotesk", "body": "Plus Jakarta Sans", "mono": "JetBrains Mono"},
}


def profile_paths(project_root: Path) -> tuple[Path, Path, Path]:
    design_dir = project_root.resolve() / ".design"
    return design_dir, design_dir / "profile.json", design_dir / "tokens.css"


def render_tokens_css(profile: Dict[str, object]) -> str:
    palette = profile.get("palette", {})
    tokens = palette.get("tokens", {}) if isinstance(palette, dict) else {}
    project_name = profile.get("projectName", "Project")
    palette_name = palette.get("name", "Custom Palette") if isinstance(palette, dict) else "Custom Palette"

    lines = [
        f"/* Generated by tools/design-profile.py for {project_name} ({palette_name}) */",
        ":root {",
    ]
    for key, val in tokens.items():
        lines.append(f"  {key}: {val};")
    lines.append("}")
    lines.append("")
    return "\n".join(lines)


def cmd_show(args: argparse.Namespace) -> int:
    _, profile_file, _ = profile_paths(args.path)
    if not profile_file.is_file():
        msg = f"No .design/profile.json found in {args.path.resolve()}"
        if args.json:
            print(json.dumps({"exists": False, "message": msg}, indent=2))
        else:
            print(msg, file=sys.stderr)
        return 1

    data = json.loads(profile_file.read_text(encoding="utf-8"))
    if args.json:
        print(json.dumps({"exists": True, "profile": data}, indent=2))
    else:
        palette = data.get("palette", {})
        anim = data.get("animation", {})
        typo = data.get("typography", {})
        print(f"Design Profile: {data.get('projectName', 'Unnamed Project')}")
        print(f"  Path:        {profile_file}")
        print(f"  Direction:   {data.get('visualDirection', 'unspecified')}")
        print(f"  Palette:     {palette.get('name', 'custom')} (primary: {palette.get('tokens', {}).get('--color-primary', 'n/a')})")
        print(f"  Typography:  {typo.get('display', 'n/a')} / {typo.get('body', 'n/a')}")
        print(f"  Animation:   {anim.get('primaryStyle', 'n/a')} ({anim.get('intensity', 'balanced')})")
        print(f"  Preservation:{' ON' if data.get('frontendPreservation', {}).get('enabled', True) else ' OFF'}")
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    design_dir, profile_file, tokens_file = profile_paths(args.path)

    if profile_file.is_file() and not args.approve_overwrite:
        err = (
            f"Refusing to overwrite existing design profile at {profile_file}. "
            "Ask the user for explicit approval first, then pass --approve-overwrite."
        )
        if args.json:
            print(json.dumps({"saved": False, "error": err, "requires_approval": True}, indent=2))
        else:
            print(f"ERROR: {err}", file=sys.stderr)
        return 2

    try:
        tokens = _calibrate_tokens(DEFAULT_TOKENS, args.primary, args.background, args.surface)
    except ValueError as exc:
        if args.json:
            print(json.dumps({"saved": False, "error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    direction = args.direction.lower()
    typo = TYPOGRAPHY_PRESETS.get(direction, TYPOGRAPHY_PRESETS["minimal"])

    profile: Dict[str, object] = {
        "schemaVersion": "1.0",
        "projectName": args.name,
        "projectType": args.project_type,
        "audience": args.audience,
        "visualDirection": direction,
        "palette": {
            "name": args.palette_name,
            "mode": args.mode,
            "tokens": tokens,
        },
        "typography": dict(typo),
        "animation": {
            "primaryStyle": args.animation,
            "secondaryStyle": args.secondary_animation,
            "intensity": args.intensity,
            "respectReducedMotion": True,
        },
        "responsive": {
            "priority": args.responsive,
            "viewports": [360, 390, 768, 1024, 1440],
        },
        "frontendPreservation": {
            "enabled": True,
            "protectedPaths": ["api", "server", "backend", "prisma", "migrations", ".env"],
        },
        "approvedByUser": True,
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }

    design_dir.mkdir(parents=True, exist_ok=True)
    profile_file.write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")
    tokens_file.write_text(render_tokens_css(profile), encoding="utf-8")

    if args.json:
        print(
            json.dumps(
                {
                    "saved": True,
                    "profile_path": str(profile_file),
                    "tokens_path": str(tokens_file),
                    "profile": profile,
                },
                indent=2,
            )
        )
    else:
        print(f"Saved design profile to {profile_file}")
        print(f"Synced CSS tokens to {tokens_file}")
    return 0


def cmd_export_css(args: argparse.Namespace) -> int:
    _, profile_file, tokens_file = profile_paths(args.path)
    if not profile_file.is_file():
        print(f"No .design/profile.json found in {args.path.resolve()}", file=sys.stderr)
        return 1

    profile = json.loads(profile_file.read_text(encoding="utf-8"))
    css_text = render_tokens_css(profile)

    if args.stdout:
        print(css_text, end="")
        return 0

    if tokens_file.is_file() and not args.approve_overwrite:
        print(
            f"ERROR: {tokens_file} already exists. Pass --approve-overwrite or --stdout.",
            file=sys.stderr,
        )
        return 2

    tokens_file.write_text(css_text, encoding="utf-8")
    print(f"Exported CSS tokens to {tokens_file}")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Manage project-level .design/ design profiles with overwrite safety."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_show = sub.add_parser("show", help="Display existing .design/profile.json")
    p_show.add_argument("--path", type=Path, default=Path("."), help="Target project directory")
    p_show.add_argument("--json", action="store_true", help="Emit JSON output")
    p_show.set_defaults(func=cmd_show)

    p_init = sub.add_parser("init", help="Create (or explicitly update) .design/profile.json")
    p_init.add_argument("--path", type=Path, default=Path("."), help="Target project directory")
    p_init.add_argument("--name", default="My Project", help="Project display name")
    p_init.add_argument("--project-type", default="Marketing website", help="Website or application type")
    p_init.add_argument("--audience", default="General web visitors", help="Intended user audience")
    p_init.add_argument("--direction", default="minimal", help="Visual style preset name")
    p_init.add_argument("--palette-name", default="Emerald + Warm Ivory", help="Selected palette name")
    p_init.add_argument("--mode", default="light-with-dark-option", help="Theme mode preference")
    p_init.add_argument("--primary", help="Primary brand HEX color")
    p_init.add_argument("--background", help="Canvas background HEX color")
    p_init.add_argument("--surface", help="Card surface HEX color")
    p_init.add_argument("--animation", default="Apple-inspired Fluid Motion", help="Primary animation style")
    p_init.add_argument("--secondary-animation", default="Functional Micro-interactions", help="Secondary animation style")
    p_init.add_argument("--intensity", choices=["subtle", "balanced", "expressive"], default="balanced")
    p_init.add_argument("--responsive", choices=["mobile-first", "balanced", "desktop-first"], default="balanced")
    p_init.add_argument(
        "--approve-overwrite",
        action="store_true",
        help="Explicitly confirm overwriting an existing .design/profile.json",
    )
    p_init.add_argument("--json", action="store_true", help="Emit JSON output")
    p_init.set_defaults(func=cmd_init)

    p_css = sub.add_parser("export-css", help="Export .design/tokens.css from profile.json")
    p_css.add_argument("--path", type=Path, default=Path("."), help="Target project directory")
    p_css.add_argument("--stdout", action="store_true", help="Print CSS to stdout instead of writing file")
    p_css.add_argument("--approve-overwrite", action="store_true", help="Confirm overwriting existing tokens.css")
    p_css.set_defaults(func=cmd_export_css)

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
