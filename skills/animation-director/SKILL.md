---
name: animation-director
description: Two-stage motion design and engineering director. Offers mandatory selection across 8 animation styles plus intensity calibration, builds a structured Stage A Motion Plan before code, and picks the smallest fitting implementation technology in Stage B without installing overlapping animation libraries. Use whenever adding, designing, or auditing frontend motion.
license: MIT
compatibility: Framework-independent Agent Skill for CSS, Motion.dev, GSAP, Three.js/R3F, SVG, Lottie, and View Transitions. Always pair with animation-performance and accessible-motion.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: motion-design
---

# Animation Director

Motion should clarify spatial relationships, confirm user intent, and reinforce brand temperament—never decorate every paragraph with identical fade-ups.

## Mandatory Animation Style Selection (Experience First, Libraries Hidden)

**Never** ask beginners to choose between GSAP ScrollTrigger, Motion.dev, CSS WAAPI, or Three.js. Ask **what feel and experience** they want from the **8 animation styles** below (or accept `"Surprise me"`), then silently choose the smallest fitting technology in Stage B. If an experienced developer explicitly specifies a library (e.g., *"Use Motion.dev only"*), honor it directly.

Before writing significant animations, present the **8 animation styles** (detailed in [references/motion-styles.md](references/motion-styles.md)) and let the user select:

- **1 Primary Style** (from Styles 1–8)
- **Optional 1 Secondary Style** (e.g., *Cinematic Scroll Storytelling* primary + *Functional Micro-interactions* secondary)
- **Intensity**: `subtle` | `balanced` *(default)* | `expressive`

| # | Animation Style | Best Fit |
| --- | --- | --- |
| 1 | **Apple-inspired Fluid Motion** | Premium product sites, SaaS apps, dashboards, tactile web apps |
| 2 | **Cinematic Scroll Storytelling** | Product launches, agencies, portfolios, narrative marketing |
| 3 | **Playful & Expressive** | Consumer apps, creative platforms, lifestyle & friendly brands |
| 4 | **Editorial & Kinetic Typography** | Publications, portfolios, editorial sites, luxury/fashion |
| 5 | **Minimal & Subtle** | Enterprise apps, fintech, healthcare, data dashboards, docs |
| 6 | **3D & Immersive** | Creative agencies, gaming, high-end product visualizations *(opt-in)* |
| 7 | **Functional Micro-interactions** | Dashboards, SaaS workspaces, ecommerce, complex forms/menus |
| 8 | **No Motion / Reduced Motion** | Accessibility-first interfaces, ultra-fast operational tools |

> **Important**: Always honor system `prefers-reduced-motion: reduce` regardless of the selected style. Never force 3D effects or pinned scroll scenes onto every element just because an advanced style was chosen.

## Stage A: Motion Design (Plan Before Code)

Write a concise Motion Plan answering all 10 questions before implementing:

1. **What should animate?** (Name the exact elements—leave structural anchors static.)
2. **Why should it animate?** (Spatial continuity, state confirmation, attention guidance, or narrative pacing.)
3. **What triggers it?** (Mount, scroll progress, pointer hover, press, drag gesture, route change, or data update.)
4. **What leads?** (Primary subject or user-manipulated control moves first.)
5. **What follows?** (Supporting copy, secondary chrome, or subtle stagger capped cleanly.)
6. **What runs simultaneously?** (e.g., backdrop fade + modal scale+opacity.)
7. **How do elements enter and exit?** (Exits are ~20–30% faster than enters and move less distance.)
8. **How does user interaction interrupt it?** (Interruptible transitions retarget smoothly from current position—never snap back to `0`.)
9. **How does it adapt on mobile?** (Touch-first interactions, reduced parallax/pinning complexity, no hover-only reveals.)
10. **What happens under `prefers-reduced-motion`?** (Tiered fallback per [accessible-motion](../accessible-motion/SKILL.md).)

## Stage B: Motion Engineering (Minimal Technology Selection)

Inspect `package.json` / installed dependencies **first** (`python tools/inspect-frontend.py --path .`). Never install overlapping animation libraries. Choose the **smallest** tool that cleanly satisfies Stage A:

| Technology | Choose When | Do NOT Use For |
| --- | --- | --- |
| **Pure CSS** (`transition`, `@keyframes`, `@starting-style`) | Simple hover/focus states, press scale, button feedback, subtle opacity/transform swaps, lightweight loaders | Complex interrupted drag physics or scrubbed scroll pins |
| **Motion.dev** (`motion` / `motion/react`) | Spring physics, gesture interactions, layout/shared-element transitions, staggered reveals, React/Vue component mount/unmount (`AnimatePresence`), `scroll()` | Heavy multi-scene pinned ScrollTrigger timelines |
| **GSAP** (`gsap` + `ScrollTrigger` / `Flip` / `SplitText`) | Complex scroll storytelling, pinned sections, horizontal scroll scenes, scrubbed multi-element timelines, advanced text splitting | Basic button hover effects |
| **Three.js / React Three Fiber** *(opt-in)* | Real interactive 3D models, shaders, product visualization, WebGL backgrounds | Standard UI transitions or text reveals |
| **SVG / Lottie** | Animated logos, icon morphs, path draw-ons, lightweight vector illustrations | Page layout transitions |

*Note on Pre-Rendered Motion Graphics*: For creating standalone video assets, explainers, or social video clips (Remotion/Manim), treat that as motion-graphics production (see optional `iart-ai/motion-skills` in [SOURCES.md](../../SOURCES.md))—do not conflate it with interactive frontend UI animation.

## Reference Files (Load On Demand)

- [references/motion-styles.md](references/motion-styles.md) — Detailed specs, parameters, and pairing rules for all 8 styles
- [references/motion-principles.md](references/motion-principles.md) — Fluid interface physics, interruptibility, and Animation Vocabulary glossary
- [references/timing-and-easing.md](references/timing-and-easing.md) — Duration budgets, spring configs, custom cubic-bezier curves
- [references/choreography.md](references/choreography.md) — Lead/follow timing, stagger caps, anchor stability
- [references/interaction-feedback.md](references/interaction-feedback.md) — Press feedback, hover intent, gesture projection, modals/drawers

For implementation code recipes, load [advanced-web-animation](../advanced-web-animation/SKILL.md) plus [animation-performance](../animation-performance/SKILL.md) and [accessible-motion](../accessible-motion/SKILL.md).
