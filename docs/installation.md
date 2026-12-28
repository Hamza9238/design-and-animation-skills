# Installation & Cross-Editor Compatibility

`premium-frontend-design-skills` follows the open **Agent Skills specification** (`agentskills.io`). Every folder inside `skills/` is an independently installable, framework-independent skill containing a validated `SKILL.md` and optional `references/` directory.

## Clone the Repository

```bash
git clone https://github.com/Hamza9238/design-and-animation-skills.git
cd design-and-animation-skills
```

Optional Python helper dependencies (for `tools/extract-palette.py` and `tools/validate-project.py`):

```bash
pip install pillow numpy pyyaml pytest
```

*(Note: `tools/check-contrast.py` and `tools/inspect-frontend.py` require **zero** third-party packages—Python 3.10+ standard library only.)*

---

## Installing Across AI Coding Environments

### 1. Claude Code
- **Project-scoped (recommended)**: Copy the desired skill folders (or all of `skills/`) into `.claude/skills/`:
  ```bash
  cp -r skills/* /path/to/your-project/.claude/skills/
  ```
- **User-global**: Copy into `~/.claude/skills/`.
- **Single skill reuse** (e.g., color intelligence only):
  ```bash
  cp -r skills/color-intelligence /path/to/your-project/.claude/skills/
  ```

### 2. Cursor
- Copy `skills/*` into `.cursor/skills/` inside your target repository (or `~/.cursor/skills/` globally).
- Optionally copy `AGENTS.md` to your project root or reference it in `.cursor/rules/` so the Frontend-Only rule and orchestrator routing trigger automatically.

### 3. Windsurf
- Copy `skills/*` into `.windsurf/skills/` (project) or `~/.codeium/windsurf/skills/` (global).
- Include `AGENTS.md` at project root for workspace-wide rules.

### 4. OpenAI Codex
- Codex natively discovers `AGENTS.md` at the repository root and Agent Skills under `.agents/skills/` (project) or `~/.agents/skills/` (global):
  ```bash
  mkdir -p /path/to/your-project/.agents/skills
  cp -r skills/* /path/to/your-project/.agents/skills/
  ```

### 5. VS Code Agent Integrations (GitHub Copilot / Agent Mode)
- Copy `skills/*` into `.github/skills/` or `.agents/skills/` inside your project workspace.
- Optionally link `AGENTS.md` from `.github/copilot-instructions.md` so Copilot enforces Frontend-Only preservation automatically.

### 6. Antigravity & Other Agent Skills-Compatible Tools
- Copy `skills/*` into `.agent/skills/` (project) or your tool's configured Agent Skills directory, and place `AGENTS.md` at the workspace root.

## Installing Helper Tools in a Target Project

To let your agent run contrast checks, offline screenshot extraction, and frontend/backend boundary audits inside another project, copy the `tools/` directory alongside the skills (or invoke them by absolute path):

```bash
python /path/to/design-and-animation-skills/tools/inspect-frontend.py --path .
python /path/to/design-and-animation-skills/tools/check-contrast.py --css src/styles/tokens.css
python /path/to/design-and-animation-skills/tools/extract-palette.py reference.png
```
