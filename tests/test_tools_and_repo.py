"""Automated verification suite for premium-frontend-design-skills tools and repository integrity."""

from __future__ import annotations

import json
import subprocess
import sys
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
    assert payload["stats"]["tools"] == 4
    assert payload["stats"]["evals"] >= 10
    assert payload["stats"]["docs"] == 5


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
