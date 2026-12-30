#!/usr/bin/env python3
"""Universal multi-editor plugin & skill installer (Python 3 stdlib only).

Installs Premium Frontend Design & Motion Intelligence into ANY supported code
editor—either project-scoped (--scope project) or user-global (--scope global)—
without overwriting existing user AGENTS.md or .design/ profiles unless --force.

Supported editors:
  auto, all, claude-code, cursor, windsurf, vscode, antigravity, codex,
  gemini-cli, cline, roo-code, jetbrains, zed, opencode, neovim

Usage:
  python tools/install-editor.py --editor auto --target /path/to/project
  python tools/install-editor.py --editor cursor --target /path/to/project --with-mcp
  python tools/install-editor.py --editor all --target /path/to/project
  python tools/install-editor.py --editor antigravity --scope global
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional


REPO_ROOT = Path(__file__).resolve().parent.parent

ALL_EDITORS = [
    "vscode",
    "cursor",
    "windsurf",
    "claude-code",
    "antigravity",
    "codex",
    "gemini-cli",
    "cline",
    "roo-code",
    "jetbrains",
    "zed",
    "opencode",
    "neovim",
]


def copy_tree(src: Path, dst: Path, dry_run: bool, actions: List[str]) -> None:
    if not src.exists():
        return
    actions.append(f"copy {dst}")
    if dry_run:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst, dirs_exist_ok=True)


def copy_file_safe(
    src: Path, dst: Path, force: bool, dry_run: bool, actions: List[str], skipped: List[str]
) -> None:
    if not src.is_file():
        return
    if dst.exists() and not force:
        skipped.append(str(dst))
        return
    actions.append(f"write {dst}")
    if dry_run:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def write_mcp_json(dst: Path, top_key: str, force: bool, dry_run: bool, actions: List[str], skipped: List[str]) -> None:
    if dst.exists() and not force:
        skipped.append(str(dst))
        return
    server_script = (REPO_ROOT / "mcp" / "server.py").resolve().as_posix()
    payload = {
        top_key: {
            "premium-frontend-design-tools": {
                "command": "python",
                "args": [server_script],
            }
        }
    }
    actions.append(f"write {dst}")
    if dry_run:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def detect_project_editors(target: Path) -> List[str]:
    found: List[str] = []
    markers = [
        (".claude", "claude-code"),
        (".cursor", "cursor"),
        (".windsurf", "windsurf"),
        (".vscode", "vscode"),
        (".github", "vscode"),
        (".agents", "codex"),
        (".gemini", "gemini-cli"),
        (".clinerules", "cline"),
        (".roo", "roo-code"),
        (".idea", "jetbrains"),
        (".junie", "jetbrains"),
        (".zed", "zed"),
    ]
    for folder, editor in markers:
        if (target / folder).exists() and editor not in found:
            found.append(editor)
    if not found:
        # Sensible universal default covering VS Code Copilot + Codex/Zed/JetBrains AGENTS.md
        found = ["vscode", "codex"]
    return found


def install_project(
    editor: str, target: Path, with_mcp: bool, force: bool, dry_run: bool, actions: List[str], skipped: List[str]
) -> None:
    skills_src = REPO_ROOT / "skills"
    commands_src = REPO_ROOT / "commands"
    editors_src = REPO_ROOT / "editors"

    if editor == "vscode":
        copy_tree(skills_src, target / ".github" / "skills", dry_run, actions)
        copy_file_safe(
            editors_src / "vscode-copilot" / "copilot-instructions.md",
            target / ".github" / "copilot-instructions.md",
            force,
            dry_run,
            actions,
            skipped,
        )
        if with_mcp:
            write_mcp_json(target / ".vscode" / "mcp.json", "servers", force, dry_run, actions, skipped)

    elif editor == "cursor":
        copy_tree(skills_src, target / ".cursor" / "skills", dry_run, actions)
        copy_tree(editors_src / "cursor" / "rules", target / ".cursor" / "rules", dry_run, actions)
        copy_tree(commands_src, target / ".cursor" / "commands", dry_run, actions)
        if with_mcp:
            write_mcp_json(target / ".cursor" / "mcp.json", "mcpServers", force, dry_run, actions, skipped)

    elif editor == "windsurf":
        copy_tree(skills_src, target / ".windsurf" / "skills", dry_run, actions)
        copy_tree(editors_src / "windsurf" / "rules", target / ".windsurf" / "rules", dry_run, actions)

    elif editor == "claude-code":
        copy_tree(skills_src, target / ".claude" / "skills", dry_run, actions)
        copy_tree(commands_src, target / ".claude" / "commands", dry_run, actions)
        if with_mcp:
            write_mcp_json(target / ".mcp.json", "mcpServers", force, dry_run, actions, skipped)

    elif editor == "antigravity":
        plugin_dst = target / ".agents" / "plugins" / "premium-frontend-design"
        copy_file_safe(REPO_ROOT / "plugin.json", plugin_dst / "plugin.json", True, dry_run, actions, skipped)
        copy_file_safe(REPO_ROOT / "assets" / "logo.svg", plugin_dst / "assets" / "logo.svg", True, dry_run, actions, skipped)
        copy_file_safe(REPO_ROOT / "rules" / "AGENTS.md", plugin_dst / "rules" / "AGENTS.md", True, dry_run, actions, skipped)
        copy_tree(skills_src, plugin_dst / "skills", dry_run, actions)

    elif editor == "codex":
        copy_tree(skills_src, target / ".agents" / "skills", dry_run, actions)
        copy_file_safe(REPO_ROOT / "AGENTS.md", target / "AGENTS.md", force, dry_run, actions, skipped)

    elif editor == "gemini-cli":
        copy_tree(skills_src, target / ".gemini" / "skills", dry_run, actions)
        copy_file_safe(REPO_ROOT / "GEMINI.md", target / "GEMINI.md", force, dry_run, actions, skipped)

    elif editor == "cline":
        copy_tree(editors_src / "cline", target / ".clinerules", dry_run, actions)
        copy_tree(skills_src, target / ".agents" / "skills", dry_run, actions)

    elif editor == "roo-code":
        copy_tree(editors_src / "roo-code", target / ".roo" / "rules", dry_run, actions)
        copy_tree(skills_src, target / ".agents" / "skills", dry_run, actions)

    elif editor == "jetbrains":
        copy_file_safe(
            editors_src / "jetbrains" / "junie-guidelines.md",
            target / ".junie" / "guidelines.md",
            force,
            dry_run,
            actions,
            skipped,
        )
        copy_file_safe(
            editors_src / "jetbrains" / "ai-assistant-rule.md",
            target / ".aiassistant" / "rules" / "frontend-design.md",
            force,
            dry_run,
            actions,
            skipped,
        )
        copy_tree(skills_src, target / ".agents" / "skills", dry_run, actions)
        copy_file_safe(REPO_ROOT / "AGENTS.md", target / "AGENTS.md", force, dry_run, actions, skipped)

    elif editor == "zed":
        copy_file_safe(REPO_ROOT / "AGENTS.md", target / "AGENTS.md", force, dry_run, actions, skipped)
        copy_file_safe(editors_src / "zed" / "rules.md", target / ".rules", force, dry_run, actions, skipped)
        copy_tree(skills_src, target / ".agents" / "skills", dry_run, actions)

    elif editor == "opencode":
        copy_tree(skills_src, target / ".agents" / "skills", dry_run, actions)
        copy_file_safe(REPO_ROOT / "AGENTS.md", target / "AGENTS.md", force, dry_run, actions, skipped)
        copy_file_safe(
            editors_src / "opencode" / "opencode.jsonc",
            target / "opencode.jsonc",
            force,
            dry_run,
            actions,
            skipped,
        )

    elif editor == "neovim":
        copy_tree(skills_src, target / ".agents" / "skills", dry_run, actions)
        copy_file_safe(
            editors_src / "neovim" / "avante-codecompanion.lua",
            target / ".nvim-design-skills.lua",
            force,
            dry_run,
            actions,
            skipped,
        )


def install_global(
    editor: str, home: Path, dry_run: bool, actions: List[str], skipped: List[str]
) -> None:
    skills_src = REPO_ROOT / "skills"
    commands_src = REPO_ROOT / "commands"

    if editor == "antigravity":
        plugin_dst = home / ".gemini" / "config" / "plugins" / "premium-frontend-design"
        copy_file_safe(REPO_ROOT / "plugin.json", plugin_dst / "plugin.json", True, dry_run, actions, skipped)
        copy_file_safe(REPO_ROOT / "assets" / "logo.svg", plugin_dst / "assets" / "logo.svg", True, dry_run, actions, skipped)
        copy_file_safe(REPO_ROOT / "rules" / "AGENTS.md", plugin_dst / "rules" / "AGENTS.md", True, dry_run, actions, skipped)
        copy_tree(skills_src, plugin_dst / "skills", dry_run, actions)
    elif editor == "claude-code":
        copy_tree(skills_src, home / ".claude" / "skills", dry_run, actions)
        copy_tree(commands_src, home / ".claude" / "commands", dry_run, actions)
    elif editor == "cursor":
        copy_tree(skills_src, home / ".cursor" / "skills", dry_run, actions)
    elif editor == "windsurf":
        copy_tree(skills_src, home / ".codeium" / "windsurf" / "skills", dry_run, actions)
    elif editor in ("codex", "vscode", "zed", "opencode", "cline", "roo-code", "neovim"):
        copy_tree(skills_src, home / ".agents" / "skills", dry_run, actions)
    elif editor == "jetbrains":
        copy_tree(skills_src, home / ".agents" / "skills", dry_run, actions)
        copy_file_safe(REPO_ROOT / "AGENTS.md", home / ".junie" / "AGENTS.md", False, dry_run, actions, skipped)
    elif editor == "gemini-cli":
        copy_tree(skills_src, home / ".gemini" / "skills", dry_run, actions)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Install Premium Frontend Design & Motion Intelligence into any code editor."
    )
    parser.add_argument(
        "--editor",
        default="auto",
        choices=["auto", "all", *ALL_EDITORS],
        help="Target editor (default: auto-detect in project)",
    )
    parser.add_argument("--scope", choices=["project", "global"], default="project")
    parser.add_argument("--target", type=Path, default=Path("."), help="Target project directory (for project scope)")
    parser.add_argument("--home-dir", type=Path, help="Override home directory (useful for testing global scope)")
    parser.add_argument("--with-mcp", action="store_true", help="Also write local MCP server config pointing to mcp/server.py")
    parser.add_argument("--force", action="store_true", help="Allow overwriting existing AGENTS.md or editor rule files")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without writing any files")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    target = args.target.resolve()
    home = (args.home_dir or Path.home()).resolve()

    if args.scope == "project" and not target.is_dir():
        print(f"Target directory not found: {target}", file=sys.stderr)
        return 1

    if args.editor == "all":
        selected = list(ALL_EDITORS)
    elif args.editor == "auto":
        selected = detect_project_editors(target) if args.scope == "project" else ["claude-code", "cursor", "codex"]
    else:
        selected = [args.editor]

    actions: List[str] = []
    skipped: List[str] = []

    for ed in selected:
        if args.scope == "project":
            install_project(ed, target, args.with_mcp, args.force, args.dry_run, actions, skipped)
        else:
            install_global(ed, home, args.dry_run, actions, skipped)

    report: Dict[str, object] = {
        "scope": args.scope,
        "target": str(target if args.scope == "project" else home),
        "editors": selected,
        "dry_run": args.dry_run,
        "actions": actions,
        "skipped_existing": skipped,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        mode_label = "[DRY RUN] " if args.dry_run else ""
        print(f"{mode_label}Installed Premium Frontend Design Skills ({args.scope}) for: {', '.join(selected)}")
        for act in actions:
            print(f"  + {act}")
        if skipped:
            print("Skipped existing files (pass --force to overwrite):")
            for s in skipped:
                print(f"  - {s}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
