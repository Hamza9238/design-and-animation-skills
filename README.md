# Premium Frontend Design & Motion Intelligence

An open-source, framework-independent collection of **15 modular AI Agent Skills**, **10 visual style presets**, **9 reusable UI pattern blueprints**, **4 Python verification utilities**, and a **10-scenario evaluation suite** that teaches AI coding agents to design, animate, and visually verify distinctive, production-grade frontends—while keeping backend code strictly untouched.

## Why This Project Exists

Left unguided, AI coding agents routinely produce recognizable "AI slop": centered headlines over purple-to-blue radial orbs, three identical shadowed cards with floating icons, monotonous Inter-only typography, unreadable dark-gray muted text, stacked overlapping animation libraries, broken `360px` mobile layouts, invented customer testimonials, and accidental backend edits.

This repository replaces ad-hoc prompting with a structured, multi-disciplinary engineering system combining creative direction, product design, UI/UX systems, motion choreography, accessibility, frontend performance, strict backend preservation, and iterative real-browser QA. Its goal is **not** to make every website look like Apple or Linear—it uses Apple, Linear, Stripe, Framer, and top independent studios as *craft benchmarks* while establishing a bespoke visual identity for every product and domain.

---

## Critical Guarantee: Strictly Frontend Only

When applied to any existing codebase, [frontend-preservation](skills/frontend-preservation/SKILL.md) and [tools/inspect-frontend.py](tools/inspect-frontend.py) enforce a non-negotiable firewall:

- **NEVER modifies** backend source code, business logic, database schemas/migrations, models/entities, controllers, services, API routes, auth/authorization logic, server-side validation, API contracts, server actions, `.env*` files, or deployment infrastructure.
- **ALWAYS preserves** live API calls, database records, form submissions, auth flows, routing, and state—never replacing production data with hardcoded mocks.
- **ALWAYS reports** every modified file and verifies via `git status`/`git diff` that **0 backend files** were touched.

---

## Architecture Overview

Built on the open **Agent Skills specification** (`agentskills.io`) with strict **progressive disclosure** so agents load only the exact skills and reference documents needed for the current task (see [docs/architecture.md](docs/architecture.md)):

```text
.
├── README.md                 # Project overview & quickstart
├── AGENTS.md                 # Cross-editor agent entry rules & skill map
├── SOURCES.md                # Full attribution & licenses for all 10 upstream sources
├── LICENSE                   # MIT License (+ Apache-2.0 third-party notice)
├── CONTRIBUTING.md           # Contribution & Agent Skills spec guide
├── CHANGELOG.md              # Release history
├── skills/                   # 15 independently reusable Agent Skills (SKILL.md + references/)
├── styles/                   # 10 visual presets (hand-drawn & immersive strictly opt-in)
├── patterns/                 # 9 reusable UI & interaction blueprints
├── tools/                    # 4 Python CLI tools (contrast, offline palette, repo audit, validator)
├── evals/                    # 10 structured evaluation scenarios across 6 categories
├── examples/                 # Worked design briefs, emerald palettes, motion snippets, good vs bad
├── tests/                    # Automated pytest verification suite
└── docs/                     # Installation, usage, architecture, skill selection, integrations
```

---

## All 15 Specialized Skills

| Skill | Responsibility |
| --- | --- |
| [frontend-design-orchestrator](skills/frontend-design-orchestrator/SKILL.md) | Primary entry point: classifies project, enforces boundaries, routes selectively |
| [design-discovery](skills/design-discovery/SKILL.md) | Concise conversational preference gathering + mandatory color & animation selection |
| [creative-direction](skills/creative-direction/SKILL.md) | 10-step visual concept workflow, tension moves, domain differentiation, Design Brief |
| [color-intelligence](skills/color-intelligence/SKILL.md) | `>= 3` coordinated palettes, visual UI previews, WCAG 2.2 contrast, semantic tokens |
| [screenshot-to-design-system](skills/screenshot-to-design-system/SKILL.md) | Local image/screenshot color extraction with explicit A / B / C scope control |
| [premium-ui-design](skills/premium-ui-design/SKILL.md) | Layout systems, expressive typography, spacing, hierarchy, composition, 8-state components |
| [website-design](skills/website-design/SKILL.md) | Marketing, SaaS, AI, ecommerce, portfolios, agencies, personal, corporate, docs |
| [application-ui-design](skills/application-ui-design/SKILL.md) | Dashboards, enterprise, fintech, healthcare, education, booking, marketplaces, auth, mobile |
| [animation-director](skills/animation-director/SKILL.md) | 8 animation styles, intensity calibration, Stage A Motion Plan, Stage B tech selection |
| [advanced-web-animation](skills/advanced-web-animation/SKILL.md) | Motion.dev, GSAP, ScrollTrigger, SVG, Lottie, View Transitions, opt-in WebGL |
| [animation-performance](skills/animation-performance/SKILL.md) | Compositor-only motion, zero layout thrash, cleanup, interruptibility, honest profiling |
| [accessible-motion](skills/accessible-motion/SKILL.md) | Tiered `prefers-reduced-motion`, `prefers-reduced-transparency`, WCAG 2.2 motion safety |
| [frontend-preservation](skills/frontend-preservation/SKILL.md) | Pre-change repo audit, prohibited backend boundaries, post-change verification report |
| [anti-ai-slop](skills/anti-ai-slop/SKILL.md) | 14 AI-cliché detectors + Impeccable-inspired passes (`critique`, `distill`, `typeset`, `harden`, `polish`, etc.) |
| [frontend-visual-qa](skills/frontend-visual-qa/SKILL.md) | Iterative Playwright real-browser screenshot loop (`360px`–`1440px`) + 10 objective gates |

### How the Orchestrator Chooses Skills

The orchestrator classifies the request and loads **only** the minimal matching subset (full matrix in [skills/frontend-design-orchestrator/references/skill-routing.md](skills/frontend-design-orchestrator/references/skill-routing.md)):

- **Marketing / AI landing page** → `design-discovery` + `creative-direction` + `color-intelligence` + `website-design` + `premium-ui-design` + `animation-director` + `anti-ai-slop` + `frontend-visual-qa`
- **Existing analytics / SaaS dashboard** → `frontend-preservation` + `design-discovery` + `application-ui-design` + `color-intelligence` + `premium-ui-design` + `frontend-visual-qa`
- **Screenshot color extraction** → `screenshot-to-design-system` + `color-intelligence` (+ `premium-ui-design` for Scope B/C)
- **Animation upgrade** → `frontend-preservation` + `animation-director` + `advanced-web-animation` + `animation-performance` + `accessible-motion`
- **Generic page rescue** → `frontend-preservation` + `anti-ai-slop` + `creative-direction` + `frontend-visual-qa`
- **Handmade doodle (opt-in only)** → `styles/hand-drawn/STYLE.md` + `creative-direction` + `color-intelligence`
- **Immersive WebGL hero (opt-in only)** → `styles/immersive/STYLE.md` + `creative-direction` + `animation-director` + `advanced-web-animation`

---

## Supported Website & Application Types (21)

1. Marketing websites · 2. SaaS websites & applications · 3. AI product websites · 4. Ecommerce stores · 5. Enterprise applications · 6. Admin dashboards · 7. Analytics dashboards · 8. Portfolios · 9. Agency websites · 10. Personal websites · 11. Corporate websites · 12. Educational platforms · 13. Healthcare interfaces · 14. Financial applications · 15. Booking & reservation apps · 16. Marketplaces · 17. Documentation websites · 18. Authentication & onboarding screens · 19. Internal business applications · 20. Mobile-first web applications · 21. Individual UI components (forms, tables, charts, settings, modals, etc.).

See [docs/skill-selection.md](docs/skill-selection.md) for the complete 21-type routing guide.

---

## Supported Animation Styles (8)

Users choose **1 primary style**, an **optional secondary style**, and **intensity** (`subtle` | `balanced` | `expressive`):

1. **Apple-inspired Fluid Motion** — Damped springs, spatial continuity, interruptible gestures
2. **Cinematic Scroll Storytelling** — Scrubbed chapters, selective desktop pinning, parallax pacing
3. **Playful & Expressive** — Bouncy springs, magnetic CTA hover, elastic tactile feedback
4. **Editorial & Kinetic Typography** — Line-masked headline reveals, poised editorial easing
5. **Minimal & Subtle** — Quiet opacity/micro-transform cues for dense enterprise/fintech/docs
6. **3D & Immersive** *(strictly opt-in)* — WebGL/Three.js/fluid hero with mobile & reduced-motion fallbacks
7. **Functional Micro-interactions** — Crisp button, toggle, drawer, modal, form, and toast physics
8. **No Motion / Reduced Motion** — Accessibility-first instant or ultra-subtle state transitions

System `prefers-reduced-motion: reduce` is **always** respected regardless of the selected style.

---

## Color Preference & Screenshot Palette Workflows

### Mandatory Color-Preference Workflow
Agents never assume you want purple, blue, or black/white. Accept named colors (`emerald green`), HEX, RGB, multi-color brand inputs, mood directions, or a screenshot. [color-intelligence](skills/color-intelligence/SKILL.md) calculates **>= 3 distinct coordinated palettes**, renders a **visual UI preview** (buttons, cards, text, borders, inputs, focus rings—never just hex lists), verifies contrast via `python tools/check-contrast.py`, and emits framework-native semantic tokens (`:root` CSS / Tailwind / SCSS).

### Offline Screenshot-to-Palette Workflow
Upload or point to a local screenshot without manually typing hex codes. [screenshot-to-design-system](skills/screenshot-to-design-system/SKILL.md) inspects the image locally (with offline k-means fallback `python tools/extract-palette.py <image>`—never uploading private screenshots externally), separates UI chrome from photography, and asks you to choose:
- **A**: Extract **only** the color palette (layout, typography, and branding stay 100% original)
- **B**: Extract colors **and** broader design language
- **C**: Reconstruct the reference layout & structure using your own real content

---

## Installation & Quickstart

```bash
git clone https://github.com/Hamza9238/design-and-animation-skills.git
cd design-and-animation-skills

# Verify repository integrity & run automated tool tests
python tools/validate-project.py
pytest -v

# Try the included Python CLI tools
python tools/check-contrast.py --fg "#0F6B52" --bg "#F7F5F0"
python tools/inspect-frontend.py --path .
```

Copy `skills/*` (or any single skill folder) into your editor's Agent Skills directory:
- **Claude Code**: `.claude/skills/`
- **Cursor**: `.cursor/skills/`
- **Windsurf**: `.windsurf/skills/`
- **OpenAI Codex**: `.agents/skills/` + `AGENTS.md`
- **VS Code Agent Mode**: `.github/skills/` or `.agents/skills/`

Full cross-editor instructions live in [docs/installation.md](docs/installation.md), daily workflows in [docs/usage.md](docs/usage.md), and stack guides in [docs/integrations.md](docs/integrations.md).

---

## Concrete Examples & Evaluations

- **Worked Design Briefs**: [fintech-analytics-brief.md](examples/design-briefs/fintech-analytics-brief.md) · [editorial-studio-brief.md](examples/design-briefs/editorial-studio-brief.md)
- **Color Palettes + HTML Visual Preview**: [emerald-green-palettes.md](examples/color-palettes/emerald-green-palettes.md)
- **Motion Plans & Production Code**: [motion-plans-and-snippets.md](examples/animation-patterns/motion-plans-and-snippets.md)
- **Anti-AI-Slop Comparisons**: [anti-ai-slop-comparisons.md](examples/good-vs-bad/anti-ai-slop-comparisons.md)
- **10-Scenario Evaluation Suite**: [evals/README.md](evals/README.md)

---

## Compatibility & Known Limitations

- **Framework-Independent**: Works with React, Next.js, Vue, Nuxt, SvelteKit, Astro, Angular, Laravel Blade, Django/Rails templates, and vanilla HTML/CSS/JS.
- **Browser QA Runtime**: Real-browser visual QA (`frontend-visual-qa`) requires Playwright or a browser automation runtime in the target environment. When unavailable, agents must run static contrast/build checks and state honestly that live pixel QA was not executed.
- **Motion Profiling**: Frame-rate verification requires Chrome DevTools or Playwright profiling; agents never claim 60fps without actual measurements.
- **Optional Python Dependencies**: `tools/extract-palette.py` requires `pillow` + `numpy`; `tools/validate-project.py` requires `pyyaml`; `tools/check-contrast.py` and `tools/inspect-frontend.py` use Python 3 standard library only.

---

## Attribution & Contributing

- **Upstream Sources & Licenses**: Every researched upstream repository and documentation reference (A–J) is credited with its exact license and adopted principles in [SOURCES.md](SOURCES.md).
- **Contributing**: See [CONTRIBUTING.md](CONTRIBUTING.md) and run `python tools/validate-project.py` + `pytest -v` before opening a pull request.
- **License**: [MIT](LICENSE)
