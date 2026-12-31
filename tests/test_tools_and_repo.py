"""Automated verification suite for premium-frontend-design-skills tools and repository integrity."""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import threading
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"


def run_tool(script_name: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(TOOLS_DIR / script_name), *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )


def test_validate_project_passes() -> None:
    proc = run_tool("validate-project.py", "--root", str(REPO_ROOT), "--json")
    assert proc.returncode == 0, f"validate-project.py failed:\n{proc.stdout}\n{proc.stderr}"
    payload = json.loads(proc.stdout)
    assert payload["valid"] is True
    assert payload["errors"] == []
    assert payload["stats"]["skills"] == 15
    assert payload["stats"]["styles"] == 10
    assert payload["stats"]["patterns"] == 9
    assert payload["stats"]["tools"] == 7
    assert payload["stats"]["evals"] >= 11
    assert payload["stats"]["docs"] == 9
    assert payload["stats"]["commands"] == 10
    assert payload["stats"]["manifests"] == 8


def test_check_contrast_exact_ratios_and_suggestion(tmp_path: Path) -> None:
    # Black on white must be exact 21.0:1 and pass AAA
    proc = run_tool("check-contrast.py", "--fg", "#000000", "--bg", "#FFFFFF", "--json")
    assert proc.returncode == 0
    data = json.loads(proc.stdout)
    assert data["passed"] is True
    assert data["results"][0]["ratio"] == 21.0
    assert data["results"][0]["aaa_normal"] is True

    # Low-contrast pair (#777777 on #FFFFFF ~ 4.48:1) fails 4.5:1 and yields a passing suggestion
    fail_proc = run_tool("check-contrast.py", "--fg", "#888888", "--bg", "#FFFFFF", "--json")
    assert fail_proc.returncode == 1
    fail_data = json.loads(fail_proc.stdout)
    assert fail_data["passed"] is False
    suggested = fail_data["results"][0]["suggested_fg"]
    assert isinstance(suggested, str) and suggested.startswith("#")

    # Verify suggested color passes 4.5:1
    fixed_proc = run_tool("check-contrast.py", "--fg", suggested, "--bg", "#FFFFFF", "--json")
    assert fixed_proc.returncode == 0
    assert json.loads(fixed_proc.stdout)["results"][0]["ratio"] >= 4.5

    # CSS token file mode
    css_file = tmp_path / "tokens.css"
    css_file.write_text(
        """
        :root {
          --color-primary: #0F6B52;
          --color-primary-foreground: #FFFFFF;
          --color-background: #F7F5F0;
          --color-surface: #FFFFFF;
          --color-text-primary: #141B18;
          --color-text-secondary: #48544E;
          --color-focus: #0F6B52;
          --color-danger: #B91C1C;
        }
        """,
        encoding="utf-8",
    )
    css_proc = run_tool("check-contrast.py", "--css", str(css_file), "--json")
    assert css_proc.returncode == 0, css_proc.stdout
    css_data = json.loads(css_proc.stdout)
    assert css_data["passed"] is True
    assert len(css_data["results"]) >= 6


def test_extract_palette_offline_on_synthetic_ui(tmp_path: Path) -> None:
    # Build a synthetic UI screenshot with warm ivory background, forest green CTA, and charcoal sidebar
    img = Image.new("RGB", (240, 160), color=(247, 245, 240))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, 56, 160], fill=(24, 34, 30))
    draw.rectangle([76, 30, 210, 62], fill=(15, 118, 110))
    draw.rectangle([76, 80, 160, 108], fill=(180, 138, 62))

    img_path = tmp_path / "mock-ui.png"
    img.save(img_path)

    proc = run_tool("extract-palette.py", str(img_path), "--clusters", "6", "--json")
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)

    assert len(report["extracted_clusters"]) >= 3
    assert len(report["palettes"]) == 3
    for pal in report["palettes"]:
        tokens = pal["tokens"]
        for key in (
            "--color-primary",
            "--color-background",
            "--color-surface",
            "--color-text-primary",
            "--color-text-secondary",
            "--color-border",
            "--color-focus",
        ):
            assert key in tokens
            assert tokens[key].startswith("#") and len(tokens[key]) == 7
        assert pal["contrast"]["text_on_bg"] >= 4.5
        assert pal["contrast"]["secondary_text_on_bg"] >= 4.5
        assert pal["contrast"]["button_fg_on_primary"] >= 4.5

    # CSS output format smoke test
    css_proc = run_tool("extract-palette.py", str(img_path), "--format", "css")
    assert css_proc.returncode == 0
    assert ":root {" in css_proc.stdout


def test_inspect_frontend_separates_frontend_and_prohibited_backend(tmp_path: Path) -> None:
    # Create a mock full-stack Next.js + Tailwind + Motion + Prisma repository
    (tmp_path / "package.json").write_text(
        json.dumps(
            {
                "name": "mock-fullstack-app",
                "dependencies": {
                    "next": "15.1.0",
                    "react": "19.0.0",
                    "motion": "12.0.0",
                },
                "devDependencies": {
                    "tailwindcss": "4.0.0",
                },
            }
        ),
        encoding="utf-8",
    )

    files_to_create = [
        "src/components/Navbar.tsx",
        "src/styles/globals.css",
        "src/app/api/users/route.ts",
        "prisma/schema.prisma",
        "prisma/migrations/001_init.sql",
        "server/services/billing.service.ts",
        "middleware.ts",
        ".env.local",
        "Dockerfile",
    ]
    for rel in files_to_create:
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("// mock\n", encoding="utf-8")

    proc = run_tool("inspect-frontend.py", "--path", str(tmp_path), "--json")
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)

    assert "Next.js" in report["frameworks"]
    assert "React" in report["frameworks"]
    assert "Tailwind CSS" in report["styling"]
    assert any(a["package"] == "motion" for a in report["animation_libraries"])

    safe = set(report["safe_frontend_sample"])
    prohibited = set(report["prohibited_backend_files"])

    assert "src/components/Navbar.tsx" in safe
    assert "src/styles/globals.css" in safe

    for forbidden in (
        "src/app/api/users/route.ts",
        "prisma/schema.prisma",
        "prisma/migrations/001_init.sql",
        "server/services/billing.service.ts",
        "middleware.ts",
        ".env.local",
        "Dockerfile",
    ):
        assert forbidden in prohibited, f"Expected {forbidden} to be classified prohibited_backend"
        assert forbidden not in safe

    # Verify .design/ profile detection is reported as False before init
    assert report["design_profile"]["exists"] is False


def test_design_profile_persistence_overwrite_guard_and_inspect(tmp_path: Path) -> None:
    # 1. Show fails cleanly when no .design/ profile exists
    missing = run_tool("design-profile.py", "show", "--path", str(tmp_path), "--json")
    assert missing.returncode == 1
    assert json.loads(missing.stdout)["exists"] is False

    # 2. Init creates .design/profile.json and .design/tokens.css
    init_proc = run_tool(
        "design-profile.py",
        "init",
        "--path",
        str(tmp_path),
        "--name",
        "Botanical Roasters",
        "--direction",
        "editorial",
        "--primary",
        "#0F6B52",
        "--animation",
        "Apple-inspired Fluid Motion",
        "--intensity",
        "subtle",
        "--json",
    )
    assert init_proc.returncode == 0, init_proc.stderr
    init_data = json.loads(init_proc.stdout)
    assert init_data["saved"] is True
    assert (tmp_path / ".design" / "profile.json").is_file()
    assert (tmp_path / ".design" / "tokens.css").is_file()

    # 3. Exported tokens pass WCAG contrast verification
    contrast_proc = run_tool("check-contrast.py", "--css", str(tmp_path / ".design" / "tokens.css"), "--json")
    assert contrast_proc.returncode == 0, contrast_proc.stdout

    # 4. Overwrite guard MUST refuse silent overwrite (exit code 2)
    blocked = run_tool(
        "design-profile.py",
        "init",
        "--path",
        str(tmp_path),
        "--name",
        "Overwritten Accidentally",
        "--direction",
        "brutalist",
        "--json",
    )
    assert blocked.returncode == 2
    blocked_data = json.loads(blocked.stdout)
    assert blocked_data["saved"] is False
    assert blocked_data["requires_approval"] is True

    # Confirm original profile is intact
    show_proc = run_tool("design-profile.py", "show", "--path", str(tmp_path), "--json")
    assert show_proc.returncode == 0
    assert json.loads(show_proc.stdout)["profile"]["projectName"] == "Botanical Roasters"

    # 5. inspect-frontend.py detects the saved .design/ profile automatically
    inspect_proc = run_tool("inspect-frontend.py", "--path", str(tmp_path), "--json")
    assert inspect_proc.returncode == 0
    dp = json.loads(inspect_proc.stdout)["design_profile"]
    assert dp["exists"] is True
    assert dp["projectName"] == "Botanical Roasters"
    assert dp["visualDirection"] == "editorial"

    # 6. Approved overwrite succeeds when --approve-overwrite is explicitly passed
    updated = run_tool(
        "design-profile.py",
        "init",
        "--path",
        str(tmp_path),
        "--name",
        "Botanical Roasters v2",
        "--direction",
        "minimal",
        "--approve-overwrite",
        "--json",
    )
    assert updated.returncode == 0
    assert json.loads(updated.stdout)["profile"]["visualDirection"] == "minimal"


def test_install_editor_supports_all_editors_and_mcp(tmp_path: Path) -> None:
    proj = tmp_path / "sample-project"
    proj.mkdir()
    # Pre-create AGENTS.md to verify non-destructive safety without --force
    existing_agents = proj / "AGENTS.md"
    existing_agents.write_text("# Custom User Agents\n", encoding="utf-8")

    proc = run_tool(
        "install-editor.py",
        "--editor",
        "all",
        "--target",
        str(proj),
        "--with-mcp",
        "--json",
    )
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    assert len(report["editors"]) == 13
    assert str(existing_agents.resolve()) in report["skipped_existing"]
    assert existing_agents.read_text(encoding="utf-8") == "# Custom User Agents\n"

    # Verify key adapter paths for all major editor families
    expected_paths = [
        ".github/skills/frontend-design-orchestrator/SKILL.md",
        ".github/copilot-instructions.md",
        ".vscode/mcp.json",
        ".cursor/skills/frontend-design-orchestrator/SKILL.md",
        ".cursor/rules/frontend-design-orchestrator.mdc",
        ".cursor/commands/design.md",
        ".cursor/mcp.json",
        ".windsurf/skills/frontend-design-orchestrator/SKILL.md",
        ".windsurf/rules/frontend-design-orchestrator.md",
        ".claude/skills/frontend-design-orchestrator/SKILL.md",
        ".claude/commands/polish.md",
        ".mcp.json",
        ".agents/plugins/premium-frontend-design/plugin.json",
        ".agents/skills/color-intelligence/SKILL.md",
        ".gemini/skills/animation-director/SKILL.md",
        ".clinerules/frontend-design-orchestrator.md",
        ".roo/rules/frontend-design-orchestrator.md",
        ".junie/guidelines.md",
        ".aiassistant/rules/frontend-design.md",
        ".rules",
        "opencode.jsonc",
        ".nvim-design-skills.lua",
    ]
    for rel in expected_paths:
        assert (proj / rel).is_file(), f"Missing installed editor file: {rel}"

    # Verify global Antigravity plugin install into temp home directory
    fake_home = tmp_path / "fake-home"
    fake_home.mkdir()
    glob_proc = run_tool(
        "install-editor.py",
        "--editor",
        "antigravity",
        "--scope",
        "global",
        "--home-dir",
        str(fake_home),
        "--json",
    )
    assert glob_proc.returncode == 0, glob_proc.stderr
    ag_plugin = fake_home / ".gemini" / "config" / "plugins" / "premium-frontend-design"
    assert (ag_plugin / "plugin.json").is_file()
    assert (ag_plugin / "assets" / "logo.svg").is_file()
    assert (ag_plugin / "rules" / "AGENTS.md").is_file()
    assert (ag_plugin / "skills" / "frontend-design-orchestrator" / "SKILL.md").is_file()


def test_mcp_server_stdio_jsonrpc_protocol() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "check_contrast", "arguments": {"fg": "#0F6B52", "bg": "#F7F5F0"}},
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "load_skill", "arguments": {"kind": "skill", "name": "design-discovery"}},
        },
        {"jsonrpc": "2.0", "id": 5, "method": "prompts/list"},
        {"jsonrpc": "2.0", "id": 6, "method": "resources/list"},
    ]
    stdin_payload = "\n".join(json.dumps(r) for r in requests) + "\n"
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "mcp" / "server.py")],
        input=stdin_payload,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    responses = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
    by_id = {r["id"]: r for r in responses}

    assert by_id[1]["result"]["serverInfo"]["name"] == "premium-frontend-design-tools"
    tool_names = {t["name"] for t in by_id[2]["result"]["tools"]}
    assert {"check_contrast", "inspect_frontend", "manage_design_profile", "extract_palette", "load_skill"}.issubset(tool_names)

    contrast_json = json.loads(by_id[3]["result"]["content"][0]["text"])
    assert contrast_json["passed"] is True
    assert contrast_json["results"][0]["ratio"] >= 4.5

    assert "# Design Discovery" in by_id[4]["result"]["content"][0]["text"]
    assert len(by_id[5]["result"]["prompts"]) == 10
    assert len(by_id[6]["result"]["resources"]) == 15


def test_vscode_vsix_builder_produces_valid_package(tmp_path: Path) -> None:
    out_vsix = tmp_path / "test-extension.vsix"
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "extensions" / "vscode" / "scripts" / "build-vsix.py"), "--out", str(out_vsix)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert out_vsix.is_file()

    with zipfile.ZipFile(out_vsix, "r") as zf:
        names = set(zf.namelist())
        for req in (
            "[Content_Types].xml",
            "extension.vsixmanifest",
            "extension/package.json",
            "extension/extension.js",
            "extension/README.md",
            "extension/icon.png",
            "extension/media/activity-icon.svg",
            "extension/LICENSE",
            "extension/bundle/AGENTS.md",
            "extension/bundle/skills/frontend-design-orchestrator/SKILL.md",
            "extension/bundle/commands/design.md",
            "extension/bundle/studio/index.html",
        ):
            assert req in names, f"Missing expected entry inside VSIX: {req}"


def test_edge_cases_contrast_profile_palette_and_mcp(tmp_path: Path) -> None:
    # 1. CSS Color 4 space-separated rgb() syntax works in check-contrast.py
    rgb4 = run_tool("check-contrast.py", "--fg", "rgb(15 107 82)", "--bg", "rgb(247 245 240)", "--json")
    assert rgb4.returncode == 0
    assert json.loads(rgb4.stdout)["results"][0]["ratio"] >= 4.5

    # 2. Bright primary (#34D399 and #FACC15) in design-profile.py auto-calibrates WCAG-passing tokens
    for idx, bright_hex in enumerate(("#34D399", "#FACC15")):
        proj = tmp_path / f"bright-{idx}"
        proj.mkdir()
        init_p = run_tool("design-profile.py", "init", "--path", str(proj), "--primary", bright_hex, "--json")
        assert init_p.returncode == 0, init_p.stderr
        css_check = run_tool("check-contrast.py", "--css", str(proj / ".design" / "tokens.css"), "--json")
        assert css_check.returncode == 0, f"Exported CSS failed WCAG for {bright_hex}:\n{css_check.stdout}"

    # Invalid HEX color rejected cleanly
    bad_proj = tmp_path / "bad-hex"
    bad_proj.mkdir()
    bad_p = run_tool("design-profile.py", "init", "--path", str(bad_proj), "--primary", "not-a-color", "--json")
    assert bad_p.returncode == 1

    # 3. Transparent-background logo PNG & solid single-color PNG handled cleanly by extract-palette.py
    trans_img = Image.new("RGBA", (64, 64), color=(0, 0, 0, 0))
    draw = ImageDraw.Draw(trans_img)
    draw.rectangle([16, 16, 48, 48], fill=(15, 107, 82, 255))
    trans_path = tmp_path / "transparent-logo.png"
    trans_img.save(trans_path)
    tp_proc = run_tool("extract-palette.py", str(trans_path), "--json")
    assert tp_proc.returncode == 0, tp_proc.stderr
    assert len(json.loads(tp_proc.stdout)["palettes"]) == 3

    # 4. MCP server guards malformed non-object JSON-RPC and blocks path traversal
    bad_reqs = "\n".join([
        json.dumps([1, 2, 3]),
        json.dumps({
            "jsonrpc": "2.0",
            "id": 99,
            "method": "tools/call",
            "params": {"name": "load_skill", "arguments": {"kind": "skill", "name": "../../LICENSE"}},
        }),
    ]) + "\n"
    mcp_proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "mcp" / "server.py")],
        input=bad_reqs,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert mcp_proc.returncode == 0
    resps = [json.loads(line) for line in mcp_proc.stdout.splitlines() if line.strip()]
    assert resps[0]["error"]["code"] == -32600
    assert resps[1]["result"]["isError"] is True


def test_studio_ui_dom_ids_contrast_and_live_http_api(tmp_path: Path) -> None:
    # 1. Verify every document.getElementById("...") in studio/app.js exists in studio/index.html
    html = (REPO_ROOT / "studio" / "index.html").read_text(encoding="utf-8")
    js = (REPO_ROOT / "studio" / "app.js").read_text(encoding="utf-8")
    html_ids = set(re.findall(r'\bid="([^"]+)"', html))
    # Ignore dynamic IDs created inside JS innerHTML templates
    dynamic_ids = set(re.findall(r'id="([^"]+)"', js))
    js_refs = set(re.findall(r'getElementById\("([^"]+)"\)', js))
    missing_ids = sorted(js_refs - html_ids - dynamic_ids)
    assert missing_ids == [], f"studio/app.js references missing HTML element IDs: {missing_ids}"

    # 2. Verify Studio's own light & dark CSS tokens pass WCAG 2.2 contrast!
    studio_contrast = run_tool("check-contrast.py", "--css", str(REPO_ROOT / "studio" / "styles.css"), "--json")
    assert studio_contrast.returncode == 0, f"studio/styles.css failed WCAG contrast:\n{studio_contrast.stdout}"

    # 3. Spin up launch-studio.py on ephemeral localhost port and test all live endpoints
    spec = importlib.util.spec_from_file_location("launch_studio", str(TOOLS_DIR / "launch-studio.py"))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    # Seed mock backend file inside target folder
    (tmp_path / "prisma").mkdir()
    (tmp_path / "prisma" / "schema.prisma").write_text("// db\n", encoding="utf-8")
    (tmp_path / "index.html").write_text("<h1>Hi</h1>\n", encoding="utf-8")

    server = mod.create_server(tmp_path, host="127.0.0.1", port=0)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{port}"
    try:
        with urllib.request.urlopen(f"{base}/") as r:
            assert r.status == 200
            assert "Design Skills Studio" in r.read().decode("utf-8")

        with urllib.request.urlopen(f"{base}/api/health") as r:
            assert json.loads(r.read().decode("utf-8"))["ok"] is True

        with urllib.request.urlopen(f"{base}/api/inspect") as r:
            ins = json.loads(r.read().decode("utf-8"))
            assert ins["prohibited_backend_count"] >= 1
            assert "prisma/schema.prisma" in ins["prohibited_backend_files"]

        # Create profile -> 200
        req1 = urllib.request.Request(
            f"{base}/api/profile",
            data=json.dumps({"name": "Studio Test", "direction": "editorial", "primary": "#0F6B52"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req1) as r:
            assert r.status == 200
            assert json.loads(r.read().decode("utf-8"))["saved"] is True

        # Second create without approveOverwrite -> MUST return 409 Conflict
        req2 = urllib.request.Request(
            f"{base}/api/profile",
            data=json.dumps({"name": "Overwrite Attempt", "direction": "minimal", "primary": "#16324F"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            urllib.request.urlopen(req2)
            assert False, "Expected HTTP 409 Conflict when overwriting without approval"
        except urllib.error.HTTPError as exc:
            assert exc.code == 409
            assert json.loads(exc.read().decode("utf-8"))["requires_approval"] is True

        # Approved overwrite -> 200
        req3 = urllib.request.Request(
            f"{base}/api/profile",
            data=json.dumps({
                "name": "Approved Update",
                "direction": "minimal",
                "primary": "#16324F",
                "approveOverwrite": True,
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req3) as r:
            assert r.status == 200
            assert json.loads(r.read().decode("utf-8"))["profile"]["visualDirection"] == "minimal"

        # Path traversal attempt must fail with 403 or 404
        try:
            urllib.request.urlopen(f"{base}/../LICENSE")
            assert False, "Expected path traversal to be blocked"
        except urllib.error.HTTPError as exc:
            assert exc.code in (403, 404)
    finally:
        server.shutdown()
        server.server_close()
