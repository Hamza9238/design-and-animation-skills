# Installation & Cross-Editor Setup

`premium-frontend-design-skills` installs as a **native plugin**, a **VS Code / OpenVSX extension (`.vsix`)**, a **universal MCP server**, or **standalone Agent Skills** (`agentskills.io`) across every major code editor.

*(For the complete 13-editor packaging matrix, MCP setup, and `.vsix` build steps, see [plugins-and-extensions.md](plugins-and-extensions.md).)*

## 1. Clone Once

```bash
git clone https://github.com/Hamza9238/design-and-animation-skills.git
cd design-and-animation-skills
```

Optional Python extras (only needed for offline screenshot clustering `extract-palette.py` and repo validation `validate-project.py` — `check-contrast.py`, `inspect-frontend.py`, `design-profile.py`, `install-editor.py`, `build-vsix.py`, and `mcp/server.py` all use Python 3 standard library only):

```bash
pip install pillow numpy pyyaml pytest
```

---

## 2. Fastest Install: Universal One-Command Installer

Run from inside this repo, pointing `--target` at any project you want to equip:

```bash
# Auto-detect editors in your project
python tools/install-editor.py --editor auto --target /path/to/your-project

# Or pick a specific editor (+ optional local MCP server setup)
python tools/install-editor.py --editor vscode --target /path/to/your-project --with-mcp
python tools/install-editor.py --editor cursor --target /path/to/your-project --with-mcp
python tools/install-editor.py --editor windsurf --target /path/to/your-project
python tools/install-editor.py --editor claude-code --target /path/to/your-project --with-mcp
python tools/install-editor.py --editor jetbrains --target /path/to/your-project
python tools/install-editor.py --editor zed --target /path/to/your-project
python tools/install-editor.py --editor cline --target /path/to/your-project
python tools/install-editor.py --editor roo-code --target /path/to/your-project
python tools/install-editor.py --editor opencode --target /path/to/your-project
python tools/install-editor.py --editor neovim --target /path/to/your-project

# Or install globally for Antigravity / Claude Code / Cursor / Codex
python tools/install-editor.py --editor antigravity --scope global
```

Convenience wrappers:
- **Windows PowerShell**: `.\install.ps1 --editor auto --target C:\path\to\project`
- **macOS / Linux**: `./install.sh --editor auto --target /path/to/project`
- **Node.js (`npx`)**: `npx github:Hamza9238/design-and-animation-skills --editor auto --target .`
- **Vercel Skills CLI**: `npx skills add Hamza9238/design-and-animation-skills`

---

## 3. Native Editor Plugin & Extension Installs

- **Claude Code Marketplace Plugin**:
  ```bash
  /plugin marketplace add Hamza9238/design-and-animation-skills
  /plugin install premium-frontend-design
  # Or test locally: claude --plugin-dir /path/to/design-and-animation-skills
  ```
- **VS Code / Cursor / Windsurf / Antigravity / VSCodium Extension (`.vsix`)**:
  ```bash
  python extensions/vscode/scripts/build-vsix.py
  code --install-extension dist/premium-frontend-design-skills-1.3.0.vsix
  ```
- **Gemini CLI Extension**:
  ```bash
  gemini extensions install https://github.com/Hamza9238/design-and-animation-skills
  ```
- **Single-Skill Reuse** (copy only one skill folder, e.g. `color-intelligence`):
  ```bash
  cp -r skills/color-intelligence /path/to/your-project/.claude/skills/
  ```

Next: read the [2-Minute Quick Start](quick-start.md) or [Command Reference](commands.md).
