# Plugins & Code Editor Extensions (All Editors)

`premium-frontend-design-skills` is packaged natively as **a plugin, a VS Code / OpenVSX extension, a zero-dependency MCP server, and a universal one-command installer** so it works seamlessly across every major code editor and AI coding agent.

## Editor Support Matrix

| Editor / Agent | Native Packaging Included | Fastest Install Method |
| --- | --- | --- |
| **VS Code + GitHub Copilot** | `extensions/vscode/` (`.vsix` + `languageModelTools`) + `.github/skills/` + `.github/copilot-instructions.md` + MCP | Build `.vsix` (`python extensions/vscode/scripts/build-vsix.py`) or `python tools/install-editor.py --editor vscode --target <project> --with-mcp` |
| **Claude Code** | `.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json` + `commands/*.md` + `skills/` + `.mcp.json` | `/plugin marketplace add Hamza9238/design-and-animation-skills` → `/plugin install premium-frontend-design` (or `claude --plugin-dir .`) |
| **Cursor** | `.cursor-plugin/plugin.json` + `editors/cursor/rules/*.mdc` + `skills/` + `commands/` + `.vsix` + MCP | `python tools/install-editor.py --editor cursor --target <project> --with-mcp` or install `.vsix` |
| **Windsurf** | `editors/windsurf/rules/` + `skills/` + `.vsix` | `python tools/install-editor.py --editor windsurf --target <project>` or install `.vsix` |
| **Antigravity** | `plugin.json` + `assets/logo.svg` + `rules/AGENTS.md` + `skills/` + `.vsix` | `python tools/install-editor.py --editor antigravity --scope global` (or project scope) |
| **OpenAI Codex** | `AGENTS.md` + `.agents/skills/` (`agentskills.io`) | `npx skills add Hamza9238/design-and-animation-skills` or `python tools/install-editor.py --editor codex --target <project>` |
| **Gemini CLI** | `gemini-extension.json` + `GEMINI.md` + `skills/` + MCP | `gemini extensions install https://github.com/Hamza9238/design-and-animation-skills` or `--editor gemini-cli` |
| **JetBrains IDEs** *(IntelliJ, WebStorm, PyCharm, Rider)* | `editors/jetbrains/junie-guidelines.md` + `ai-assistant-rule.md` + `.agents/skills/` + MCP | `python tools/install-editor.py --editor jetbrains --target <project>` |
| **Cline & Roo Code** | `editors/cline/` (`.clinerules/`) & `editors/roo-code/` (`.roo/rules/`) + `.agents/skills/` + MCP | `--editor cline` or `--editor roo-code` |
| **Zed Editor** | `AGENTS.md` + `editors/zed/rules.md` (`.rules`) + `.agents/skills/` + MCP | `python tools/install-editor.py --editor zed --target <project>` |
| **OpenCode** | `editors/opencode/opencode.jsonc` + `AGENTS.md` + MCP | `python tools/install-editor.py --editor opencode --target <project>` |
| **Neovim** *(Avante / CodeCompanion / MCPHub)* | `editors/neovim/avante-codecompanion.lua` + MCP | `python tools/install-editor.py --editor neovim --target <project>` |
| **VSCodium, Trae, Kiro, Codespaces** | Standard OpenVSX-compatible `.vsix` extension | `python extensions/vscode/scripts/build-vsix.py` → Install from VSIX |

---

## Option 1: One-Command Universal Installer (All Editors)

Works on **Windows, macOS, and Linux** using Python 3 stdlib (or Node.js via `bin/install.mjs`):

```bash
# Auto-detect editors in your project and install safely
python tools/install-editor.py --editor auto --target /path/to/your-project

# Install for a specific editor + configure local MCP tools automatically
python tools/install-editor.py --editor cursor --target /path/to/your-project --with-mcp
python tools/install-editor.py --editor vscode --target /path/to/your-project --with-mcp
python tools/install-editor.py --editor jetbrains --target /path/to/your-project

# Install adapters for ALL supported editors at once (preview first with --dry-run)
python tools/install-editor.py --editor all --target /path/to/your-project --dry-run
python tools/install-editor.py --editor all --target /path/to/your-project

# Global user-level plugin install (Antigravity, Claude Code, Cursor, Windsurf, Codex)
python tools/install-editor.py --editor antigravity --scope global
python tools/install-editor.py --editor claude-code --scope global
```

Platform wrappers & `npx` shortcuts:
```bash
# macOS / Linux
./install.sh --editor cursor --target /path/to/your-project --with-mcp

# Windows PowerShell
.\install.ps1 --editor vscode --target C:\path\to\your-project --with-mcp

# Node.js / npx (zero-dependency CLI)
npx github:Hamza9238/design-and-animation-skills --editor auto --target .

# Vercel Agent Skills CLI (skills.sh / agentskills.io)
npx skills add Hamza9238/design-and-animation-skills
```

---

## Option 2: Install as a Real VS Code / OpenVSX Extension (`.vsix`)

Build the `.vsix` locally with pure Python (**no Node or `vsce` required**):

```bash
python extensions/vscode/scripts/build-vsix.py
```

Install the generated `dist/premium-frontend-design-skills-1.2.0.vsix`:

```bash
code --install-extension dist/premium-frontend-design-skills-1.3.0.vsix
cursor --install-extension dist/premium-frontend-design-skills-1.3.0.vsix
windsurf --install-extension dist/premium-frontend-design-skills-1.3.0.vsix
```

Inside the editor, click the **Design Skills** icon in the Activity Bar to open the **Design Skills Studio** sidebar (or press `Ctrl+Shift+P` / `Cmd+Shift+P` and run):
- `Design Skills: Open Visual Studio Panel`
- `Design Skills: Setup Workspace for Editor(s)`
- `Design Skills: Launch Quick Command Prompt`
- `Design Skills: Inspect Frontend & Backend Boundaries`
- `Design Skills: Check Color Contrast (WCAG 2.2)`
- `Design Skills: View or Create .design Profile`

### Option 2B: Launch the Standalone Visual Studio Web UI (For Any Editor)

For JetBrains, Zed, Neovim, Claude Code CLI, Codex, or browser-first workflows, launch the full 6-tab Studio UI locally with zero dependencies:

```bash
python tools/launch-studio.py --path /path/to/your-project
```

See [studio/README.md](../studio/README.md) and [extensions/vscode/README.md](../extensions/vscode/README.md) for details.

---

## Option 3: Connect the Universal MCP Server (`mcp/server.py`)

Any editor supporting the Model Context Protocol (MCP) can run `python /path/to/design-and-animation-skills/mcp/server.py` directly over stdio (zero external packages) to unlock live `check_contrast`, `inspect_frontend`, `manage_design_profile`, `extract_palette`, `list_skills_and_commands`, `load_skill`, and all 10 quick-command prompts. See [mcp/README.md](../mcp/README.md).
