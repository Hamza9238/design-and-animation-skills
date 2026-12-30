---
description: Add or improve UI animations and transitions by desired feel while ensuring performance, interruptibility, and reduced-motion safety.
argument-hint: "[feel or target, e.g. Apple-style smooth motion or fix janky drawer]"
---

# `/animate` — Add or Improve Animations (Mode 3)

Follow `skills/frontend-design-orchestrator/SKILL.md` (**Mode 3: Add or improve animations**):

1. Inspect the repository first (`python tools/inspect-frontend.py --path .`) to detect installed animation packages (`motion`, `framer-motion`, `gsap`, `three`, `lottie`, `lenis`) and lock backend files out of bounds. Never install overlapping animation libraries.
2. Confirm the desired animation feel from the 8 styles + intensity (`subtle` | `balanced` | `expressive`) in plain English (`skills/animation-director/SKILL.md`)—never quiz beginners on library names.
3. Write a concise **Stage A Motion Plan** before code, then select the smallest fitting technology in **Stage B** (`Pure CSS` when simple, or the host project's existing animation library) using `skills/advanced-web-animation/SKILL.md`.
4. Enforce `skills/animation-performance/SKILL.md` (compositor-only `transform`/`opacity`, interruptible retargeting, unmount cleanup) and `skills/accessible-motion/SKILL.md` (tiered `prefers-reduced-motion` and `prefers-reduced-transparency`).
5. Never claim 60fps without actual DevTools/browser profiling, and emit the Frontend-Only Verification Report on existing projects.
