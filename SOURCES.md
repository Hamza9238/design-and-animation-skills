# Upstream Sources & Attributions (`SOURCES.md`)

`premium-frontend-design-skills` synthesizes original architecture, frontend-preservation safeguards, color & screenshot intelligence, and evaluation harnesses alongside design doctrines, motion principles, and engineering workflows researched from the open-source projects and official documentation listed below.

No upstream repository was blindly copied. Each source was inspected for its architecture, skill boundaries, commands, license, and applicability before distilling modular, framework-independent guidance.

## Summary Attribution Matrix

| Ref | Upstream Repository / Documentation | License | Role in This Repository |
| --- | --- | --- | --- |
| A | [MiddleSugar7000/premium-saas-web-skill](https://github.com/MiddleSugar7000/premium-saas-web-skill) | MIT | Marketing landing page direction, accent restraint, typography tension, section rhythm |
| B | [plugin87/ux-ui-agent-skills](https://github.com/plugin87/ux-ui-agent-skills) (XIAS) | MIT | Design doctrine, W3C DTCG 3-tier tokens, 8-state component specs, objective QA gates |
| C | [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | Fluid interaction physics, interruptibility, choreography, gestures, animation vocabulary, Apple principles |
| D | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | Anti-AI-slop critique/refinement vocabulary (`critique`, `audit`, `animate`, `polish`, `harden`, `typeset`, `layout`, `distill`, `overdrive`, `adapt`) |
| E | [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills) | MIT | Specialized web motion patterns (GSAP, 60fps hygiene, page transitions, tiered reduced-motion, micro-interactions, SVG, Lottie, glassmorphism fallbacks) |
| F | [072777/imperfect-doodles](https://github.com/072777/imperfect-doodles) | MIT | Strictly opt-in `styles/hand-drawn/STYLE.md` organic sketch preset |
| G | [tkabalin/WebGL-Fluid-Background](https://github.com/tkabalin/WebGL-Fluid-Background) | MIT | Strictly opt-in interactive WebGL fluid hero reference with mobile & reduced-motion fallbacks |
| H | [Devilkil/social-media-ad-design-skill](https://github.com/Devilkil/social-media-ad-design-skill) | MIT | Auxiliary creative ideation, brief→concept workflow, and visual tension moves |
| I | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | MIT | Documented optional external extension for pre-rendered motion graphics & video assets |
| J | [Motion Official Docs](https://motion.dev/docs/animate) | Official Docs | Latest `animate()`, `spring()`, timelines, `stagger()`, `scroll()`, SVG/CSS variables, controls, gestures |

---

## Detailed Source Breakdown

### A. Premium SaaS Website Design
- **Repository**: `https://github.com/MiddleSugar7000/premium-saas-web-skill`
- **License**: MIT License
- **Purpose**: Studio Vantle's framework for elevated SaaS, AI product, and portfolio landing pages.
- **Relevant Source Materials**: `SKILL.md`, anchored creative direction presets, sculpted lighting, accent restraint rules, section rhythm, and self-review checklist.
- **Upstream Installation**: Clone or copy `SKILL.md` into your editor's skills directory (or install via Agent Skills CLI where published).
- **Adopted**: Anchored creative direction discipline, ~5% vibrant accent restraint, split-weight display typography tension, hairline surface details, varied section rhythm, and mandatory self-review—expanded across marketing, ecommerce, corporate, editorial, and docs without locking the system to dark SaaS pages.

### B. UX/UI Agent Skills (XIAS)
- **Repository**: `https://github.com/plugin87/ux-ui-agent-skills`
- **License**: MIT License
- **Purpose**: Enterprise-grade design system, token architecture, accessibility, and objective gate verification for AI coding agents.
- **Relevant Source Materials**: Design doctrine, W3C DTCG token structure, runnable capabilities (`design-code`, `apply-aesthetic`, `a11y-audit`, `design-component`), and static + browser verification gates.
- **Upstream Installation**: Clone or add skills from the repository into your agent's skill directory per upstream README.
- **Adopted**: W3C DTCG 3-tier token model (`Primitives → Semantics → Components`), complete 8-state component specification, semantic danger-vs-primary separation, WCAG 2.2 checks, and objective pass/fail verification gates in `skills/frontend-visual-qa/references/review-rubric.md`.

### C. Emil Kowalski Skills
- **Repository**: `https://github.com/emilkowalski/skills`
- **License**: MIT License
- **Purpose**: High-craft design engineering and physics-informed UI motion skills (`emil-design-eng`, `apple-design`, `choreograph`, `gestures`, `animation-vocabulary`, plus consolidated animation review/improvement workflows such as `animate`, `review-animations`/`improve-animations`, and `remove-animations`).
- **Upstream Installation**: `npx skills add emilkowalski/skills` (or target a single skill with `--skill apple-design`).
- **Adopted**: Interruptible motion, 1:1 pointer/gesture tracking, velocity/momentum projection, origin-anchored popovers (`scale 0.96 → 1`), choreography lead/follow discipline, reverse-lookup animation vocabulary glossary, and treating Apple design strictly as interaction principles rather than a mandatory visual theme.

### D. Impeccable
- **Repository**: `https://github.com/pbakaus/impeccable`
- **License**: Apache License 2.0 (see Apache-2.0 attribution notice in `LICENSE`)
- **Purpose**: Anti-AI-slop design vocabulary, context modes (`persuade`, `operate`, `read`, `experience`), and granular critique/refinement commands (`critique`, `audit`, `animate`, `polish`, `harden`, `typeset`, `layout`, `distill`, `overdrive`, `adapt`).
- **Upstream Installation**: `npx impeccable install`
- **Adopted**: Context-mode classification, explicit anti-AI-slop detection, and the structured refinement command workflow integrated inside `skills/anti-ai-slop/SKILL.md`—explicitly preserving `animate` as an Impeccable-style refinement command delegating to `animation-director`, not a duplicate standalone skill folder.

### E. IART Web Animation Skills
- **Repository**: `https://github.com/iart-ai/web-animation-skills`
- **License**: MIT License
- **Purpose**: Production web animation skills covering `gsap-web`, `60fps-animation`, `page-transition-animation`, `accessible-animation`, `micro-interaction`, `svg-animation`, `lottie-animation`, and `glassmorphism`.
- **Upstream Installation**: `npx skills add iart-ai/web-animation-skills` (or Claude Code plugin marketplace).
- **Adopted**: Task-selective implementation patterns across `skills/advanced-web-animation/references/`, compositor-only hygiene in `skills/animation-performance/SKILL.md`, tiered `prefers-reduced-motion` + `prefers-reduced-transparency` in `skills/accessible-motion/SKILL.md`, and Next.js App Router exit-transition awareness—strictly on-demand, never forced as automatic project dependencies.

### F. Imperfect Doodles
- **Repository**: `https://github.com/072777/imperfect-doodles`
- **License**: MIT License
- **Purpose**: Relaxed, intentionally imperfect hand-drawn UI, icons, and illustrations skill (`SKILL.md`, `README.md`, `LICENSE`).
- **Upstream Installation**: Clone or copy `SKILL.md` into your agent's skills folder.
- **Adopted**: Distilled strictly as the opt-in visual preset `styles/hand-drawn/STYLE.md` (explicitly gated so it is never applied automatically unless requested).

### G. WebGL Fluid Background
- **Repository**: `https://github.com/tkabalin/WebGL-Fluid-Background` (adapted from PavelDoGreat's `WebGL-Fluid-Simulation`)
- **License**: MIT License
- **Purpose**: Pointer- and touch-responsive 100vh WebGL Navier-Stokes fluid canvas background for websites (`index.html` and fluid simulation script).
- **Upstream Installation**: `git clone https://github.com/tkabalin/WebGL-Fluid-Background.git` and serve via a local dev server.
- **Adopted**: Integrated strictly as an opt-in reference inside `skills/advanced-web-animation/references/webgl.md` and `styles/immersive/STYLE.md`, augmented with mandatory DPR capping, `IntersectionObserver` pausing, WebGL context-loss disposal, mobile step-down, and `prefers-reduced-motion` static fallbacks.

### H. Social Media Ad Design Skill
- **Repository**: `https://github.com/Devilkil/social-media-ad-design-skill`
- **License**: MIT License
- **Purpose**: Agency-level creative direction, concept exploration (6–10 distinct directions), visual tension moves, and structured critique (`SKILL.md`).
- **Upstream Installation**: Clone or install as an Agent Skill per upstream README.
- **Adopted**: Used strictly as an auxiliary ideation reference inside `skills/creative-direction/SKILL.md` (concept multiplicity, tension moves, *"A beautiful layout without an idea is decoration; an idea without craft is a pitch slide"*), not as a primary UI layout dependency.

### I. Motion Graphics Skills
- **Repository**: `https://github.com/iart-ai/motion-skills`
- **License**: MIT License
- **Purpose**: Programmatic motion graphics and video production skills (Remotion, Manim, explainers, social video clips).
- **Upstream Installation**: `npx skills add iart-ai/motion-skills`
- **Adopted**: Documented in `skills/animation-director/SKILL.md` and `docs/architecture.md` as an optional companion extension when teams need pre-rendered video/motion-graphics assets—explicitly distinguished from interactive runtime frontend UI animation.

### J. Official Motion Documentation
- **Documentation**: `https://motion.dev/docs/animate`
- **Publisher**: Motion (formerly Framer Motion)
- **Purpose**: Authoritative API reference for `animate()`, `spring()`, timeline sequence arrays, `stagger()`, `scroll()`, SVG & CSS variable animation, playback controls, gestures, and View Transitions.
- **Upstream Installation**: `npm install motion` (supports Vanilla JS, React via `motion/react`, and Vue).
- **Adopted**: Used to author up-to-date API patterns inside `skills/advanced-web-animation/references/motion.md` and `examples/animation-patterns/motion-plans-and-snippets.md`.
