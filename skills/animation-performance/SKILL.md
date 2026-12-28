---
name: animation-performance
description: Performance-oriented web motion engineering ensuring compositor-only animations, zero layout thrashing, disciplined will-change usage, strict lifecycle cleanup, interruptible retargeting, device fallbacks, and honest frame-rate measurement. Use whenever authoring, optimizing, or auditing frontend animations.
license: MIT
compatibility: Framework-independent Agent Skill for CSS, Web Animations API, Motion.dev, GSAP, SVG, Canvas, and WebGL.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: performance
---

# Animation Performance & Safety

Never sacrifice responsiveness, battery life, or layout stability for visual spectacle. Smooth motion comes from respecting the browser's rendering pipeline (`Style → Layout → Paint → Composite`).

## 1. Stick to Compositor-Only Properties

Animate properties the GPU compositor handles off the main thread whenever possible:

- **Preferred (Compositor)**: `transform` (`translate3d`, `scale`, `rotate`), `opacity`, `clip-path`, `filter` *(sparingly on small elements)*.
- **Avoid animating directly (Triggers Layout/Reflow every frame)**: `width`, `height`, `top`, `left`, `right`, `bottom`, `margin`, `padding`, `font-size`, `border-width`.
- **Smart substitutions**:
  - Expanding height? Use `grid-template-rows: 0fr → 1fr` for short accordions, or FLIP (`transform: scaleY` / `gsap/Flip` / Motion `layout`) for complex surfaces.
  - Sliding drawers/menus? Animate `transform: translateX(...)`, never `left: -300px → 0`.
  - Progress bars? Animate `transform: scaleX(0 → 1)` with `transform-origin: left`, never `width: 0% → 100%`.

## 2. Prevent Layout Thrashing

Never interleave DOM reads (`offsetHeight`, `getBoundingClientRect()`, `scrollTop`) and DOM writes (`style.transform = ...`) inside a loop or `requestAnimationFrame` callback. Batch **all** reads first, then batch **all** writes—or use `ResizeObserver` / `IntersectionObserver` instead of scroll polling.

## 3. Responsible `will-change` Discipline

- **NEVER** apply `* { will-change: transform; }` or put `will-change` permanently on dozens of cards—each promoted layer allocates dedicated GPU texture memory and can crash mobile tabs.
- Apply `will-change: transform, opacity` **only** to the 1–3 elements actively animating during a heavy gesture or pinned transition, and remove it once the animation settles.

## 4. Cleanup & Leak Prevention (Mandatory)

Every SPA component or page module must tear down all animation resources on unmount:

- Cancel `requestAnimationFrame` loops (`cancelAnimationFrame(id)`).
- Stop WAAPI / Motion controls (`controls.stop()`).
- Revert GSAP contexts & matchMedia (`ctx.revert()`, `mm.revert()`).
- Disconnect `IntersectionObserver`, `ResizeObserver`, and `MutationObserver`.
- Remove `scroll`, `resize`, `pointermove`, and `visibilitychange` listeners (use `{ passive: true }` on scroll/touch listeners!).
- Dispose WebGL renderers/buffers and Lottie instances.
- Guard against React StrictMode double-mount creating duplicate timelines or overlapping ScrollTriggers.

## 5. Interruptibility & Idle Discipline

- **Interruptible by default**: If a user hovers in/out rapidly or taps a drawer mid-close, animate from the **current** computed state rather than restarting from `0` (CSS transitions and Motion springs handle this naturally; avoid uninterruptible CSS `@keyframes` on interactive toggles).
- **No uncontrolled infinite animations**: Pause ambient loops when scrolled out of view (`IntersectionObserver`) and when `document.hidden === true`.

## 6. Device Fallbacks & Honest Measurement

- **Graceful degradation**: Step down heavy `backdrop-filter` blurs, parallax, and WebGL canvases on touch/low-power devices or when `prefers-reduced-motion` / `prefers-reduced-transparency` is active.
- **Honest Verification Rule**: **NEVER** claim an animation "runs at a locked 60fps" or "120fps" unless you actually profiled it (Chrome DevTools Performance panel, FPS meter, or Playwright trace showing dropped-frame metrics). If unmeasured, state explicitly that performance best practices were applied and recommend profiling on target hardware.
