# AGENTS.md — Premium Frontend Design & Motion Intelligence

This repository is an open-source, framework-independent collection of specialized **Agent Skills** for frontend design, UI/UX engineering, creative direction, animation, interaction design, accessibility, and browser-based visual quality assurance.

## Non-Negotiable Rule: Frontend Only

When applying any skill from this repository to an existing project:

- **NEVER** modify backend source code, business logic, database schemas, migrations, models/entities, controllers, services, API route handlers, authentication/authorization logic, server-side validation, API contracts, server actions, backend environment variables, backend configuration, or deployment infrastructure.
- **ALWAYS** inspect the repository first (`python tools/inspect-frontend.py --path .`) and record `git status` before making edits.
- **PRESERVE** all working frontend integrations (API fetches, database records, forms, auth flows, state updates, navigation, server actions). Never replace real production integrations with hardcoded mock data.
- For server-rendered components (e.g. React Server Components, Laravel Blade, Django/Rails templates), modify **presentational markup and styling only** without changing data fetching, actions, authorization, or business logic.
- **REPORT** every modified file at the end of every transformation and explicitly confirm that zero backend files were modified.

Read [skills/frontend-preservation/SKILL.md](skills/frontend-preservation/SKILL.md) before modifying any existing repository.

## Entry Point: Always Start with the Orchestrator

1. Load [skills/frontend-design-orchestrator/SKILL.md](skills/frontend-design-orchestrator/SKILL.md).
2. Classify the request (new website/app, existing frontend redesign, UI component upgrade, screenshot-to-palette/UI, or animation improvement) and identify which of the 21 project types it belongs to.
3. Use progressive disclosure: **only** load the specialized skills and `references/` files routed for the current task. Never dump every file into context.
4. Before writing code on a new or redesigned interface, complete concise discovery via [skills/design-discovery/SKILL.md](skills/design-discovery/SKILL.md), including:
   - **Mandatory color preference** (named directions, custom hex/RGB/brand palette, uploaded screenshot, or suggestion request) → [skills/color-intelligence/SKILL.md](skills/color-intelligence/SKILL.md)
   - **Mandatory animation style selection** (one primary style from the 8 styles, optional secondary style, intensity: `subtle` | `balanced` | `expressive`) → [skills/animation-director/SKILL.md](skills/animation-director/SKILL.md)
5. Never stop immediately after writing code. Execute the iterative browser verification loop in [skills/frontend-visual-qa/SKILL.md](skills/frontend-visual-qa/SKILL.md) across `360px`, `390px`, `768px`, `1024px`, and `1440px` viewports whenever a browser runtime is available.

## Supported Project Types (21)

1. Marketing websites
2. SaaS websites and applications
3. AI product websites
4. Ecommerce stores
5. Enterprise applications
6. Admin dashboards
7. Analytics dashboards
8. Portfolios
9. Agency websites
10. Personal websites
11. Corporate websites
12. Educational platforms
13. Healthcare interfaces
14. Financial applications
15. Booking and reservation applications
16. Marketplaces
17. Documentation websites
18. Authentication and onboarding screens
19. Internal business applications
20. Mobile-first web applications
21. Individual UI components (forms, tables, charts, settings, modals, etc.)

## Progressive-Disclosure Skill Map

| Skill | Purpose |
| --- | --- |
| [frontend-design-orchestrator](skills/frontend-design-orchestrator/SKILL.md) | Classifies requests, enforces boundaries, routes to specialized skills |
| [design-discovery](skills/design-discovery/SKILL.md) | Concise user preference gathering (colors, motion, audience, references) |
| [creative-direction](skills/creative-direction/SKILL.md) | Unique visual concepts, tension moves, typography, Design Brief |
| [color-intelligence](skills/color-intelligence/SKILL.md) | >=3 coordinated palettes, visual preview, WCAG contrast, semantic tokens |
| [screenshot-to-design-system](skills/screenshot-to-design-system/SKILL.md) | Image-to-palette extraction with A/B/C scope choice |
| [premium-ui-design](skills/premium-ui-design/SKILL.md) | Layout, typography, spacing, hierarchy, composition, 8-state components |
| [website-design](skills/website-design/SKILL.md) | Marketing, SaaS, AI, ecommerce, portfolio, agency, corporate, docs |
| [application-ui-design](skills/application-ui-design/SKILL.md) | Dashboards, enterprise, fintech, healthcare, booking, auth, mobile apps |
| [animation-director](skills/animation-director/SKILL.md) | 8 animation styles, Stage A motion plan, Stage B library selection |
| [advanced-web-animation](skills/advanced-web-animation/SKILL.md) | Motion.dev, GSAP, ScrollTrigger, SVG, Lottie, View Transitions, WebGL |
| [animation-performance](skills/animation-performance/SKILL.md) | Compositor-only motion, cleanup, interruptibility, profiling |
| [accessible-motion](skills/accessible-motion/SKILL.md) | Tiered `prefers-reduced-motion` and reduced-transparency fallbacks |
| [frontend-preservation](skills/frontend-preservation/SKILL.md) | Strict frontend-only boundary, audit, and verification report |
| [anti-ai-slop](skills/anti-ai-slop/SKILL.md) | Removes generic AI clichés via structured critique/refinement passes |
| [frontend-visual-qa](skills/frontend-visual-qa/SKILL.md) | Real-browser screenshot loop, objective gates, responsive checks |

Optional presets live under `styles/` (including strictly opt-in `hand-drawn` and `immersive`), reusable blueprints live under `patterns/`, and Python CLI helpers live under `tools/`.

## Quality Rules

- **Distinctive, not templated**: Apple, Linear, Stripe, Framer, and top studios are quality benchmarks—never copy their branding or default every site to dark/minimal/purple.
- **No invented proof**: Never fabricate testimonials, customer logos, benchmarks, or statistics.
- **Minimal dependencies**: Inspect `package.json` / project deps before adding libraries. Never install overlapping animation libraries.
- **Honest verification**: Never claim 60fps or WCAG compliance without running actual measurements or checks.
- **Attributions**: See [SOURCES.md](SOURCES.md) for all upstream credits and licenses.
