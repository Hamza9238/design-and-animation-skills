---
name: advanced-web-animation
description: Implementation patterns for Motion.dev, GSAP, ScrollTrigger, SVG animations, Lottie/dotLottie, native View Transitions, and opt-in WebGL/Three.js scenes. Inspects existing project dependencies first to avoid overlapping animation libraries. Use after animation-director Stage A when advanced web motion engineering is required.
license: MIT
compatibility: Framework-independent Agent Skill for JavaScript, TypeScript, React, Next.js, Vue, Svelte, and Astro. Pair with animation-performance and accessible-motion.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: motion-engineering
---

# Advanced Web Animation Engineering

Implement sophisticated, production-safe web animations using the **exact** minimal engine warranted by the project's existing stack and the Stage A Motion Plan from [animation-director](../animation-director/SKILL.md).

## Dependency Hygiene Rule (Check First!)

Before importing or suggesting any animation package:

1. Run `python tools/inspect-frontend.py --path .` (or inspect `package.json`).
2. **Reuse what is already installed**:
   - Project already has `motion` or `framer-motion` → use it for springs, gestures, layout, and simple scroll links instead of adding GSAP.
   - Project already has `gsap` → use it for timelines, ScrollTrigger, Flip, and SplitText instead of adding Motion.dev.
   - Project has no animation library and only needs hover/focus/modal/accordion/tabs → use **Pure CSS** (`transition`, `@keyframes`, `@starting-style`, CSS View Transitions) with zero added JS weight!
3. **Never stack overlapping engines** (e.g., do not install `framer-motion` + `gsap` + `animejs` + `aos` in one codebase).
4. **Always enforce cleanup and reduced motion**: Every code snippet must tear down animations/observers/WebGL contexts on unmount and honor `prefers-reduced-motion: reduce`.

## Progressive-Disclosure Reference Map

Load **only** the reference matching the chosen technology:

| Need | Reference File |
| --- | --- |
| `animate()`, springs, timeline sequences, `stagger()`, `scroll()`, SVG/CSS vars, React `motion/react`, gestures | [references/motion.md](references/motion.md) |
| GSAP timelines, `gsap.context()`, `SplitText`, `Flip`, Lenis smooth-scroll sync | [references/gsap.md](references/gsap.md) |
| Scroll-linked timelines, pinning, horizontal scroll scenes, `gsap.matchMedia()` | [references/scrolltrigger.md](references/scrolltrigger.md) |
| Stroke draw-on, path morphing, motion-along-path, animated SVG icons & logos | [references/svg.md](references/svg.md) |
| Lottie / dotLottie lazy loading, playback controls, theme color mapping | [references/lottie.md](references/lottie.md) |
| Native View Transitions API, shared elements, Next.js / SPA route transitions | [references/view-transitions.md](references/view-transitions.md) |
| Opt-in Three.js / R3F, shaders, WebGL Fluid Background, DPR caps & mobile fallbacks | [references/webgl.md](references/webgl.md) |

## Non-Negotiable Engineering Checks

- Animate compositor-friendly `transform`, `opacity`, and `clip-path` (avoid `top`/`left`/`width`/`height` layout thrash).
- Verify unmount cleanup (`controls.stop()`, `gsap.context().revert()`, `cancelAnimationFrame`, `renderer.dispose()`).
- Verify reduced-motion paths via [accessible-motion](../accessible-motion/SKILL.md) and performance hygiene via [animation-performance](../animation-performance/SKILL.md).
- Confirm all existing backend/API/form integrations remain untouched via [frontend-preservation](../frontend-preservation/SKILL.md).
