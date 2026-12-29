#!/usr/bin/env python3
"""Read-only repository inspector for Frontend Preservation & Dependency Detection.

Inspects a target workspace to identify:
  - Frontend framework(s)
  - Styling system(s)
  - Installed animation libraries (to prevent overlapping installs)
  - Safe frontend paths vs strictly prohibited backend paths
  - Current git status snapshot (when inside a git repository)

Usage:
  python tools/inspect-frontend.py --path .
  python tools/inspect-frontend.py --path /path/to/app --json
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set


IGNORE_DIRS: Set[str] = {
    ".git",
    "node_modules",
    ".next",
    ".nuxt",
    ".svelte-kit",
    ".astro",
    "dist",
    "build",
    "out",
    "__pycache__",
    ".pytest_cache",
    ".venv",
    "venv",
    "coverage",
}

PROHIBITED_DIR_NAMES: Set[str] = {
    "api",
    "server",
    "backend",
    "prisma",
    "drizzle",
    "migrations",
    "controllers",
    "services",
    "models",
    "entities",
    "repositories",
    "db",
    "database",
    "terraform",
    "k8s",
    "helm",
    "infra",
}

PROHIBITED_FILE_PREFIXES = (
    ".env",
    "dockerfile",
    "docker-compose",
)

PROHIBITED_EXACT_FILES: Set[str] = {
    "schema.prisma",
    "manage.py",
    "wsgi.py",
    "asgi.py",
    "settings.py",
    "alembic.ini",
}

FRONTEND_EXTENSIONS: Set[str] = {
    ".html",
    ".htm",
    ".css",
    ".scss",
    ".sass",
    ".less",
    ".jsx",
    ".tsx",
    ".vue",
    ".svelte",
    ".astro",
    ".svg",
}

BACKEND_EXTENSIONS: Set[str] = {
    ".sql",
    ".prisma",
    ".go",
    ".rs",
    ".java",
    ".kt",
    ".rb",
    ".php",
    ".cs",
}

FRAMEWORK_DEPS = {
    "next": "Next.js",
    "react": "React",
    "vue": "Vue",
    "nuxt": "Nuxt",
    "svelte": "Svelte",
    "@sveltejs/kit": "SvelteKit",
    "astro": "Astro",
    "@angular/core": "Angular",
    "@remix-run/react": "Remix",
    "solid-js": "SolidJS",
}

STYLING_DEPS = {
    "tailwindcss": "Tailwind CSS",
    "sass": "Sass/SCSS",
    "styled-components": "styled-components",
    "@emotion/react": "Emotion",
    "@vanilla-extract/css": "Vanilla Extract",
    "bootstrap": "Bootstrap",
    "@mui/material": "Material UI",
    "@chakra-ui/react": "Chakra UI",
}

ANIMATION_DEPS = {
    "motion": "Motion.dev (motion)",
    "framer-motion": "Framer Motion",
    "gsap": "GSAP",
    "three": "Three.js",
    "@react-three/fiber": "React Three Fiber",
    "lottie-web": "Lottie Web",
    "@lottiefiles/dotlottie-web": "dotLottie",
    "@lottiefiles/dotlottie-react": "dotLottie React",
    "lenis": "Lenis Smooth Scroll",
    "animejs": "Anime.js",
    "@formkit/auto-animate": "AutoAnimate",
}


def read_package_json(root: Path) -> Dict[str, str]:
    pkg_path = root / "package.json"
    if not pkg_path.is_file():
        return {}
    try:
        data = json.loads(pkg_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    deps: Dict[str, str] = {}
    for key in ("dependencies", "devDependencies", "peerDependencies"):
        section = data.get(key)
        if isinstance(section, dict):
            for name, ver in section.items():
                deps[str(name)] = str(ver)
    return deps


def get_git_status(root: Path) -> Dict[str, object]:
    if not (root / ".git").exists():
        return {"is_git_repo": False, "dirty_files": []}
    try:
        proc = subprocess.run(
            ["git", "status", "--short"],
            cwd=str(root),
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if proc.returncode != 0:
            return {"is_git_repo": True, "dirty_files": [], "note": proc.stderr.strip()}
        dirty = [line for line in proc.stdout.splitlines() if line.strip()]
        return {"is_git_repo": True, "dirty_files": dirty}
    except (OSError, subprocess.SubprocessError) as exc:
        return {"is_git_repo": True, "dirty_files": [], "note": str(exc)}


def classify_path(rel_path: Path) -> str:
    parts_lower = [p.lower() for p in rel_path.parts]
    name_lower = rel_path.name.lower()
    suffix_lower = rel_path.suffix.lower()

    # Check prohibited paths first (strict safety priority)
    if any(p in PROHIBITED_DIR_NAMES for p in parts_lower[:-1]):
        return "prohibited_backend"
    if parts_lower[:2] == [".github", "workflows"]:
        return "prohibited_backend"
    if name_lower in PROHIBITED_EXACT_FILES or any(
        name_lower.startswith(pref) for pref in PROHIBITED_FILE_PREFIXES
    ):
        return "prohibited_backend"
    if suffix_lower in BACKEND_EXTENSIONS:
        return "prohibited_backend"
    if any(
        token in name_lower
        for token in (".controller.", ".service.", ".model.", ".repository.", ".migration.", "route.ts", "route.js")
    ):
        return "prohibited_backend"
    if name_lower in ("middleware.ts", "middleware.js", "auth.ts", "auth.js"):
        return "prohibited_backend"

    # Frontend presentation files
    if suffix_lower in FRONTEND_EXTENSIONS:
        return "safe_frontend"
    if name_lower.startswith("tailwind.config"):
        return "safe_frontend"
    if any(p in ("components", "styles", "css", "public", "assets", "ui", "layouts") for p in parts_lower[:-1]):
        if suffix_lower in (".ts", ".js", ".mjs", ".cjs", ".json"):
            return "safe_frontend"

    return "review_before_editing"


def read_design_profile(root: Path) -> Dict[str, object]:
    profile_path = root / ".design" / "profile.json"
    if not profile_path.is_file():
        return {"exists": False, "path": ".design/profile.json"}
    try:
        data = json.loads(profile_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"exists": True, "path": ".design/profile.json", "error": str(exc)}
    palette = data.get("palette", {}) if isinstance(data, dict) else {}
    anim = data.get("animation", {}) if isinstance(data, dict) else {}
    return {
        "exists": True,
        "path": ".design/profile.json",
        "projectName": data.get("projectName"),
        "visualDirection": data.get("visualDirection"),
        "paletteName": palette.get("name") if isinstance(palette, dict) else None,
        "animationStyle": anim.get("primaryStyle") if isinstance(anim, dict) else None,
        "animationIntensity": anim.get("intensity") if isinstance(anim, dict) else None,
        "overwriteProtection": "Never overwrite without explicit user approval",
    }


def inspect_repository(root: Path) -> Dict[str, object]:
    root = root.resolve()
    deps = read_package_json(root)

    frameworks = [label for pkg, label in FRAMEWORK_DEPS.items() if pkg in deps]
    styling = [label for pkg, label in STYLING_DEPS.items() if pkg in deps]
    animation_libs = [
        {"package": pkg, "name": label, "version": deps[pkg]}
        for pkg, label in ANIMATION_DEPS.items()
        if pkg in deps
    ]

    safe_frontend: List[str] = []
    prohibited_backend: List[str] = []
    review_files: List[str] = []

    has_css = False
    has_scss = False
    has_css_modules = False
    has_html = False

    for path in sorted(root.rglob("*")):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        rel_posix = rel.as_posix()
        name_lower = path.name.lower()

        if name_lower.endswith(".module.css") or name_lower.endswith(".module.scss"):
            has_css_modules = True
        elif path.suffix.lower() in (".scss", ".sass"):
            has_scss = True
        elif path.suffix.lower() == ".css":
            has_css = True
        elif path.suffix.lower() in (".html", ".htm"):
            has_html = True

        bucket = classify_path(rel)
        if bucket == "prohibited_backend":
            prohibited_backend.append(rel_posix)
        elif bucket == "safe_frontend":
            safe_frontend.append(rel_posix)
        else:
            review_files.append(rel_posix)

    if not frameworks and has_html:
        frameworks.append("Vanilla HTML/CSS/JS")
    if has_css_modules and "CSS Modules" not in styling:
        styling.append("CSS Modules")
    if has_scss and "Sass/SCSS" not in styling:
        styling.append("Sass/SCSS")
    if has_css and "Plain CSS" not in styling:
        styling.append("Plain CSS")

    return {
        "root": str(root),
        "frameworks": frameworks,
        "styling": styling,
        "animation_libraries": animation_libs,
        "design_profile": read_design_profile(root),
        "safe_frontend_count": len(safe_frontend),
        "prohibited_backend_count": len(prohibited_backend),
        "safe_frontend_sample": safe_frontend[:40],
        "prohibited_backend_files": prohibited_backend[:60],
        "review_before_editing_count": len(review_files),
        "git": get_git_status(root),
    }


def format_markdown(report: Dict[str, object]) -> str:
    frameworks = ", ".join(report["frameworks"]) or "None detected"  # type: ignore[arg-type]
    styling = ", ".join(report["styling"]) or "None detected"  # type: ignore[arg-type]
    anims = report["animation_libraries"]
    anim_str = (
        ", ".join(f"{a['name']} ({a['version']})" for a in anims)  # type: ignore[union-attr]
        if anims
        else "None installed (prefer Pure CSS or minimal single library)"
    )
    dp = report.get("design_profile", {})
    dp_str = (
        f"Found (`{dp.get('path')}` — {dp.get('visualDirection')}, {dp.get('paletteName')}; reuse & never overwrite without approval)"
        if isinstance(dp, dict) and dp.get("exists")
        else "None found (will offer to save after approval)"
    )
    git_info = report["git"]
    lines = [
        f"# Frontend Inspection Report: `{report['root']}`",
        "",
        f"- **Frameworks**: {frameworks}",
        f"- **Styling**: {styling}",
        f"- **Animation Libraries**: {anim_str}",
        f"- **Saved `.design/` Profile**: {dp_str}",
        f"- **Frontend Preservation Mode**: ON by default",
        f"- **Safe Frontend Files**: {report['safe_frontend_count']}",
        f"- **Prohibited Backend / Infra Files**: {report['prohibited_backend_count']}",
        f"- **Files Requiring Manual Scope Check**: {report['review_before_editing_count']}",
        f"- **Git Repo**: {git_info['is_git_repo']} (dirty entries: {len(git_info['dirty_files'])})",  # type: ignore[index]
        "",
    ]
    if report["prohibited_backend_files"]:
        lines.append("## Strictly Prohibited Files (DO NOT MODIFY)")
        for item in report["prohibited_backend_files"]:  # type: ignore[index]
            lines.append(f"- `{item}`")
        lines.append("")
    if report["safe_frontend_sample"]:
        lines.append("## Safe Frontend Files (Sample)")
        for item in report["safe_frontend_sample"]:  # type: ignore[index]
            lines.append(f"- `{item}`")
        lines.append("")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Read-only frontend/backend boundary and stack inspector."
    )
    parser.add_argument("--path", type=Path, default=Path("."), help="Target repository directory")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args(argv)

    if not args.path.is_dir():
        print(f"Directory not found: {args.path}", file=sys.stderr)
        return 1

    report = inspect_repository(args.path)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
