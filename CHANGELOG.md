# Changelog

All notable changes to `premium-frontend-design-skills` are documented in this file following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and Semantic Versioning.

## [1.2.0] - 2026-12-30

### Added
- **Multi-Editor Native Plugin Packaging**:
  - **Antigravity Plugin**: `plugin.json`, `assets/logo.svg`, and `rules/AGENTS.md`.
  - **Claude Code Plugin & Marketplace**: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.mcp.json`, and 10 native slash commands under `commands/`.
  - **Cursor Plugin**: `.cursor-plugin/plugin.json` + `editors/cursor/rules/frontend-design-orchestrator.mdc`.
  - **Gemini CLI Extension**: `gemini-extension.json` + `GEMINI.md`.
  - **npm / `npx` CLI Package**: `package.json` + zero-dependency `bin/install.mjs`.
- **Real VS Code / OpenVSX Extension (`extensions/vscode/`)**:
  - Complete `package.json`, zero-dependency `extension.js`, `README.md`, crisp `icon.png`, and pure-Python OPC `.vsix` builder (`extensions/vscode/scripts/build-vsix.py`).
  - Command Palette wizards for Workspace Setup, Quick Prompts, Frontend/Backend Boundary Inspection, WCAG 2.2 Contrast Checking, and Safe `.design/` Profile creation, plus native GitHub Copilot `languageModelTools`.
- **Adapters for All Code Editors (`editors/`)**:
  - Native rules/configs for Cursor, Windsurf, VS Code Copilot, Cline, Roo Code, JetBrains (Junie & AI Assistant), Zed, OpenCode, and Neovim (`avante.nvim` / `codecompanion.nvim`).
- **Universal Stdio MCP Server (`mcp/server.py`)**:
  - Zero-dependency Python JSON-RPC 2.0 MCP server exposing `check_contrast`, `inspect_frontend`, `manage_design_profile`, `extract_palette`, `list_skills_and_commands`, `load_skill`, all 10 quick-command prompts, and 15 skill resources to every MCP-compatible editor.
- **Universal Installer & Verification**:
  - Added `tools/install-editor.py`, `bin/install.mjs`, `install.sh`, and `install.ps1` supporting 13 editors (`project` & `global` scopes, `--with-mcp`, `--dry-run`).
  - Added `docs/plugins-and-extensions.md`, upgraded `tools/validate-project.py` to validate all 8 JSON manifests + 10 commands + extra Python modules, and added 3 new `pytest` tests verifying the installer, live MCP server stdio protocol, and `.vsix` builder.

## [1.1.0] - 2026-12-29

### Added
- **Beginner-Friendly UX & Ease of Use**:
  - Upgraded `frontend-design-orchestrator` into a single natural-language entry point supporting all **6 natural working modes** (*Create new website*, *Redesign existing website*, *Add or improve animations*, *Screenshot to design*, *Explore visual styles*, *Audit and polish*).
  - Added **Project Design Profile System (`.design/`)**: `skills/frontend-design-orchestrator/references/design-profile.md`, `tools/design-profile.py` (with strict overwrite protection requiring `--approve-overwrite`), automatic `.design/` detection inside `tools/inspect-frontend.py`, and `examples/design-profiles/sample-profile.json`.
  - Added **Design Proposal & Smart Approval Protocol** (`references/proposal-and-approval.md`): concise 6-point proposal before major redesigns while skipping unnecessary ceremony for small explicit tweaks.
  - Added **Discoverable Quick Commands** (`references/quick-commands.md` and `docs/commands.md`): `/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, `/profile`, always paired with natural language.
  - Added **Beginner Documentation Suite**: `docs/quick-start.md`, `docs/commands.md`, and `docs/troubleshooting.md`.
  - Added **Eval 11** (`eval-11-beginner-ux-and-design-profile.md`) and expanded `pytest` tests verifying `.design/` persistence, overwrite protection, contrast checks on exported tokens, and `inspect-frontend.py` profile detection.
- **Visual-First Selection & Default-ON Preservation**:
  - Updated `design-discovery`, `color-intelligence`, `animation-director`, `frontend-preservation`, `frontend-visual-qa`, `AGENTS.md`, `README.md`, and `docs/usage.md` to prioritize visual previews, feel-based motion selection, `"Surprise me"` delegation, plain-English QA fix summaries, and default-ON Frontend Preservation Mode.

## [1.0.0] - 2026-12-28

### Added
- **Core Orchestration & Safety**:
  - `frontend-design-orchestrator` with progressive-disclosure workflows and 21-project-type routing matrix.
  - `frontend-preservation` enforcing non-negotiable frontend-only boundaries and `git`-backed verification reports.
  - Cross-editor entry point `AGENTS.md` and MIT `LICENSE` with third-party attribution notices.
- **Discovery, Creative Direction & Anti-Slop**:
  - `design-discovery` with repo-first technical inference and mandatory color + animation preference prompts.
  - `creative-direction` 10-step visual concept workflow and Design Brief template.
  - `anti-ai-slop` 14-cliché detector and Impeccable-inspired refinement command passes (`critique`, `audit`, `distill`, `typeset`, `layout`, `harden`, `adapt`, `animate`, `polish`, `overdrive`).
- **Color Intelligence & Screenshot Analysis**:
  - `color-intelligence` generating `>= 3` coordinated palettes, visual UI previews, WCAG 2.2 checks, and W3C DTCG semantic tokens (`color-theory`, `palette-generation`, `semantic-color-tokens`, `contrast-rules`).
  - `screenshot-to-design-system` local image inspection with explicit A/B/C scope control.
- **Universal UI, Website & Application Skills**:
  - `premium-ui-design` (layout, typography, spacing, hierarchy, composition, 8-state components).
  - `website-design` (marketing, SaaS, AI, ecommerce, portfolios, agencies, corporate, docs).
  - `application-ui-design` (dashboards, enterprise, healthcare, finance, education, booking, marketplaces, auth/onboarding, mobile-first apps).
- **Motion Engine, Performance & Accessibility**:
  - `animation-director` with all 8 animation styles, intensity calibration, Stage A Motion Plan, and Stage B minimal library selection.
  - `advanced-web-animation` references for Motion.dev, GSAP, ScrollTrigger, SVG, Lottie, View Transitions, and opt-in WebGL.
  - `animation-performance` and `accessible-motion` (tiered `prefers-reduced-motion` and `prefers-reduced-transparency`).
- **Visual QA, Presets, Patterns, Tools, Evals, Examples & Docs**:
  - `frontend-visual-qa` iterative real-browser QA loop across `360px`–`1440px` viewports with 10 hard pass/fail gates.
  - 10 style presets in `styles/` (including strictly opt-in `hand-drawn` and `immersive`) and 9 UI blueprints in `patterns/`.
  - 4 Python CLI utilities (`check-contrast.py`, `extract-palette.py`, `inspect-frontend.py`, `validate-project.py`) plus `pytest` test suite.
  - 10 evaluation scenarios in `evals/`, worked examples in `examples/`, full upstream attribution in `SOURCES.md`, and 5 guides in `docs/`.
