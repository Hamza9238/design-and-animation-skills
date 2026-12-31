# Premium Frontend Design & Motion Intelligence — VS Code / OpenVSX Extension

Works across **VS Code**, **GitHub Copilot Agent Mode**, **Cursor**, **Windsurf**, **Antigravity**, **VSCodium**, **Trae**, **Kiro**, and **GitHub Codespaces**.

## Interactive UI & Features Included

- **Activity Bar Studio Sidebar (`Design Skills Studio`)** + **Full-Tab Visual Panel** (`Design Skills: Open Visual Studio Panel`):
  - **Live Workspace Safety Card**: Shows detected frontend count, protected backend file count, `.design/` profile status, and **Frontend Preservation: ON** badge with one-click **Setup Editor** and **Inspect Report**.
  - **Quick Prompt Builder**: Click any of the 6 working modes, pick a visual direction and animation feel (or click **Surprise Me**), and send directly to AI chat (with automatic clipboard fallback).
  - **Live Palette & WCAG 2.2 Contrast Card**: Pick a color, see live CTA and card contrast ratios, click **Auto-Fix** for hue-preserving AA contrast, **Copy CSS**, or **Save `.design`** (with modal overwrite protection!).
- **Command Palette Actions**:
  - `Design Skills: Open Visual Studio Panel`
  - `Design Skills: Setup Workspace for Editor(s)`
  - `Design Skills: Launch Quick Command Prompt`
  - `Design Skills: Inspect Frontend & Backend Boundaries`
  - `Design Skills: Check Color Contrast (WCAG 2.2)`
  - `Design Skills: View or Create .design Profile`
- **GitHub Copilot Agent Tools**: Registers `designSkills_checkContrast`, `designSkills_inspectFrontend`, and `designSkills_getDesignProfile` via VS Code's `languageModelTools` API.

## Build & Install Locally (No Node Required!)

```bash
python extensions/vscode/scripts/build-vsix.py
```

Then install it in your editor:

```bash
code --install-extension dist/premium-frontend-design-skills-1.3.0.vsix
cursor --install-extension dist/premium-frontend-design-skills-1.3.0.vsix
windsurf --install-extension dist/premium-frontend-design-skills-1.3.0.vsix
```

Or open the Extensions sidebar (`Ctrl+Shift+X` / `Cmd+Shift+X`) → `...` menu → **Install from VSIX...**.
