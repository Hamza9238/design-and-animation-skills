---
name: accessible-motion
description: Accessibility-first motion engineering with tiered prefers-reduced-motion fallbacks, prefers-reduced-transparency support for glassmorphism, WCAG 2.2 motion criteria, and vestibular safety. Use on every project that includes animations, transitions, scroll effects, or translucent UI materials.
license: MIT
compatibility: Framework-independent Agent Skill for CSS, JavaScript, React/Motion, GSAP, SVG, Lottie, and WebGL.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: accessibility
---

# Accessible Motion Engineering

Motion must **never** cause vestibular discomfort, block access to content, hide text if scripts fail, or prevent a user from completing a task.

## Tiered `prefers-reduced-motion` Strategy

Do **not** treat `prefers-reduced-motion: reduce` as a lazy nuclear kill-switch that breaks state visibility or hides animated content at `opacity: 0`. Apply a **three-tier degradation model**:

| Tier | Motion Category | Under `prefers-reduced-motion: reduce` |
| --- | --- | --- |
| **Tier 1: Vestibular Triggers** | Parallax, scroll-linked zooms, pinning, 3D camera pans, large horizontal slides, spinning/bouncing loops, WebGL fluid backgrounds | **Remove completely**. Render crisp static layout, instant scroll, static poster/gradient fallback. |
| **Tier 2: Spatial UI Transitions** | Modal slide/scale, drawer sweep, accordion movement, staggered card lifts, route wipes | **Replace movement with instant swap or gentle opacity-only dissolve** (`<= 120–150ms`, zero `translate`/`scale`/`rotate`). |
| **Tier 3: Functional Progress & Feedback** | Loading indicators, focus ring transitions, subtle hover color shifts, copy-success checkmark, determinate progress bars | **Preserve clarity** via clean color/opacity/text cues so users still understand system state immediately. |

## Mandatory CSS Safety Baseline

Include a clean reduced-motion block in global tokens/styles AND handle JS-driven animations explicitly:

```css
@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto !important;
  }

  /* Soften transitions to crisp opacity/color cues without spatial motion */
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

*Better yet, design component-level `@media (prefers-reduced-motion: no-preference)` opt-ins for movement transforms so intentional `120ms` opacity/color feedback remains smooth while all motion is cleanly absent under `reduce`.*

## JavaScript & Library Reduced-Motion Integration

- **Vanilla JS / CSS**: Query `window.matchMedia("(prefers-reduced-motion: reduce)")` and subscribe to its `change` event so toggling OS settings updates live without reload.
- **Motion.dev (React)**: Wrap the root layout in `<MotionConfig reducedMotion="user">`.
- **GSAP**: Gate all movement/ScrollTrigger code inside `gsap.matchMedia().add("(prefers-reduced-motion: no-preference)", ...)`.
- **Lottie**: Stop on a meaningful static keyframe (`goToAndStop(restingFrame, true)`)—never render an invisible empty box.
- **WebGL / Video Backgrounds**: Do not initialize WebGL loops or autoplay background videos; display a high-craft static poster/gradient instead.

## `prefers-reduced-transparency` (Glassmorphism Fallback)

Whenever using frosted glass (`backdrop-filter: blur(...)` + translucent surface fills), always support users who disable transparency for visual clarity:

```css
.glass-nav {
  background: color-mix(in srgb, var(--color-surface) 78%, transparent);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--color-border);
}

@media (prefers-reduced-transparency: reduce) {
  .glass-nav {
    background: var(--color-surface);
    backdrop-filter: none;
  }
}
```

## WCAG 2.2 Motion Criteria Checklist

- **2.2.2 Pause, Stop, Hide**: Any auto-playing animation, ticker, marquee, or video lasting `> 5s` must provide a visible, keyboard-accessible Pause/Stop control.
- **2.3.1 Three Flashes or Below Threshold**: Zero rapid strobing or high-contrast flashing (`> 3 Hz`).
- **2.3.3 Animation from Interactions**: Honor `prefers-reduced-motion` for all non-essential motion triggered by scroll or pointer interaction.
- **2.5.1 Pointer Gestures & 2.5.4 Motion Actuation**: Never require drag-only swipes or device-tilt/shake without standard clickable/keyboard alternatives.
- **Never Gate Content Behind Scroll Animation**: If a scroll observer never fires or JS fails, every heading, paragraph, image, and button must still be visible and readable.
