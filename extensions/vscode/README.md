# Premium Frontend Design & Motion Intelligence — VS Code / OpenVSX Extension

Works across **VS Code**, **GitHub Copilot Agent Mode**, **Cursor**, **Windsurf**, **Antigravity**, **VSCodium**, **Trae**, **Kiro**, and **GitHub Codespaces**.

## Features Included

- **One-Click Workspace Setup** (`Design Skills: Setup Workspace for Editor(s)`): Installs the 15 Agent Skills, 10 quick commands, and native rules for VS Code Copilot (`.github/skills` + `.github/copilot-instructions.md`), Cursor (`.cursor/skills` + `.cursor/rules/*.mdc`), Windsurf, Claude Code, Codex, Cline, Roo Code, JetBrains, Zed, or All Editors.
- **Quick Command Launcher** (`Design Skills: Launch Quick Command Prompt`): Fast Command Palette menu for `/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, and `/profile`.
- **Frontend & Backend Boundary Inspector** (`Design Skills: Inspect Frontend & Backend Boundaries`): Detects framework, CSS stack, installed animation libraries, saved `.design/` profile, and lists all protected backend files—zero Python required.
- **Built-In WCAG 2.2 Contrast Checker** (`Design Skills: Check Color Contrast`): Exact contrast ratio computation + nearest hue-preserving passing HEX suggestion.
- **Safe `.design/` Profile Wizard** (`Design Skills: View or Create .design Profile`): Creates or inspects `.design/profile.json` with explicit confirmation before overwriting any existing profile.
- **GitHub Copilot Agent Tools**: Registers `designSkills_checkContrast`, `designSkills_inspectFrontend`, and `designSkills_getDesignProfile` via VS Code's `languageModelTools` API.

## Build & Install Locally (No Node Required!)

Build a standard `.vsix` package with Python 3:

```bash
python extensions/vscode/scripts/build-vsix.py
```

Then install it in your editor:

```bash
# VS Code
code --install-extension dist/premium-frontend-design-skills-1.2.0.vsix

# Cursor
cursor --install-extension dist/premium-frontend-design-skills-1.2.0.vsix

# Windsurf
windsurf --install-extension dist/premium-frontend-design-skills-1.2.0.vsix
```

Or open the Extensions sidebar (`Ctrl+Shift+X` / `Cmd+Shift+X`) → `...` menu → **Install from VSIX...**.
