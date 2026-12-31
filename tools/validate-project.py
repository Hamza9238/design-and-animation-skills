#!/usr/bin/env python3
"""Repository integrity validator for premium-frontend-design-skills.

Verifies:
  1. Required top-level files, skills (15), styles (10), patterns (9), tools (4),
     eval specs (10), examples, and docs (5).
  2. Valid Agent Skills (agentskills.io) YAML frontmatter on every skills/*/SKILL.md.
  3. Zero empty or stub Markdown files (< 400 bytes) and valid Python syntax for tools.
  4. Every relative Markdown link resolves to an existing file or directory.
  5. All 10 upstream source URLs are documented in SOURCES.md.

Usage:
  python tools/validate-project.py
  python tools/validate-project.py --root . --json
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    print(f"Missing PyYAML ({exc}). Install with: pip install pyyaml", file=sys.stderr)
    raise SystemExit(2)


NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")

EXPECTED_SKILLS = {
    "frontend-design-orchestrator",
    "design-discovery",
    "creative-direction",
    "color-intelligence",
    "screenshot-to-design-system",
    "premium-ui-design",
    "website-design",
    "application-ui-design",
    "animation-director",
    "advanced-web-animation",
    "animation-performance",
    "accessible-motion",
    "frontend-preservation",
    "anti-ai-slop",
    "frontend-visual-qa",
}

EXPECTED_STYLES = {
    "apple-inspired",
    "minimal",
    "editorial",
    "cinematic",
    "playful",
    "brutalist",
    "luxury",
    "futuristic",
    "hand-drawn",
    "immersive",
}

EXPECTED_PATTERNS = {
    "hero-sections",
    "navigation",
    "product-showcases",
    "dashboards",
    "ecommerce",
    "portfolios",
    "forms",
    "tables",
    "page-transitions",
}

EXPECTED_TOOLS = {
    "extract-palette.py",
    "check-contrast.py",
    "inspect-frontend.py",
    "design-profile.py",
    "install-editor.py",
    "launch-studio.py",
    "validate-project.py",
}

EXPECTED_DOCS = {
    "quick-start.md",
    "commands.md",
    "troubleshooting.md",
    "plugins-and-extensions.md",
    "installation.md",
    "usage.md",
    "architecture.md",
    "skill-selection.md",
    "integrations.md",
}

EXPECTED_COMMANDS = {
    "design.md",
    "redesign.md",
    "animate.md",
    "palette.md",
    "from-screenshot.md",
    "explore-styles.md",
    "critique.md",
    "polish.md",
    "responsive.md",
    "profile.md",
}

ANTIGRAVITY_PLUGIN_KEYS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}

REQUIRED_JSON_MANIFESTS = [
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/plugin.json",
    "gemini-extension.json",
    ".mcp.json",
    "package.json",
    "extensions/vscode/package.json",
]

EXTRA_PYTHON_FILES = [
    "mcp/server.py",
    "extensions/vscode/scripts/build-vsix.py",
]

REQUIRED_TOP_LEVEL = [
    "README.md",
    "AGENTS.md",
    "SOURCES.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
]

REQUIRED_UPSTREAM_URLS = [
    "https://github.com/MiddleSugar7000/premium-saas-web-skill",
    "https://github.com/plugin87/ux-ui-agent-skills",
    "https://github.com/emilkowalski/skills",
    "https://github.com/pbakaus/impeccable",
    "https://github.com/iart-ai/web-animation-skills",
    "https://github.com/072777/imperfect-doodles",
    "https://github.com/tkabalin/WebGL-Fluid-Background",
    "https://github.com/Devilkil/social-media-ad-design-skill",
    "https://github.com/iart-ai/motion-skills",
    "https://motion.dev/docs/animate",
]


def parse_frontmatter(text: str) -> Tuple[Optional[Dict[str, object]], str]:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, "Missing opening YAML frontmatter delimiter '---'"
    lines = text.splitlines()
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "Missing closing YAML frontmatter delimiter '---'"
    raw_yaml = "\n".join(lines[1:end_idx])
    try:
        parsed = yaml.safe_load(raw_yaml)
    except yaml.YAMLError as exc:
        return None, f"Invalid YAML frontmatter: {exc}"
    if not isinstance(parsed, dict):
        return None, "YAML frontmatter must be a key-value mapping"
    return parsed, ""


def strip_fenced_code(md_text: str) -> str:
    out_lines: List[str] = []
    in_fence = False
    for line in md_text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out_lines.append(line)
    return "\n".join(out_lines)


def validate_repo(root: Path) -> Dict[str, object]:
    root = root.resolve()
    errors: List[str] = []
    stats: Dict[str, int] = {}

    # 1. Top-level files
    for fname in REQUIRED_TOP_LEVEL:
        fpath = root / fname
        if not fpath.is_file():
            errors.append(f"Missing required top-level file: {fname}")

    # 2. Skills & Agent Skills frontmatter
    skills_dir = root / "skills"
    found_skills = set()
    seen_names = set()
    if skills_dir.is_dir():
        for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            found_skills.add(skill_dir.name)
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"Missing SKILL.md in skills/{skill_dir.name}")
                continue
            text = skill_md.read_text(encoding="utf-8")
            fm, err = parse_frontmatter(text)
            if err or fm is None:
                errors.append(f"skills/{skill_dir.name}/SKILL.md: {err}")
                continue

            name = fm.get("name")
            desc = fm.get("description")
            compat = fm.get("compatibility")

            if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 64:
                errors.append(f"skills/{skill_dir.name}/SKILL.md: invalid frontmatter 'name': {name!r}")
            else:
                if name != skill_dir.name:
                    errors.append(
                        f"skills/{skill_dir.name}/SKILL.md: frontmatter name {name!r} != directory {skill_dir.name!r}"
                    )
                if name in seen_names:
                    errors.append(f"Duplicate skill name: {name}")
                seen_names.add(name)

            if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
                errors.append(f"skills/{skill_dir.name}/SKILL.md: invalid or missing 'description'")
            if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
                errors.append(f"skills/{skill_dir.name}/SKILL.md: 'compatibility' exceeds 500 chars or is invalid")
    else:
        errors.append("Missing skills/ directory")

    missing_skills = sorted(EXPECTED_SKILLS - found_skills)
    if missing_skills:
        errors.append(f"Missing expected skills: {', '.join(missing_skills)}")
    stats["skills"] = len(found_skills)

    # 3. Styles
    styles_dir = root / "styles"
    found_styles = {
        p.name for p in styles_dir.iterdir() if p.is_dir() and (p / "STYLE.md").is_file()
    } if styles_dir.is_dir() else set()
    missing_styles = sorted(EXPECTED_STYLES - found_styles)
    if missing_styles:
        errors.append(f"Missing expected style presets: {', '.join(missing_styles)}")
    stats["styles"] = len(found_styles)

    # 4. Patterns
    patterns_dir = root / "patterns"
    found_patterns = {
        p.name for p in patterns_dir.iterdir() if p.is_dir() and (p / "PATTERN.md").is_file()
    } if patterns_dir.is_dir() else set()
    missing_patterns = sorted(EXPECTED_PATTERNS - found_patterns)
    if missing_patterns:
        errors.append(f"Missing expected pattern blueprints: {', '.join(missing_patterns)}")
    stats["patterns"] = len(found_patterns)

    # 5. Tools & Python syntax check
    tools_dir = root / "tools"
    found_tools = set()
    if tools_dir.is_dir():
        for py_file in sorted(tools_dir.glob("*.py")):
            found_tools.add(py_file.name)
            try:
                ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
            except SyntaxError as exc:
                errors.append(f"Python syntax error in tools/{py_file.name}: {exc}")
    missing_tools = sorted(EXPECTED_TOOLS - found_tools)
    if missing_tools:
        errors.append(f"Missing expected tools: {', '.join(missing_tools)}")
    stats["tools"] = len(found_tools)

    # 6. Docs
    docs_dir = root / "docs"
    found_docs = {p.name for p in docs_dir.glob("*.md")} if docs_dir.is_dir() else set()
    missing_docs = sorted(EXPECTED_DOCS - found_docs)
    if missing_docs:
        errors.append(f"Missing expected docs: {', '.join(missing_docs)}")
    stats["docs"] = len(found_docs)

    # 7. Evals (at least 10 eval specs across categories)
    evals_dir = root / "evals"
    eval_specs = sorted(evals_dir.rglob("eval-*.md")) if evals_dir.is_dir() else []
    if len(eval_specs) < 10:
        errors.append(f"Expected >= 10 eval specs under evals/, found {len(eval_specs)}")
    stats["evals"] = len(eval_specs)

    # 8. Examples
    examples_dir = root / "examples"
    example_files = sorted(examples_dir.rglob("*.md")) if examples_dir.is_dir() else []
    if len(example_files) < 4:
        errors.append(f"Expected >= 4 example files under examples/, found {len(example_files)}")
    stats["examples"] = len(example_files)

    # 9. Non-empty check & Relative Markdown link verification across all .md files
    ignored_dirs = {".git", "node_modules", ".pytest_cache", ".venv", "venv", "__pycache__", "dist", "build"}
    md_files = sorted(
        p for p in root.rglob("*.md") if not any(part in ignored_dirs for part in p.parts)
    )
    stats["markdown_files"] = len(md_files)
    links_checked = 0

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        if len(text.strip()) < 400:
            errors.append(f"Markdown file appears too short / stub (<400 chars): {md_file.relative_to(root)}")

        body = strip_fenced_code(text)
        for match in LINK_RE.finditer(body):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            # Strip anchor fragments and optional link titles
            target_part = raw_target.split()[0].split("#")[0]
            if not target_part:
                continue
            links_checked += 1
            resolved = (md_file.parent / target_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken link in {md_file.relative_to(root).as_posix()}: '{raw_target}'"
                )
    stats["links_checked"] = links_checked

    # 10. SOURCES.md upstream URL coverage
    sources_path = root / "SOURCES.md"
    if sources_path.is_file():
        sources_text = sources_path.read_text(encoding="utf-8")
        for url in REQUIRED_UPSTREAM_URLS:
            if url not in sources_text:
                errors.append(f"SOURCES.md missing upstream attribution URL: {url}")

    # 11. Slash commands in commands/
    commands_dir = root / "commands"
    found_commands = {p.name for p in commands_dir.glob("*.md")} if commands_dir.is_dir() else set()
    missing_commands = sorted(EXPECTED_COMMANDS - found_commands)
    if missing_commands:
        errors.append(f"Missing expected slash commands: {', '.join(missing_commands)}")
    stats["commands"] = len(found_commands)

    # 12. Plugin, extension & MCP JSON manifests
    valid_manifests = 0
    for rel_manifest in REQUIRED_JSON_MANIFESTS:
        mpath = root / rel_manifest
        if not mpath.is_file():
            errors.append(f"Missing required plugin/extension manifest: {rel_manifest}")
            continue
        try:
            parsed = json.loads(mpath.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {rel_manifest}: {exc}")
            continue
        if not isinstance(parsed, dict):
            errors.append(f"Manifest must be a JSON object: {rel_manifest}")
            continue
        valid_manifests += 1

        if rel_manifest == "plugin.json":
            unknown = sorted(set(parsed.keys()) - ANTIGRAVITY_PLUGIN_KEYS)
            if unknown:
                errors.append(f"plugin.json contains unsupported top-level key(s): {', '.join(unknown)}")
            logo_rel = parsed.get("logo")
            if isinstance(logo_rel, str) and not (root / logo_rel).is_file():
                errors.append(f"plugin.json logo path does not exist: {logo_rel}")
    stats["manifests"] = valid_manifests

    # 13. Extra Python scripts (MCP server & VSIX packager) syntax check
    for rel_py in EXTRA_PYTHON_FILES:
        py_path = root / rel_py
        if not py_path.is_file():
            errors.append(f"Missing expected Python module: {rel_py}")
            continue
        try:
            ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
        except SyntaxError as exc:
            errors.append(f"Python syntax error in {rel_py}: {exc}")

    # 14. Studio UI & VS Code extension UI consistency checks
    for rel_ui in (
        "studio/index.html",
        "studio/styles.css",
        "studio/app.js",
        "extensions/vscode/media/activity-icon.svg",
        "extensions/vscode/extension.js",
    ):
        if not (root / rel_ui).is_file():
            errors.append(f"Missing expected UI file: {rel_ui}")

    vs_pkg_path = root / "extensions" / "vscode" / "package.json"
    vs_ext_path = root / "extensions" / "vscode" / "extension.js"
    if vs_pkg_path.is_file() and vs_ext_path.is_file():
        vs_pkg = json.loads(vs_pkg_path.read_text(encoding="utf-8"))
        vs_ext = vs_ext_path.read_text(encoding="utf-8")
        for cmd in vs_pkg.get("contributes", {}).get("commands", []):
            cid = cmd.get("command", "")
            if cid and f'"{cid}"' not in vs_ext:
                errors.append(f"VS Code command declared in package.json not registered in extension.js: {cid}")
        for container_views in vs_pkg.get("contributes", {}).get("views", {}).values():
            for view in container_views:
                vid = view.get("id", "")
                if vid and f'"{vid}"' not in vs_ext:
                    errors.append(f"VS Code view declared in package.json not registered in extension.js: {vid}")

    return {"valid": len(errors) == 0, "stats": stats, "errors": errors}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate premium-frontend-design-skills repo integrity.")
    parser.add_argument("--root", type=Path, default=Path("."), help="Repository root directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    result = validate_repo(args.root)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        s = result["stats"]
        print(
            f"Checked {s['markdown_files']} markdown files, {s['skills']} skills, "  # type: ignore[index]
            f"{s['styles']} styles, {s['patterns']} patterns, {s['tools']} tools, "  # type: ignore[index]
            f"{s['evals']} evals, {s['examples']} examples, {s['links_checked']} internal links."  # type: ignore[index]
        )
        if result["valid"]:
            print("VALIDATION PASSED: 0 errors.")
        else:
            print(f"VALIDATION FAILED: {len(result['errors'])} error(s):")  # type: ignore[arg-type]
            for err in result["errors"]:  # type: ignore[index]
                print(f"  - {err}")

    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
