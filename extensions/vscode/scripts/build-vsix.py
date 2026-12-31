#!/usr/bin/env python3
"""Pure-Python VS Code / OpenVSX (.vsix) extension packager.

Bundles the repository's skills/, commands/, styles/, patterns/, editors/, and
AGENTS.md alongside extensions/vscode/ into a standards-compliant Open
Packaging Conventions (.vsix) archive installable in VS Code, Cursor, Windsurf,
Antigravity, VSCodium, Trae, and Kiro—with zero Node or vsce dependency!

Usage:
  python extensions/vscode/scripts/build-vsix.py
  python extensions/vscode/scripts/build-vsix.py --out path/to/output.vsix
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import zipfile
from pathlib import Path
from typing import List, Optional
from xml.sax.saxutils import escape


REPO_ROOT = Path(__file__).resolve().parents[3]
EXT_DIR = REPO_ROOT / "extensions" / "vscode"

BUNDLE_ITEMS = [
    "AGENTS.md",
    "skills",
    "commands",
    "styles",
    "patterns",
    "editors",
    "studio",
]

CONTENT_TYPES_XML = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json"/>
  <Default Extension=".js" ContentType="application/javascript"/>
  <Default Extension=".css" ContentType="text/css"/>
  <Default Extension=".html" ContentType="text/html"/>
  <Default Extension=".md" ContentType="text/markdown"/>
  <Default Extension=".mdc" ContentType="text/markdown"/>
  <Default Extension=".lua" ContentType="text/plain"/>
  <Default Extension=".jsonc" ContentType="application/json"/>
  <Default Extension=".png" ContentType="image/png"/>
  <Default Extension=".svg" ContentType="image/svg+xml"/>
  <Default Extension=".txt" ContentType="text/plain"/>
  <Default Extension=".vsixmanifest" ContentType="text/xml"/>
</Types>
"""


def ensure_icon_png(icon_path: Path) -> None:
    """Create a crisp 128x128 PNG extension icon if missing."""
    if icon_path.is_file():
        return
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        # Minimal valid 1x1 emerald PNG fallback if Pillow is unavailable
        import base64

        png_b64 = (
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mMUe37vPwAEywK2"
            "eX6vWQAAAABJRU5ErkJggg=="
        )
        icon_path.write_bytes(base64.b64decode(png_b64))
        return

    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([10, 10, 118, 118], radius=22, fill=(15, 107, 82, 255))
    draw.rounded_rectangle([16, 16, 112, 112], radius=18, outline=(236, 243, 240, 70), width=2)
    draw.arc([34, 42, 110, 118], start=180, end=270, fill=(247, 245, 240, 255), width=8)
    draw.arc([50, 58, 112, 120], start=180, end=270, fill=(110, 231, 183, 255), width=6)
    draw.ellipse([80, 34, 96, 50], fill=(214, 177, 106, 255))
    draw.ellipse([32, 78, 44, 90], fill=(247, 245, 240, 255))
    img.save(icon_path, format="PNG")


def build_vsixmanifest(pkg: dict) -> str:
    publisher = escape(str(pkg["publisher"]))
    name = escape(str(pkg["name"]))
    version = escape(str(pkg["version"]))
    display_name = escape(str(pkg["displayName"]))
    description = escape(str(pkg["description"]))
    categories = escape(",".join(pkg.get("categories", ["Other"])))
    tags = escape(",".join(pkg.get("keywords", [])))
    repo_url = escape(str(pkg.get("repository", {}).get("url", "")))

    return f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}"/>
    <DisplayName>{display_name}</DisplayName>
    <Description xml:space="preserve">{description}</Description>
    <Tags>{tags}</Tags>
    <Categories>{categories}</Categories>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{escape(str(pkg['engines']['vscode']))}"/>
      <Property Id="Microsoft.VisualStudio.Services.Links.Source" Value="{repo_url}"/>
    </Properties>
    <Icon>extension/icon.png</Icon>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code"/>
  </Installation>
  <Dependencies/>
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/icon.png" Addressable="true"/>
  </Assets>
</PackageManifest>
"""


def sync_bundle(bundle_dir: Path) -> None:
    if bundle_dir.exists():
        shutil.rmtree(bundle_dir)
    bundle_dir.mkdir(parents=True, exist_ok=True)
    for rel in BUNDLE_ITEMS:
        src = REPO_ROOT / rel
        dst = bundle_dir / rel
        if src.is_dir():
            shutil.copytree(src, dst)
        elif src.is_file():
            shutil.copy2(src, dst)


def build_vsix(out_path: Optional[Path] = None, sync_only: bool = False) -> Path:
    pkg = json.loads((EXT_DIR / "package.json").read_text(encoding="utf-8"))
    icon_path = EXT_DIR / "icon.png"
    ensure_icon_png(icon_path)

    if sync_only:
        sync_bundle(EXT_DIR / "bundle")
        return EXT_DIR / "bundle"

    if out_path is None:
        dist_dir = REPO_ROOT / "dist"
        dist_dir.mkdir(parents=True, exist_ok=True)
        out_path = dist_dir / f"{pkg['name']}-{pkg['version']}.vsix"
    else:
        out_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", CONTENT_TYPES_XML)
        zf.writestr("extension.vsixmanifest", build_vsixmanifest(pkg))

        # Core extension files
        for fname in ("package.json", "extension.js", "README.md", "icon.png"):
            zf.write(EXT_DIR / fname, f"extension/{fname}")
        media_dir = EXT_DIR / "media"
        if media_dir.is_dir():
            for item in sorted(media_dir.rglob("*")):
                if item.is_file():
                    zf.write(item, f"extension/{item.relative_to(EXT_DIR).as_posix()}")
        zf.write(REPO_ROOT / "LICENSE", "extension/LICENSE")

        # Bundled skills, commands, styles, patterns, editors, AGENTS.md
        for rel in BUNDLE_ITEMS:
            src = REPO_ROOT / rel
            if src.is_file():
                zf.write(src, f"extension/bundle/{rel}")
            elif src.is_dir():
                for item in sorted(src.rglob("*")):
                    if item.is_file() and "__pycache__" not in item.parts:
                        arc = f"extension/bundle/{item.relative_to(REPO_ROOT).as_posix()}"
                        zf.write(item, arc)

    return out_path


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Build VS Code / OpenVSX .vsix extension package.")
    parser.add_argument("--out", type=Path, help="Output .vsix file path (default: dist/<name>-<version>.vsix)")
    parser.add_argument("--sync-only", action="store_true", help="Only sync bundle/ inside extensions/vscode for vsce")
    args = parser.parse_args(argv)

    result = build_vsix(out_path=args.out, sync_only=args.sync_only)
    if args.sync_only:
        print(f"Synced extension bundle to {result}")
    else:
        size_kb = result.stat().st_size / 1024
        print(f"Built VSIX package: {result} ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
