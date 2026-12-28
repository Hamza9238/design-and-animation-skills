---
name: frontend-design-orchestrator
description: Primary entry-point orchestrator for frontend design, redesign, UI/UX engineering, color palette generation, screenshot analysis, motion design, and visual QA. Use when asked to build, redesign, polish, or animate any website, web application, dashboard, ecommerce store, portfolio, or UI component while keeping backend code completely untouched.
license: MIT
compatibility: Framework-independent Agent Skill compatible with Claude Code, Cursor, Windsurf, OpenAI Codex, VS Code agents, and other Agent Skills-compatible tools. Optional Python 3.10+ for helper scripts in tools/.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: orchestration
---

# Frontend Design Orchestrator

Coordinate specialized frontend design, motion, preservation, and QA skills to transform ordinary requests into distinctive, responsive, accessible, production-grade interfaces—without touching backend code and without loading unnecessary context.

## Core Mission

1. Never default to generic AI templates (purple-blue gradients, identical 3-card grids, gratuitous bento boxes, invented metrics).
2. Establish a unique visual and motion direction tailored to the project's domain, audience, brand identity, and constraints.
3. Enforce **strict frontend-only boundaries** on every existing repository.
4. Load **only** the specialized skills and reference files required for the current request (progressive disclosure).

## The 12-Step Orchestration Protocol

Execute these steps in order. Details for each workflow live in [references/workflow.md](references/workflow.md); routing tables and conflict-resolution rules live in [references/skill-routing.md](references/skill-routing.md).

1. **Classify the request**:
   - New website or web application (greenfield)
   - Existing website/app redesign or polish
   - Individual UI component or section improvement
   - Screenshot / reference-image palette or design-system extraction
   - Animation audit, upgrade, or motion choreography
2. **Inspect the project & establish safety boundaries** (for existing projects):
   - Run `python tools/inspect-frontend.py --path .` (or inspect manually if Python is unavailable).
   - Identify the frontend framework, styling system, installed animation libraries, and API/data dependencies.
   - Record `git status` and activate [frontend-preservation](../frontend-preservation/SKILL.md).
3. **Understand the application domain** (map to one or more of the 21 supported project types in [references/skill-routing.md](references/skill-routing.md)).
4. **Identify the intended audience** and core user tasks (persuade, operate, read, or experience).
5. **Identify existing design constraints** (brand guidelines, existing tokens, locked component libraries, CMS schemas, performance budgets, accessibility mandates).
6. **Collect color preferences (mandatory)** via [design-discovery](../design-discovery/SKILL.md), then generate >=3 coordinated palettes with a visual preview and WCAG contrast checks via [color-intelligence](../color-intelligence/SKILL.md).
7. **Analyze visual references (if provided)** via [screenshot-to-design-system](../screenshot-to-design-system/SKILL.md). Confirm scope **A** (colors only), **B** (colors + design language), or **C** (layout reconstruction).
8. **Collect animation preferences (mandatory for significant UI/motion work)** via [design-discovery](../design-discovery/SKILL.md) and [animation-director](../animation-director/SKILL.md): one primary style from the 8 styles, optional secondary style, and intensity (`subtle` | `balanced` | `expressive`).
9. **Route selectively to specialized skills** using [references/skill-routing.md](references/skill-routing.md). Combine skills deliberately; never load all skills or all reference files at once.
10. **Select minimal, stack-native implementation techniques**:
    - Reuse existing styling and animation packages before proposing new dependencies.
    - Never install overlapping animation libraries (e.g., do not add both Motion.dev and GSAP unless ScrollTrigger/pinned storytelling specifically justifies it).
11. **Implement strictly within frontend boundaries**:
    - Preserve all real API calls, forms, authentication, routing, state management, and server actions.
    - Never substitute mock data for live integrations.
    - Keep `styles/hand-drawn` and `styles/immersive` strictly opt-in.
12. **Execute visual QA & final verification**:
    - Run [frontend-visual-qa](../frontend-visual-qa/SKILL.md) in a real browser across `360px`, `390px`, `768px`, `1024px`, and `1440px` where browser tooling is available.
    - Run `python tools/check-contrast.py` on final color tokens.
    - For existing projects, emit the **Frontend-Only Verification Report** listing every modified file and confirming zero backend files were changed.

## Quick Routing Summary

- **Marketing / AI / SaaS landing page** → `design-discovery` + `creative-direction` + `color-intelligence` + `website-design` + `premium-ui-design` + `animation-director` + `anti-ai-slop` + `frontend-visual-qa`
- **Existing SaaS / analytics / enterprise dashboard** → `frontend-preservation` + `design-discovery` + `application-ui-design` + `color-intelligence` + `premium-ui-design` + `frontend-visual-qa`
- **Screenshot recreation or color extraction** → `screenshot-to-design-system` + `color-intelligence` (+ `premium-ui-design` if option B/C)
- **Animation upgrade** → `frontend-preservation` + `animation-director` + `advanced-web-animation` + `animation-performance` + `accessible-motion`
- **Generic / AI-slop rescue** → `frontend-preservation` + `anti-ai-slop` + `creative-direction` + `frontend-visual-qa`
- **Handmade / doodle aesthetic (opt-in only)** → `styles/hand-drawn/STYLE.md` + `creative-direction` + `color-intelligence`
- **Immersive WebGL / portfolio (opt-in only)** → `styles/immersive/STYLE.md` + `creative-direction` + `animation-director` + `advanced-web-animation` + `animation-performance`

## Conflict Resolution Order

When instructions from two skills tension against each other, apply this strict precedence:

1. **Frontend Preservation** (never break backend/API/auth/data contracts)
2. **Accessibility & Reduced Motion** (WCAG contrast, keyboard, focus, `prefers-reduced-motion`)
3. **Explicit User Preferences** (chosen palette, animation style, screenshot scope A/B/C)
4. **Domain Usability & Performance** (clarity and responsiveness over decorative effects)
5. **Creative Direction & Visual Ambition** (distinctiveness, typography, choreography)

## Stop Conditions & Reporting

- If a requested UI feature requires a backend change (missing endpoint, schema field, or server validation rule), **stop and report the backend limitation**—never modify backend code.
- If browser automation is unavailable, state clearly that visual checks were not executed in a browser and do not claim 60fps or verified pixel alignment.
