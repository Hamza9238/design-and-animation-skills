# Design Skills Studio UI (`studio/`)

A zero-dependency, responsive, accessible visual workbench usable alongside **any** code editor (VS Code, Cursor, Windsurf, Claude Code, Antigravity, JetBrains, Zed, Codex, Gemini CLI, OpenCode, Cline, Roo Code, or Neovim).

## Launch Locally Connected to Your Project

```bash
python tools/launch-studio.py --path /path/to/your-project
```

This starts a strictly localhost-only (`127.0.0.1`) zero-dependency Python server and opens the Studio in your browser, connecting live workspace inspection (`/api/inspect`) and safe `.design/profile.json` management (`/api/profile` with explicit HTTP `409` overwrite confirmation).

## Offline Static Mode

You can also open `studio/index.html` directly in any browser without running a server:
- **Prompt Builder** (all 6 modes, 21 project types, 10 styles, 8 animation feels, `"Surprise me"`)
- **Palette & WCAG 2.2 Contrast Studio** (live 3-option visual UI previews + hue-preserving Auto-Fix)
- **Offline Screenshot-to-Palette Lab** (100% browser-local canvas extraction + A/B/C scope)
- **Interactive Animation Feel Playground** (feel all 8 motion styles + live reduced-motion simulation)
- **13-Editor Setup Hub** (1-line install commands for every code editor)
