# Motion.dev Implementation Reference

Based on the latest Motion (`motion` for Vanilla JS / Vue, `motion/react` for React — formerly `framer-motion`). Use hardware-accelerated WAAPI-backed animations wherever supported.

## 1. Core `animate()` & Springs (Vanilla JS / Framework-Agnostic)

```js
import { animate, spring, stagger, scroll } from "motion";

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// Tween with custom cubic-bezier
const controls = animate(
  ".card",
  { opacity: [0, 1], y: reducedMotion ? [0, 0] : [14, 0] },
  { duration: reducedMotion ? 0.01 : 0.36, ease: [0.16, 1, 0.3, 1] }
);

// Spring physics (interruptible, natural settle)
animate(
  ".popover",
  { scale: [0.96, 1], opacity: [0, 1] },
  { type: "spring", stiffness: 380, damping: 32 }
);

// Standalone spring generator (useful for CSS linear() or custom physics)
const springEasing = spring({ stiffness: 360, damping: 30 });
```

## 2. Timeline Sequences & Stagger

Pass an array of `[target, keyframes, options]` segments to `animate()`:

```js
const sequence = animate([
  [".hero-title", { opacity: [0, 1], y: [18, 0] }, { duration: 0.45, ease: [0.16, 1, 0.3, 1] }],
  [".hero-lead", { opacity: [0, 1], y: [12, 0] }, { duration: 0.38, at: "-0.28" }],
  [".hero-cta", { opacity: [0, 1], scale: [0.98, 1] }, { duration: 0.3, at: "-0.22" }],
]);

// Playback controls
sequence.pause();
sequence.play();
sequence.reverse();
// Cleanup on unmount: sequence.stop();

// Staggered list (cap visible stagger spread cleanly)
animate(
  ".feature-item",
  { opacity: [0, 1], y: [12, 0] },
  { delay: stagger(0.05, { from: "first" }), duration: 0.35 }
);
```

## 3. Scroll-Linked Progress (`scroll()`)

```js
// Hardware-accelerated scroll progress bar
const stopScroll = scroll(
  animate(".reading-progress", { scaleX: [0, 1] }, { ease: "linear" })
);

// Cleanup when component unmounts
// stopScroll();
```

## 4. SVG & CSS Variables

```js
// Animate CSS custom properties seamlessly
animate(".glow-panel", { "--accent-mix": ["0%", "100%"] }, { duration: 0.6 });

// SVG stroke draw-on (with pathLength="1" set on SVG path)
animate(".logo-path", { strokeDashoffset: [1, 0] }, { duration: 0.9, ease: [0.22, 1, 0.36, 1] });
```

## 5. React Patterns (`motion/react`)

- Always wrap the app root in `<MotionConfig reducedMotion="user">` so transform animations automatically disable for `prefers-reduced-motion: reduce` while opacity transitions stay smooth.
- Use `layoutId` for shared-element tab pills/underlines and `AnimatePresence mode="popLayout"` for clean unmount transitions.
- Use `whileTap={{ scale: 0.97 }}` for tactile buttons and `drag="y"` with `dragConstraints` + velocity check (`info.velocity.y > 500`) for dismissible bottom sheets.
- Prefer `viewport={{ once: true, amount: 0.2 }}` on `whileInView` reveals so content never hides again during reverse scroll.
