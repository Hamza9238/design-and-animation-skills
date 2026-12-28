# Orchestrator Workflows

Use the matching workflow below based on how the request was classified in Step 1 of [SKILL.md](../SKILL.md). Keep each phase crisp and pause for user confirmation at the explicit preference gates (color palette, screenshot scope, animation style) unless the user has already provided clear choices or asked for autonomous defaults.

---

## Workflow A: New Website or Web Application (Greenfield)

1. **Scope & Stack Check**: Confirm target framework/stack (or recommend a minimal, clean option matching user constraints). Identify project type (1–21) and primary mode: `persuade`, `operate`, `read`, or `experience`.
2. **Design Discovery** (`design-discovery`): Ask concise preference questions—domain/audience, visual direction, **mandatory color preference**, **mandatory animation style + intensity**, target devices, and optional references.
3. **Color Intelligence** (`color-intelligence`): Present >=3 coordinated palettes with exact HEX values, rationale, WCAG contrast verification (`tools/check-contrast.py`), and a **visual UI preview** (buttons, text, cards, borders, interactive states). Wait for selection or confirm explicit user choice.
4. **Creative Direction** (`creative-direction`): Write a concise Design Brief (concept, layout family, typography pairing, spacing/density, imagery plan, anti-slop guardrails, motion language).
5. **Motion Plan** (`animation-director` Stage A): Define what animates, why, trigger, lead/follow, interruption, mobile adaptation, and reduced-motion behavior.
6. **Implementation** (`website-design` or `application-ui-design` + `premium-ui-design` + `advanced-web-animation`):
   - Define semantic design tokens first (`:root` CSS variables / Tailwind config / theme file).
   - Build responsive mobile-first layouts and complete 8-state interactive components.
   - Implement animations using the minimal library matching the project and chosen style.
   - Wire `accessible-motion` (`prefers-reduced-motion`, `prefers-reduced-transparency`) and `animation-performance` cleanup.
7. **Anti-AI-Slop Pass** (`anti-ai-slop`): Audit against clichés (`critique`, `distill`, `typeset`, `layout`, `harden`).
8. **Visual QA Loop** (`frontend-visual-qa`): Run dev server, capture `360px`/`390px`/`768px`/`1024px`/`1440px` screenshots, inspect, fix top issues, re-capture until gates pass.

---

## Workflow B: Existing Project Frontend Redesign

1. **Mandatory Preservation Audit** (`frontend-preservation`):
   - Run `python tools/inspect-frontend.py --path .`.
   - Record `git status` and note any pre-existing uncommitted changes.
   - Classify files into `safe_frontend` vs `prohibited_backend`.
   - Map all existing API calls, form submissions, auth guards, state stores, routes, and server actions.
2. **Baseline Capture**: Before editing, screenshot key routes/states at `390px` and `1440px` (if server runs locally) to compare before vs after.
3. **Design Discovery** (`design-discovery`): Ask only what cannot be inferred from the repo—target visual direction, **color preference** (keep/evolve/replace brand palette), **animation style + intensity**, and any pain points to prioritize.
4. **Color & Brief** (`color-intelligence` + `creative-direction`): Propose >=3 palette options honoring existing brand constraints where applicable; write a focused redesign brief preserving all working features and information flows.
5. **Frontend-Only Implementation**:
   - Update only permitted frontend files (CSS/tokens, layouts, presentational components, client-side motion).
   - Keep props, data contracts, form field names, event handlers, routing paths, and server-action invocations intact.
   - Report any backend limitation instead of touching server code.
6. **Anti-Slop & Polish Pass** (`anti-ai-slop`): Focus on `critique`, `audit`, `layout`, `typeset`, `harden`, and `polish`.
7. **Visual QA & Diff Verification**:
   - Compare before/after screenshots across viewports.
   - Confirm interactive flows (forms, filters, modals, nav, auth screens) still work.
   - Emit the **Frontend-Only Verification Report** with `git status` / `git diff --name-only` confirming zero backend changes.

---

## Workflow C: Individual UI Component Improvement

1. **Preservation Check**: Verify component file is frontend-only and inspect its props, callbacks, ARIA behavior, and parent usage.
2. **Preference Check**: Reuse existing project tokens/colors and motion conventions unless the user requests a new direction (ask only if ambiguous).
3. **Design & State Completeness** (`premium-ui-design`): Implement all applicable states (`default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `error`, `success`), keyboard support, and responsive sizing.
4. **Micro-interaction Polish** (`animation-director` + `accessible-motion`): Use CSS transitions or existing motion library for crisp feedback (100–250ms, compositor-only).
5. **Verify**: Inspect rendered states, check contrast, verify parent integration and zero backend changes.

---

## Workflow D: Screenshot / Image-to-Palette or Design System

1. **Inspect Image Locally** (`screenshot-to-design-system`): Never upload private screenshots to external services. Use visual understanding plus `python tools/extract-palette.py <image>` when needed.
2. **Confirm Scope (A / B / C)**:
   - **A**: Extract **only** the color palette (never copy layout, typography, branding, or components).
   - **B**: Extract colors **and** broader design language (spacing feel, elevation, contrast mood, font category).
   - **C**: Reconstruct the reference layout and visual structure (still replacing copy/branding with user's own).
3. **Present >=3 Coordinated Variations** (`color-intelligence`): Grounded palette, adjusted accessible variation, and light/dark adaptation with visual preview and WCAG contrast check.
4. **Apply Consistently**: Continue into Workflow A or B using the user's selected palette and scope.

---

## Workflow E: Animation Audit & Upgrade

1. **Preservation & Dependency Audit**: Run `inspect-frontend.py` to detect existing animation libraries (`motion`, `framer-motion`, `gsap`, `three`, `lottie-web`, `lenis`) and mark backend files off-limits.
2. **Motion Audit** (`animation-director` + `animation-performance` + `accessible-motion`): Inventory existing animations, flagging layout-thrashing properties (`top`/`left`/`width`/`height`), non-interruptible jumps, missing cleanup, jarring easing, or missing `prefers-reduced-motion`.
3. **Confirm Animation Style & Intensity**: Present the 8 styles + `subtle`/`balanced`/`expressive` intensity.
4. **Motion Plan → Implementation**: Refactor timing/easing/springs, ensure interruptibility and cleanup (`gsap.context()` / `useEffect` cleanup / `matchMedia`), preserve existing state/interaction behavior.
5. **Verify**: Test interruption (rapid hover/click/scroll), mobile touch behavior, reduced-motion mode, and emit the Frontend-Only Verification Report.
