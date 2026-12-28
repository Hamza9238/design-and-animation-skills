# Motion Principles & Animation Vocabulary

Grounded in design-engineering craft (inspired by Apple's *Designing Fluid Interfaces* and Emil Kowalski's motion engineering principles), adapted as framework-independent web principles—never a mandatory visual look.

## 6 Core Fluid-Interface Principles

1. **Interruptibility Is Mandatory**: Users change their minds mid-click, mid-hover, and mid-scroll. Animations must **retarget from their current interpolated value** rather than snapping back to start or blocking input until completion. Springs excel here because velocity carries over smoothly.
2. **Spatial Continuity**: Elements should appear from where they live conceptually. A dropdown scales from its trigger (`transform-origin: top left` or anchor edge); a drawer slides from the viewport edge; a detail panel expands from its card—never teleporting randomly from off-screen.
3. **1:1 Direct Manipulation & Momentum Projection**: During drag/swipe gestures (drawers, bottom sheets, carousels), the element tracks the pointer/finger at 1:1 with gentle rubber-band resistance beyond bounds. On release, use **release velocity** to project whether the element snaps open or dismisses—not only static distance thresholds.
4. **Origin & Scale Discipline**: Popovers and modals should enter from `scale(0.95–0.97)` + `opacity: 0` (never `scale(0)` which feels cartoonish and flies across too many pixels). Always set `transform-origin` toward the triggering button.
5. **Frequency Dictates Restraint**: An action performed 100 times a day (opening a command palette, toggling a checkbox, switching tabs) must be **fast and quiet** (`100–180ms`, zero bounce). Reserve richer choreography (`400–650ms`) for low-frequency moments (first hero reveal, empty-to-populated onboarding milestone).
6. **Never Block User Input**: Disable `pointer-events` only on exiting elements (`pointer-events: none` while fading out) so users can immediately click what is underneath.

## Animation Vocabulary (Reverse-Lookup Glossary)

Use exact motion terms when writing Stage A Motion Plans so intent is unambiguous:

| Plain-Language Description | Exact Term | Typical Implementation |
| --- | --- | --- |
| Popover/modal scales subtly from trigger | **Origin-anchored pop-in** | `scale(0.96 → 1)` + `opacity(0 → 1)` with `transform-origin` at anchor |
| Highlight pill slides smoothly between tabs | **Shared-element indicator** | Motion `layoutId` or CSS FLIP `transform` calculation |
| Text rises cleanly out of an invisible line | **Masked line reveal** | Wrapper `overflow: hidden`; inner `translateY(100% → 0%)` |
| List items cascade in one after another | **Staggered reveal** | `stagger(0.04–0.06)` capped at ~6 visible items |
| Card responds slightly as cursor nears button | **Magnetic hover** | Small damped pointer offset (`±4–8px`) reset on mouseleave |
| Sheet slows when dragged past its limit | **Rubber-banding** | Logarithmic/asymptotic damping past max bound |
| Swipe flick completes dismissal naturally | **Velocity projection** | Compare `offset + velocity * factor` against dismiss threshold |
| Element morphs cleanly between two DOM positions | **FLIP transition** | First–Last–Invert–Play via GSAP `Flip` or Motion `layout` |
| Button compresses slightly on click | **Tactile press** | `transform: scale(0.97)` on `:active` (`80–120ms`) |
| Page swaps smoothly keeping hero image continuous | **Shared View Transition** | `document.startViewTransition()` + matching `view-transition-name` |
