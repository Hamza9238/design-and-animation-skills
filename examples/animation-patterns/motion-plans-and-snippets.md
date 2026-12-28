# Example Animation Patterns: Stage A Plans & Production Snippets

Demonstrates the two-stage workflow (`animation-director` Stage A → `advanced-web-animation` Stage B) with compositor-only properties, interruptibility, cleanup, and tiered `prefers-reduced-motion`.

---

## Example 1: Tactile Button & Origin-Anchored Popover (Pure CSS — Zero JS Library)

**Stage A Motion Plan**:
- *What & Why*: Button `:active` press confirms click; popover scales from trigger to maintain spatial continuity.
- *Timing*: Press `90ms`, popover enter `200ms` (`--ease-out-expo`), popover exit `140ms`.
- *Interruption*: CSS transitions retarget smoothly from mid-flight values on rapid toggle.
- *Reduced Motion*: Popover switches to instant opacity swap with zero scale/translate.

```css
:root {
  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
}

.btn {
  transition: background-color 140ms var(--ease-out-expo), transform 90ms var(--ease-out-expo);
}
.btn:active:not(:disabled) {
  transform: scale(0.975);
}

.popover {
  transform-origin: top right;
  opacity: 0;
  transform: scale(0.96) translateY(-4px);
  pointer-events: none;
  transition: opacity 140ms ease, transform 140ms ease;
}
.popover[data-open="true"] {
  opacity: 1;
  transform: scale(1) translateY(0);
  pointer-events: auto;
  transition: opacity 200ms var(--ease-out-expo), transform 200ms var(--ease-out-expo);
}

@media (prefers-reduced-motion: reduce) {
  .btn:active:not(:disabled) {
    transform: none;
  }
  .popover,
  .popover[data-open="true"] {
    transform: none;
    transition: opacity 100ms ease;
  }
}
```

---

## Example 2: Interruptible Spring Modal & Shared Tab Pill (Motion.dev — Style 1)

```tsx
import { AnimatePresence, MotionConfig, motion } from "motion/react";

const FLUID_SPRING = { type: "spring" as const, stiffness: 380, damping: 32 };

export function ModalShell({ open, onClose, title, children }: {
  open: boolean; onClose: () => void; title: string; children: React.ReactNode;
}) {
  return (
    <MotionConfig reducedMotion="user">
      <AnimatePresence>
        {open && (
          <motion.div
            className="modal-backdrop"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.16 }}
            onClick={onClose}
          >
            <motion.div
              role="dialog"
              aria-modal="true"
              aria-label={title}
              className="modal-surface"
              initial={{ opacity: 0, scale: 0.96, y: 8 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.98, y: 4, transition: { duration: 0.14 } }}
              transition={FLUID_SPRING}
              onClick={(e) => e.stopPropagation()}
            >
              {children}
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </MotionConfig>
  );
}
```

---

## Example 3: Desktop-Only ScrollTrigger Showcase with Automatic Cleanup (GSAP — Style 2)

```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

export function initProductChapter(rootEl) {
  const mm = gsap.matchMedia();

  // Desktop + motion-enabled: pinned chapter with gentle scrub
  mm.add("(min-width: 1024px) and (prefers-reduced-motion: no-preference)", () => {
    const ctx = gsap.context(() => {
      gsap.timeline({
        scrollTrigger: {
          trigger: ".acoustic-stage",
          start: "top top",
          end: "+=160%",
          pin: true,
          scrub: 0.5,
          anticipatePin: 1,
        },
      })
        .fromTo(".layer-driver", { yPercent: 12, opacity: 0 }, { yPercent: 0, opacity: 1 })
        .fromTo(".layer-enclosure", { scale: 0.96, opacity: 0 }, { scale: 1, opacity: 1 }, "<0.25");
    }, rootEl);
    return () => ctx.revert();
  });

  // Mobile (<1024px) & reduced-motion: zero pinning, crisp static layout immediately readable
  return () => mm.revert();
}
```
