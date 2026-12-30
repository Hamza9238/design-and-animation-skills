# Universal MCP Server (`mcp/server.py`)

A zero-dependency Python 3 Model Context Protocol (MCP) stdio server that brings `premium-frontend-design-skills` to **every MCP-capable code editor**—including VS Code, Cursor, Windsurf, Claude Code, Antigravity, Gemini CLI, Zed, JetBrains, OpenCode, Cline, Roo Code, and Neovim (`mcphub.nvim`).

## Exposed MCP Capabilities

- **Tools**:
  - `check_contrast` — Exact WCAG 2.2 luminance/contrast ratios + hue-preserving HEX fix
  - `inspect_frontend` — Framework, CSS, animation library, `.design/` profile, and protected backend file audit
  - `manage_design_profile` — Read or create `.design/profile.json` + `.design/tokens.css` (strictly enforces `approve_overwrite: true` before replacing an existing profile)
  - `extract_palette` — Local offline screenshot-to-palette extraction (`>= 3` WCAG-checked options; requires `pillow` + `numpy`)
  - `list_skills_and_commands` — Lists all 15 skills, 10 style presets, 9 UI patterns, and 10 slash commands
  - `load_skill` — Progressive-disclosure loader for any `SKILL.md`, `references/*.md`, `STYLE.md`, `PATTERN.md`, or command file
- **Prompts**: All 10 quick commands (`/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, `/profile`)
- **Resources**: `design-skills://skills/<skill-name>` Markdown resources

## Quick Configuration Snippet

Replace `/ABSOLUTE/PATH/TO/design-and-animation-skills` with your local clone path (or run `python tools/install-editor.py --editor <editor> --target <project> --with-mcp` to generate it automatically):

```json
{
  "mcpServers": {
    "premium-frontend-design-tools": {
      "command": "python",
      "args": ["/ABSOLUTE/PATH/TO/design-and-animation-skills/mcp/server.py"]
    }
  }
}
```
