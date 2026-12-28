# Repository Architecture

`premium-frontend-design-skills` is engineered around **progressive disclosure**, **strict frontend-only safety**, **framework independence**, and **verifiable quality gates**.

## Why Modular Progressive Disclosure?

Dumping 25,000 words of monolithic CSS, GSAP, Three.js, ecommerce, and dashboard rules into a single prompt wastes context tokens and causes conflicting instructions (e.g., applying flashy marketing scroll-pinning to a dense hospital EHR dashboard).

Instead, this repository separates knowledge into four lean layers:

```text
1. Orchestrator (skills/frontend-design-orchestrator/)
   └── Classifies request -> enforces safety -> loads ONLY matched skills

2. 14 Specialized Skills (skills/*/)
   ├── Concise SKILL.md (~80–160 lines: rules, trigger, workflow)
   └── On-demand references/*.md (loaded ONLY for the active sub-task)

3. Optional Presets & Blueprints
   ├── styles/*/STYLE.md   (10 visual presets; hand-drawn & immersive strictly opt-in)
   └── patterns/*/PATTERN.md (9 reusable structural & interaction blueprints)

4. Deterministic Verification & Evaluation
   ├── tools/*.py          (WCAG contrast, local k-means palette, repo boundary audit, repo validator)
   ├── evals/*/*.md        (10 structured benchmark scenarios)
   └── tests/*.py          (Automated pytest regression suite)
```

## Core Architectural Pillars

### 1. Non-Negotiable Frontend-Only Preservation Layer
`skills/frontend-preservation/SKILL.md` and `tools/inspect-frontend.py` enforce a strict firewall on existing repositories:
- Backend code, database schemas/migrations, API routes, server actions, authentication/authorization logic, `.env*`, and deployment infrastructure are classified `prohibited_backend`.
- Server-rendered components (RSC, Blade, Django, Rails) allow **presentational markup and styling edits only**.
- Every transformation finishes with a `git`-backed **Frontend-Only Verification Report**.

### 2. W3C DTCG 3-Tier Color & Token Architecture
Inspired by XIAS (`plugin87/ux-ui-agent-skills`), `color-intelligence` maps inputs through `Primitives → Semantic Roles → Component Overrides`, verified objectively with `tools/check-contrast.py` before writing framework-native tokens (`:root` CSS, Tailwind `@theme`, or SCSS).

### 3. Two-Stage Motion Engine (`Stage A Design → Stage B Engineering`)
`animation-director` decouples *creative intent & choreography* from *library implementation*. Stage B inspects `package.json` first so projects use Pure CSS or their existing library instead of installing overlapping animation runtimes (`motion` + `gsap` + `aos`).

### 4. Separation of Interactive UI Motion vs Pre-Rendered Motion Graphics
Interactive runtime UI transitions (`CSS`, `Motion.dev`, `GSAP`, `View Transitions`, `SVG`, `Lottie`, opt-in `WebGL`) live in `animation-director` + `advanced-web-animation`. Standalone programmatic video/explainer production (e.g., Remotion/Manim via `iart-ai/motion-skills`) is explicitly kept separate as an optional external asset-creation extension.

### 5. Objective Visual QA Loop
`frontend-visual-qa` pairs real-browser screenshot review across `360px`, `390px`, `768px`, `1024px`, and `1440px` with 10 hard objective pass/fail gates (backend untouched, console errors, horizontal overflow, WCAG contrast, keyboard/focus, touch targets, semantics, reduced-motion, preserved integrations, authentic proof).
