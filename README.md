# Premium Frontend Design & Motion Intelligence

An open-source, framework-independent **visual Design Skills Studio UI, VS Code / OpenVSX Activity Bar extension, multi-editor plugin, zero-dependency MCP server, and 15 modular AI Agent Skills** package (plus 10 slash commands, 10 style presets, 9 UI patterns, 7 Python CLI utilities, and 11 evaluations) that turns AI coding agents into a complete frontend design, motion, and visual QA team—**while keeping backend code strictly untouched**.

Built for **everyone**:
- **New to frontend design or animation libraries?** Just say what you want in plain English (*"Build me a beautiful website"*, *"Make my dashboard look premium"*, *"Add Apple-style animations"*, or *"Surprise me"*). You pick from visual previews while the orchestrator handles tokens, layouts, responsive breakpoints, and animation libraries automatically. → Start with the [2-Minute Quick Start](docs/quick-start.md).
- **Experienced frontend developer?** Control exact design systems, `.design/` profiles, W3C DTCG tokens, specific animation engines (`CSS`, `Motion.dev`, `GSAP`, `View Transitions`, opt-in `WebGL`), and individual skills directly. → Jump to [Architecture](docs/architecture.md) or [Skill Selection](docs/skill-selection.md).

---

## Try It in Plain English (One Intelligent Entry Point)

You only ever need to talk to **one entry point** ([frontend-design-orchestrator](skills/frontend-design-orchestrator/SKILL.md)). No skill names or technical terms required:

| Plain-English Prompt | Optional Shortcut | Automatic Working Mode |
| --- | --- | --- |
| *"Build me a beautiful website for my bakery."* | `/design` | **1. Create new website** |
| *"Make my dashboard look premium."* | `/redesign` | **2. Redesign existing website** *(Frontend Preservation ON)* |
| *"Add Apple-style animations."* | `/animate` | **3. Add or improve animations** |
| *"Make this page look like my reference image."* | `/from-screenshot` | **4. Screenshot to design** *(A: colors / B: vibe / C: layout)* |
| *"Show me 3 different looks before we build."* | `/explore-styles` | **5. Explore visual styles** |
| *"Improve the mobile version"* / *"Review and polish my frontend."* | `/responsive` · `/polish` · `/critique` | **6. Audit and polish** |
| *"Use forest green colors"* / *"Surprise me"* | `/palette` | **Color Intelligence** *(rendered visual previews + contrast check)* |
| *"Remember this style for future pages."* | `/profile` | **`.design/` Design Profile** *(reused automatically, never overwritten without approval)* |

See all shortcuts and examples in [docs/commands.md](docs/commands.md).

---

## Designed for Effortless Usability

1. **Visual Selection Instead of Technical Jargon**: Never get quizzed on color harmony math, CSS breakpoints, or GSAP vs Motion.dev—pick from rendered visual palette previews and plain-English motion feels (or say **`"Surprise me"`**).
2. **Progressive Discovery**: Existing repo framework, CSS setup, installed libraries, and `.design/` profiles are inspected automatically (`tools/inspect-frontend.py`) so the agent asks only essential missing questions.
3. **Preview & Smart Approval**: Before major redesigns or full builds, the agent shows a concise 6-point **Design Proposal** (visual direction, palette preview, typography, layout, animation feel, expected frontend files) and asks for approval. Small explicit tweaks skip unnecessary confirmation.
4. **Reusable `.design/` Project Profiles**: Save approved choices in `.design/profile.json` and `.design/tokens.css` so future pages match automatically—enforced with strict overwrite protection (`tools/design-profile.py`).
5. **Frontend Preservation Mode ON by Default**: Backend source code, databases, migrations, API routes, auth/authorization, server actions, `.env*`, and deployment configs are **never** modified. Every existing-project edit finishes with a verified file-change report, and backend blockers are explained honestly instead of edited.
6. **Honest Browser Visual Review**: Whenever browser tooling is available, the agent checks `360px`, `390px`, `768px`, `1024px`, and `1440px` viewports, summarizes meaningful problems & fixes in plain English, and never claims unexecuted browser, WCAG, or 60fps validation.

---

## Why This Project Exists

Left unguided, AI coding agents routinely produce recognizable "AI slop": centered headlines over purple-to-blue radial orbs, three identical shadowed cards with floating icons, monotonous Inter-only typography, unreadable dark-gray muted text, stacked overlapping animation libraries, broken `360px` mobile layouts, invented customer testimonials, and accidental backend edits.

This repository replaces ad-hoc prompting with a structured engineering system using Apple, Linear, Stripe, Framer, and top independent studios as *quality references*—never copying their branding or forcing every website into one template.

---

## Architecture Overview

Built on the open **Agent Skills specification** (`agentskills.io`) with strict **progressive disclosure** (see [docs/architecture.md](docs/architecture.md)):

```text
.
├── README.md                 # Overview, beginner quickstart, plugins & architecture map
├── AGENTS.md / GEMINI.md     # Cross-editor entry rules, Frontend Preservation, and skill map
├── plugin.json               # Antigravity native plugin manifest (+ rules/AGENTS.md & assets/logo.svg)
├── .claude-plugin/           # Claude Code plugin & marketplace manifests
├── .cursor-plugin/           # Cursor native plugin manifest
├── gemini-extension.json     # Gemini CLI native extension manifest
├── package.json / bin/       # npm / npx zero-dependency CLI installer (install.sh / install.ps1)
├── extensions/vscode/        # Real VS Code / OpenVSX extension (Activity Bar Studio UI + .vsix + Copilot tools)
├── studio/                   # Standalone Visual Studio Web UI (Prompt Builder, Palette/Contrast, Screenshot Lab, Motion Playground)
├── mcp/                      # Zero-dependency stdio MCP server (works in every MCP-capable editor)
├── commands/                 # 10 native slash commands (/design, /redesign, /animate, /palette, ...)
├── editors/                  # Native adapters for Cursor, Windsurf, Copilot, Cline, Roo, JetBrains, Zed, OpenCode, Neovim
├── skills/                   # 15 independently reusable Agent Skills (SKILL.md + references/)
├── styles/                   # 10 visual presets (hand-drawn & immersive strictly opt-in)
├── patterns/                 # 9 reusable UI & interaction blueprints
├── tools/                    # 7 Python CLI tools (studio launcher, contrast, palette, inspect, profile, installer, validator)
├── evals/                    # 11 structured evaluation scenarios across 6 categories
├── examples/                 # Design briefs, .design/ profile sample, emerald palettes, motion, good vs bad
├── tests/                    # Automated pytest verification suite
└── docs/                     # Quick Start, Plugins & Extensions, Commands, Troubleshooting, Architecture
```

---

## All 15 Specialized Skills

| Skill | Responsibility |
| --- | --- |
| [frontend-design-orchestrator](skills/frontend-design-orchestrator/SKILL.md) | Single natural-language entry point, 6 working modes, `.design/` profiles, proposals, routing |
| [design-discovery](skills/design-discovery/SKILL.md) | Progressive jargon-free discovery, visual choices, `"Surprise me"` defaults |
| [creative-direction](skills/creative-direction/SKILL.md) | 10-step visual concept workflow, tension moves, domain differentiation, Design Brief |
| [color-intelligence](skills/color-intelligence/SKILL.md) | `>= 3` coordinated palettes, rendered visual previews, WCAG 2.2 contrast, semantic tokens |
| [screenshot-to-design-system](skills/screenshot-to-design-system/SKILL.md) | Local offline image/screenshot extraction with explicit A / B / C scope control |
| [premium-ui-design](skills/premium-ui-design/SKILL.md) | Layout systems, expressive typography, spacing, hierarchy, composition, 8-state components |
| [website-design](skills/website-design/SKILL.md) | Marketing, SaaS, AI, ecommerce, portfolios, agencies, personal, corporate, docs |
| [application-ui-design](skills/application-ui-design/SKILL.md) | Dashboards, enterprise, fintech, healthcare, education, booking, marketplaces, auth, mobile |
| [animation-director](skills/animation-director/SKILL.md) | 8 feel-first animation styles, intensity calibration, Stage A Motion Plan, Stage B tech selection |
| [advanced-web-animation](skills/advanced-web-animation/SKILL.md) | Motion.dev, GSAP, ScrollTrigger, SVG, Lottie, View Transitions, opt-in WebGL |
| [animation-performance](skills/animation-performance/SKILL.md) | Compositor-only motion, zero layout thrash, cleanup, interruptibility, honest profiling |
| [accessible-motion](skills/accessible-motion/SKILL.md) | Tiered `prefers-reduced-motion`, `prefers-reduced-transparency`, WCAG 2.2 motion safety |
| [frontend-preservation](skills/frontend-preservation/SKILL.md) | Strict frontend-only boundary (default ON), audit, blocker reporting, verification report |
| [anti-ai-slop](skills/anti-ai-slop/SKILL.md) | 14 AI-cliché detectors + Impeccable-inspired passes (`critique`, `distill`, `typeset`, `harden`, `polish`) |
| [frontend-visual-qa](skills/frontend-visual-qa/SKILL.md) | Iterative real-browser review (`360px`–`1440px`), 10 objective gates, plain-English fix summary |

---

## Supported Project Types (21) & Animation Styles (8)

- **21 Project Types**: Marketing websites · SaaS websites & apps · AI product websites · Ecommerce stores · Enterprise apps · Admin dashboards · Analytics dashboards · Portfolios · Agency websites · Personal websites · Corporate websites · Educational platforms · Healthcare interfaces · Financial apps · Booking & reservation apps · Marketplaces · Documentation sites · Auth & onboarding screens · Internal business apps · Mobile-first web apps · Individual UI components. *(Full routing matrix in [docs/skill-selection.md](docs/skill-selection.md).)*
- **8 Animation Styles** *(choose 1 primary + optional secondary + `subtle` / `balanced` / `expressive`, or `"Surprise me"`)*:
  1. Apple-inspired Fluid Motion · 2. Cinematic Scroll Storytelling · 3. Playful & Expressive · 4. Editorial & Kinetic Typography · 5. Minimal & Subtle · 6. 3D & Immersive *(opt-in)* · 7. Functional Micro-interactions · 8. No Motion / Reduced Motion. System `prefers-reduced-motion: reduce` is always honored.

---

## Install as a Plugin or Extension (All Code Editors)

Works natively across **VS Code, GitHub Copilot, Cursor, Windsurf, Claude Code, Antigravity, OpenAI Codex, Gemini CLI, JetBrains (Junie & AI Assistant), Cline, Roo Code, Zed, OpenCode, Neovim, VSCodium, Trae, and Kiro** — see [docs/plugins-and-extensions.md](docs/plugins-and-extensions.md) for the complete matrix.

```bash
git clone https://github.com/Hamza9238/design-and-animation-skills.git
cd design-and-animation-skills

# 0. Launch the visual Design Skills Studio UI in your browser (works with ANY editor, zero deps!)
python tools/launch-studio.py --path /path/to/your-project

# 1. Universal 1-command installer (auto-detects editor, or pick: vscode, cursor, windsurf, claude-code, antigravity, codex, jetbrains, zed, cline, roo-code, opencode, neovim, all)
python tools/install-editor.py --editor auto --target /path/to/your-project --with-mcp

# 2. Build & install the real VS Code / OpenVSX extension with Activity Bar Studio UI (.vsix — no Node required!)
python extensions/vscode/scripts/build-vsix.py
code --install-extension dist/premium-frontend-design-skills-1.3.0.vsix

# 3. Or install natively via Claude Code Marketplace / Vercel skills / npx:
#    Claude Code: /plugin marketplace add Hamza9238/design-and-animation-skills
#    Agent Skills: npx skills add Hamza9238/design-and-animation-skills
#    Node CLI:     npx github:Hamza9238/design-and-animation-skills --editor auto --target .

# Verify repository integrity & run all automated tests (tools, MCP server, installer, VSIX builder)
python tools/validate-project.py
python -m pytest -v
```

### Documentation Index

- **Beginners**: [2-Minute Quick Start](docs/quick-start.md) · [Command Reference](docs/commands.md) · [Troubleshooting](docs/troubleshooting.md)
- **Plugins, Extensions & Setup**: [Plugins & Extensions (All Editors)](docs/plugins-and-extensions.md) · [Installation](docs/installation.md) · [Usage Guide](docs/usage.md) · [Framework Integrations](docs/integrations.md)
- **System Design**: [Architecture](docs/architecture.md) · [21-Type Skill Selection](docs/skill-selection.md) · [Evaluation Suite](evals/README.md) · [Visual Studio UI](studio/README.md) · [MCP Server](mcp/README.md) · [VS Code Extension](extensions/vscode/README.md)
- **Examples**: [Design Briefs](examples/design-briefs/fintech-analytics-brief.md) · [`.design/` Profile Sample](examples/design-profiles/README.md) · [Emerald Palettes + Preview](examples/color-palettes/emerald-green-palettes.md) · [Motion Patterns](examples/animation-patterns/motion-plans-and-snippets.md) · [Anti-AI-Slop Comparisons](examples/good-vs-bad/anti-ai-slop-comparisons.md)

---

## Attribution, Limitations & Contributing

- **Upstream Sources & Licenses**: All 10 researched upstream repositories and official docs (A–J) are credited in [SOURCES.md](SOURCES.md).
- **Known Limitations**: Real-browser visual QA requires Playwright/browser automation; FPS claims require real profiling; `extract-palette.py` uses `pillow` + `numpy`, `validate-project.py` uses `pyyaml` (the other 3 CLI tools use Python stdlib only). See [docs/troubleshooting.md](docs/troubleshooting.md).
- **Contributing**: See [CONTRIBUTING.md](CONTRIBUTING.md).
- **License**: [MIT](LICENSE)
