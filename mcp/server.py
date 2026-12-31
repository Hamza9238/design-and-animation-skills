#!/usr/bin/env python3
"""Zero-dependency stdio Model Context Protocol (MCP) server for all code editors.

Exposes the repository's skills, quick-command prompts, WCAG 2.2 contrast checker,
frontend/backend boundary inspector, .design/ profile manager, and local offline
screenshot palette extractor to ANY MCP-compatible editor (VS Code, Cursor,
Windsurf, Claude Code, Antigravity, Gemini CLI, Zed, JetBrains, OpenCode,
Cline, Roo Code, Neovim).

Protocol: JSON-RPC 2.0 over stdio (newline-delimited JSON).
Run: python mcp/server.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional


REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"
SKILLS_DIR = REPO_ROOT / "skills"
COMMANDS_DIR = REPO_ROOT / "commands"
STYLES_DIR = REPO_ROOT / "styles"
PATTERNS_DIR = REPO_ROOT / "patterns"

SERVER_INFO = {
    "name": "premium-frontend-design-tools",
    "version": "1.2.0",
}

PROTOCOL_VERSION = "2024-11-05"


def run_local_tool(script: str, args: List[str]) -> Dict[str, Any]:
    proc = subprocess.run(
        [sys.executable, str(TOOLS_DIR / script), *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    out = proc.stdout.strip()
    err = proc.stderr.strip()
    return {
        "returncode": proc.returncode,
        "stdout": out,
        "stderr": err,
    }


def safe_resolve_under(base: Path, rel_path: str) -> Optional[Path]:
    try:
        candidate = (base / rel_path).resolve()
        candidate.relative_to(base.resolve())
        return candidate if candidate.is_file() else None
    except (ValueError, OSError):
        return None


def get_tools_schema() -> List[Dict[str, Any]]:
    return [
        {
            "name": "check_contrast",
            "description": "Compute exact WCAG 2.2 contrast ratio for a #HEX/rgb color pair or CSS token file, and suggest a nearest hue-preserving passing color on failure.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "fg": {"type": "string", "description": "Foreground color (e.g. #0F6B52)"},
                    "bg": {"type": "string", "description": "Background color (e.g. #F7F5F0)"},
                    "css_path": {"type": "string", "description": "Optional CSS token file path instead of fg/bg"},
                    "target": {"type": "number", "description": "Target ratio (default 4.5)"},
                },
            },
        },
        {
            "name": "inspect_frontend",
            "description": "Read-only inspection of a project directory: detects frontend framework, styling, installed animation libraries, .design/ profile, and strictly prohibited backend files.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Project directory path (default '.')"},
                },
            },
        },
        {
            "name": "manage_design_profile",
            "description": "Read or create a project .design/profile.json and .design/tokens.css with strict overwrite protection (refuses overwrite unless approve_overwrite is true).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["show", "init"], "description": "show or init"},
                    "path": {"type": "string", "description": "Project directory path"},
                    "name": {"type": "string", "description": "Project display name (for init)"},
                    "direction": {"type": "string", "description": "Visual direction preset (e.g. minimal, editorial)"},
                    "primary": {"type": "string", "description": "Primary brand HEX color"},
                    "animation": {"type": "string", "description": "Primary animation style name"},
                    "intensity": {"type": "string", "enum": ["subtle", "balanced", "expressive"]},
                    "approve_overwrite": {
                        "type": "boolean",
                        "description": "Must be true ONLY after explicit user approval to replace an existing profile",
                    },
                },
                "required": ["action", "path"],
            },
        },
        {
            "name": "extract_palette",
            "description": "Offline local screenshot/image-to-palette extractor returning 3 coordinated WCAG-checked palettes without uploading images externally.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "image_path": {"type": "string", "description": "Local path to PNG/JPEG/WEBP image"},
                    "clusters": {"type": "integer", "description": "Number of k-means clusters (default 8)"},
                },
                "required": ["image_path"],
            },
        },
        {
            "name": "list_skills_and_commands",
            "description": "List all 15 modular frontend design skills, 10 style presets, 9 UI patterns, and 10 discoverable quick commands.",
            "inputSchema": {"type": "object", "properties": {}},
        },
        {
            "name": "load_skill",
            "description": "Load a specific skill SKILL.md, skill reference, style preset, or UI pattern on demand (progressive disclosure).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "kind": {"type": "string", "enum": ["skill", "style", "pattern", "command"], "default": "skill"},
                    "name": {"type": "string", "description": "Skill, style, pattern, or command name (e.g. frontend-design-orchestrator)"},
                    "reference": {"type": "string", "description": "Optional reference filename inside skills/<name>/references/"},
                },
                "required": ["name"],
            },
        },
    ]


def handle_tool_call(name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    if name == "check_contrast":
        args: List[str] = ["--json"]
        if arguments.get("css_path"):
            args.extend(["--css", str(arguments["css_path"])])
        else:
            args.extend(["--fg", str(arguments.get("fg", "")), "--bg", str(arguments.get("bg", ""))])
        if arguments.get("target") is not None:
            args.extend(["--target", str(arguments["target"])])
        res = run_local_tool("check-contrast.py", args)
        text = res["stdout"] or res["stderr"] or "No output"
        return {"content": [{"type": "text", "text": text}], "isError": res["returncode"] not in (0, 1)}

    if name == "inspect_frontend":
        target = str(arguments.get("path", "."))
        res = run_local_tool("inspect-frontend.py", ["--path", target, "--json"])
        text = res["stdout"] or res["stderr"] or "Inspection failed"
        return {"content": [{"type": "text", "text": text}], "isError": res["returncode"] != 0}

    if name == "manage_design_profile":
        action = str(arguments.get("action", "show"))
        target = str(arguments.get("path", "."))
        args = [action, "--path", target, "--json"]
        if action == "init":
            if arguments.get("name"):
                args.extend(["--name", str(arguments["name"])])
            if arguments.get("direction"):
                args.extend(["--direction", str(arguments["direction"])])
            if arguments.get("primary"):
                args.extend(["--primary", str(arguments["primary"])])
            if arguments.get("animation"):
                args.extend(["--animation", str(arguments["animation"])])
            if arguments.get("intensity"):
                args.extend(["--intensity", str(arguments["intensity"])])
            if arguments.get("approve_overwrite") is True:
                args.append("--approve-overwrite")
        res = run_local_tool("design-profile.py", args)
        text = res["stdout"] or res["stderr"] or "Profile command failed"
        return {"content": [{"type": "text", "text": text}], "isError": res["returncode"] not in (0, 1, 2)}

    if name == "extract_palette":
        img = str(arguments.get("image_path", ""))
        args = [img, "--json"]
        if arguments.get("clusters"):
            args.extend(["--clusters", str(arguments["clusters"])])
        res = run_local_tool("extract-palette.py", args)
        text = res["stdout"] or res["stderr"] or "Palette extraction failed"
        return {"content": [{"type": "text", "text": text}], "isError": res["returncode"] != 0}

    if name == "list_skills_and_commands":
        payload = {
            "skills": sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()),
            "styles": sorted(p.name for p in STYLES_DIR.iterdir() if p.is_dir() and (p / "STYLE.md").is_file()),
            "patterns": sorted(p.name for p in PATTERNS_DIR.iterdir() if p.is_dir() and (p / "PATTERN.md").is_file()),
            "commands": sorted(f"/{p.stem}" for p in COMMANDS_DIR.glob("*.md")),
        }
        return {"content": [{"type": "text", "text": json.dumps(payload, indent=2)}], "isError": False}

    if name == "load_skill":
        kind = str(arguments.get("kind", "skill"))
        item = str(arguments.get("name", "")).lstrip("/")
        ref = arguments.get("reference")

        target_file: Optional[Path] = None
        if kind == "skill":
            if ref:
                target_file = safe_resolve_under(SKILLS_DIR, f"{item}/references/{ref}")
            else:
                target_file = safe_resolve_under(SKILLS_DIR, f"{item}/SKILL.md")
        elif kind == "style":
            target_file = safe_resolve_under(STYLES_DIR, f"{item}/STYLE.md")
        elif kind == "pattern":
            target_file = safe_resolve_under(PATTERNS_DIR, f"{item}/PATTERN.md")
        elif kind == "command":
            target_file = safe_resolve_under(COMMANDS_DIR, f"{item}.md")

        if target_file is None:
            return {
                "content": [{"type": "text", "text": f"Resource not found: kind={kind!r}, name={item!r}, reference={ref!r}"}],
                "isError": True,
            }
        return {"content": [{"type": "text", "text": target_file.read_text(encoding="utf-8")}], "isError": False}

    return {"content": [{"type": "text", "text": f"Unknown tool: {name}"}], "isError": True}


def list_prompts() -> List[Dict[str, Any]]:
    prompts: List[Dict[str, Any]] = []
    for md in sorted(COMMANDS_DIR.glob("*.md")):
        desc = f"Run /{md.stem} workflow"
        for line in md.read_text(encoding="utf-8").splitlines():
            if line.startswith("description:"):
                desc = line.split(":", 1)[1].strip().strip('"')
                break
        prompts.append(
            {
                "name": md.stem,
                "description": desc,
                "arguments": [
                    {"name": "request", "description": "Optional user request details", "required": False}
                ],
            }
        )
    return prompts


def get_prompt(name: str, arguments: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
    target = safe_resolve_under(COMMANDS_DIR, f"{name}.md")
    if target is None:
        return None
    body = target.read_text(encoding="utf-8")
    extra = (arguments or {}).get("request")
    if extra:
        body = f"{body}\n\nUser request: {extra}"
    return {
        "description": f"/{name} workflow instructions",
        "messages": [{"role": "user", "content": {"type": "text", "text": body}}],
    }


def list_resources() -> List[Dict[str, Any]]:
    resources: List[Dict[str, Any]] = []
    for p in sorted(SKILLS_DIR.iterdir()):
        if p.is_dir() and (p / "SKILL.md").is_file():
            resources.append(
                {
                    "uri": f"design-skills://skills/{p.name}",
                    "name": f"skill:{p.name}",
                    "mimeType": "text/markdown",
                }
            )
    return resources


def read_resource(uri: str) -> Optional[str]:
    prefix = "design-skills://skills/"
    if uri.startswith(prefix):
        skill_name = uri[len(prefix) :]
        target = safe_resolve_under(SKILLS_DIR, f"{skill_name}/SKILL.md")
        if target:
            return target.read_text(encoding="utf-8")
    return None


def dispatch(request: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    req_id = request.get("id")
    method = request.get("method", "")
    params = request.get("params") or {}

    # Notifications have no id and require no response
    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {
                    "tools": {"listChanged": False},
                    "prompts": {"listChanged": False},
                    "resources": {"subscribe": False, "listChanged": False},
                },
                "serverInfo": SERVER_INFO,
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": get_tools_schema()}}

    if method == "tools/call":
        res = handle_tool_call(str(params.get("name", "")), params.get("arguments") or {})
        return {"jsonrpc": "2.0", "id": req_id, "result": res}

    if method == "prompts/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"prompts": list_prompts()}}

    if method == "prompts/get":
        prompt_res = get_prompt(str(params.get("name", "")), params.get("arguments"))
        if prompt_res is None:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": f"Unknown prompt: {params.get('name')}"},
            }
        return {"jsonrpc": "2.0", "id": req_id, "result": prompt_res}

    if method == "resources/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"resources": list_resources()}}

    if method == "resources/read":
        uri = str(params.get("uri", ""))
        text = read_resource(uri)
        if text is None:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": f"Resource not found: {uri}"},
            }
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": text}]},
        }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def main() -> int:
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            sys.stdout.write(json.dumps(err_resp) + "\n")
            sys.stdout.flush()
            continue

        if not isinstance(req, dict):
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Invalid Request: JSON-RPC payload must be an object"},
            }
            sys.stdout.write(json.dumps(err_resp) + "\n")
            sys.stdout.flush()
            continue

        resp = dispatch(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
