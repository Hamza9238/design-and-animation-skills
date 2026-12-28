# Usage Guide

Always start complex tasks with `frontend-design-orchestrator`, or invoke any individual skill directly when you only need one capability (e.g., color palette generation or motion cleanup).

## 1. Building a New Website or Web Application

Prompt example:
> *"Use `frontend-design-orchestrator` to build a web storefront for our architectural ceramics brand in Next.js + Tailwind."*

What the agent will do:
1. Run `design-discovery` with 4–6 concise questions—including **mandatory color preference** and **mandatory animation style + intensity**.
2. Run `color-intelligence` to propose **>= 3 coordinated palettes** with exact HEX tokens, WCAG contrast checks, and a **visual UI preview** (buttons, cards, text, borders, focus rings).
3. Author a crisp Design Brief via `creative-direction` and a Stage A Motion Plan via `animation-director`.
4. Implement semantic tokens, responsive layouts (`360px`–`1440px`), 8-state interactive components, and reduced-motion-safe animations.
5. Run `anti-ai-slop` (`critique`, `distill`, `typeset`, `layout`, `harden`) and real-browser `frontend-visual-qa`.

## 2. Redesigning an Existing Project (Frontend Only)

Prompt example:
> *"Use `frontend-design-orchestrator` and `frontend-preservation` to redesign our analytics dashboard UI without modifying our API routes, Prisma schema, or auth logic."*

What the agent will do:
1. Run `python tools/inspect-frontend.py --path .` and record baseline `git status --short`.
2. Classify all backend/API/DB/auth/env files as **strictly prohibited** and map all live data hooks, form handlers, and routes.
3. Ask only for preferences that cannot be inferred from the repo (visual direction, color evolution, animation style).
4. Redesign only permitted frontend markup, CSS tokens, layouts, and client animations—preserving all live data and reporting any backend limitations rather than altering server code.
5. Verify in a real browser across 5 viewports and emit the mandatory **Frontend-Only Verification Report**.

## 3. Working with Colors & Reference Screenshots

- **Color input**: Provide any named color (`"forest green"`), HEX (`#0F766E`), RGB, multiple brand colors, or a mood (`"warm and natural"`). The agent returns >= 3 coordinated options with visual previews and verified WCAG 2.2 ratios.
- **Screenshot input**: Upload or point to a local screenshot (`"Use the colors from ./ref.png for my SaaS docs"`). The agent inspects it **locally** (using vision and/or `python tools/extract-palette.py ./ref.png`) and confirms Scope:
  - **A**: Colors only (layout/branding stays 100% original)
  - **B**: Colors + broader design language
  - **C**: Reconstruct layout & visual structure (with your own real content/brand)

## 4. Upgrading or Fixing Animations

Prompt example:
> *"Use `animation-director`, `animation-performance`, and `accessible-motion` to fix janky drawer/modal animations and choose Style 1 (Apple-inspired Fluid Motion) at subtle intensity."*

The agent inspects `package.json` first, reuses Pure CSS or your existing animation package (never stacking redundant libraries), refactors layout-thrashing animations to `transform`/`opacity`, wires interruptible transitions and cleanup hooks, and adds tiered `prefers-reduced-motion` support.

## 5. Invoking Individual Skills Directly

- Palette & contrast only → invoke `color-intelligence`
- Rescue a generic AI-generated page → invoke `anti-ai-slop` + `frontend-visual-qa`
- Hand-drawn sketch vibe *(strictly opt-in)* → explicitly request `styles/hand-drawn/STYLE.md`
- Interactive WebGL / 3D hero *(strictly opt-in)* → explicitly request `styles/immersive/STYLE.md`
