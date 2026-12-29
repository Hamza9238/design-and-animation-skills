# AGENTS.md — Premium Frontend Design & Motion Intelligence

This repository is an open-source, framework-independent collection of specialized **Agent Skills** for frontend design, UI/UX engineering, creative direction, animation, interaction design, accessibility, and browser-based visual quality assurance.

It is built for **both audiences**:
- **Beginners & non-designers**: Describe what you want in ordinary language (*"Build me a beautiful website"*, *"Make my dashboard look premium"*, *"Add Apple-style animations"*, or *"Surprise me"*). You never need to know internal skill names, color harmony math, CSS breakpoints, or animation libraries.
- **Experienced developers**: Take full precision control over design tokens, `.design/` profiles, specific animation engines, and individual skills whenever desired.

## Non-Negotiable Rule: Frontend Preservation Mode (ON by Default)

Frontend Preservation Mode is **always active by default** on every existing repository—users never need to ask for it:

- **NEVER** modify backend source code, business logic, database schemas, migrations, models/entities, controllers, services, API route handlers, authentication/authorization logic, server-side validation, API contracts, server actions, backend environment variables, backend configuration, or deployment infrastructure.
- **ALWAYS** inspect the repository first (`python tools/inspect-frontend.py --path .`) and record `git status` before making edits.
- **PRESERVE** all working frontend integrations (API fetches, database records, forms, auth flows, state updates, navigation, server actions). Never replace real production integrations with hardcoded mock data.
- For server-rendered components (e.g. React Server Components, Laravel Blade, Django/Rails templates), modify **presentational markup and styling only** without changing data fetching, actions, authorization, or business logic.
- If a requested feature requires a backend change, **explain the blocker clearly** instead of touching backend code.
- **REPORT** every modified file at the end of every transformation and explicitly confirm that zero backend files were modified.

Read [skills/frontend-preservation/SKILL.md](skills/frontend-preservation/SKILL.md) before modifying any existing repository.

## One Intelligent Entry Point

Users talk naturally to **one entry point** — [skills/frontend-design-orchestrator/SKILL.md](skills/frontend-design-orchestrator/SKILL.md) — or use optional quick shortcuts (`/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, `/profile`):

1. **Auto-detect one of 6 natural working modes**: *Create new website*, *Redesign existing website*, *Add or improve animations*, *Screenshot to design*, *Explore visual styles*, or *Audit and polish*.
2. **Check for `.design/profile.json` first**: Reuse approved project preferences automatically across future pages; **never overwrite** an existing design profile or design system without explicit approval.
3. **Use progressive, jargon-free discovery** ([skills/design-discovery/SKILL.md](skills/design-discovery/SKILL.md)):
   - Infer stack, libraries, and responsive setup from the repo automatically.
   - Show **visual palette previews** instead of asking for color-theory algorithms; ask for **animation feel/experience** instead of library names; allow skipping or saying `"Surprise me"`.
4. **Scale preview & approval to risk**: Present a concise Design Proposal and request approval before major/irreversible redesigns; skip unnecessary ceremony for small, explicitly requested tweaks.
5. **Load only matched skills** (progressive disclosure—never load every reference file at once).
6. **Review honestly in a real browser** ([skills/frontend-visual-qa/SKILL.md](skills/frontend-visual-qa/SKILL.md)) across `360px`, `390px`, `768px`, `1024px`, and `1440px` whenever browser tooling is available; present meaningful problems and concrete fixes, and never claim unexecuted visual or FPS checks.

## Supported Project Types (21)

1. Marketing websites · 2. SaaS websites and applications · 3. AI product websites · 4. Ecommerce stores · 5. Enterprise applications · 6. Admin dashboards · 7. Analytics dashboards · 8. Portfolios · 9. Agency websites · 10. Personal websites · 11. Corporate websites · 12. Educational platforms · 13. Healthcare interfaces · 14. Financial applications · 15. Booking and reservation applications · 16. Marketplaces · 17. Documentation websites · 18. Authentication and onboarding screens · 19. Internal business applications · 20. Mobile-first web applications · 21. Individual UI components (forms, tables, charts, settings, modals, etc.).

## Progressive-Disclosure Skill Map

| Skill | Purpose |
| --- | --- |
| [frontend-design-orchestrator](skills/frontend-design-orchestrator/SKILL.md) | Single natural-language entry point, 6 modes, `.design/` profiles, proposals, routing |
| [design-discovery](skills/design-discovery/SKILL.md) | Jargon-free progressive discovery, visual choices, `"Surprise me"` defaults |
| [creative-direction](skills/creative-direction/SKILL.md) | Unique visual concepts, tension moves, typography, Design Brief |
| [color-intelligence](skills/color-intelligence/SKILL.md) | `>= 3` coordinated palettes, visual previews, WCAG contrast, semantic tokens |
| [screenshot-to-design-system](skills/screenshot-to-design-system/SKILL.md) | Local image-to-palette extraction with A/B/C scope choice |
| [premium-ui-design](skills/premium-ui-design/SKILL.md) | Layout, typography, spacing, hierarchy, composition, 8-state components |
| [website-design](skills/website-design/SKILL.md) | Marketing, SaaS, AI, ecommerce, portfolio, agency, corporate, docs |
| [application-ui-design](skills/application-ui-design/SKILL.md) | Dashboards, enterprise, fintech, healthcare, booking, auth, mobile apps |
| [animation-director](skills/animation-director/SKILL.md) | 8 animation styles (feel-first), Stage A motion plan, Stage B library selection |
| [advanced-web-animation](skills/advanced-web-animation/SKILL.md) | Motion.dev, GSAP, ScrollTrigger, SVG, Lottie, View Transitions, WebGL |
| [animation-performance](skills/animation-performance/SKILL.md) | Compositor-only motion, cleanup, interruptibility, profiling |
| [accessible-motion](skills/accessible-motion/SKILL.md) | Tiered `prefers-reduced-motion` and reduced-transparency fallbacks |
| [frontend-preservation](skills/frontend-preservation/SKILL.md) | Strict frontend-only boundary (default ON), audit, and verification report |
| [anti-ai-slop](skills/anti-ai-slop/SKILL.md) | Removes generic AI clichés via structured critique/refinement passes |
| [frontend-visual-qa](skills/frontend-visual-qa/SKILL.md) | Real-browser screenshot loop, objective gates, plain-English fix summary |

Optional presets live under `styles/` (strictly opt-in `hand-drawn` and `immersive`), reusable blueprints under `patterns/`, beginner docs under `docs/`, and Python CLI helpers under `tools/`.

## Quality Rules

- **Distinctive, not templated**: Apple, Linear, Stripe, Framer, and top studios are quality benchmarks—never copy their branding or default every site to dark/minimal/purple.
- **No invented proof**: Never fabricate testimonials, customer logos, benchmarks, or statistics.
- **Minimal dependencies**: Inspect `package.json` / project deps before adding libraries. Never install overlapping animation libraries.
- **Honest verification**: Never claim 60fps, browser QA, or WCAG compliance without running actual measurements or checks.
- **Attributions**: See [SOURCES.md](SOURCES.md) for all upstream credits and licenses.
