# Motion Choreography

Choreography decides what moves first, what overlaps, what follows, and—most importantly—**what stays completely still** so the viewer has a stable visual anchor.

## The Choreography Rules

1. **One Focal Lead Per Beat**: When a section or dialog enters, the primary subject leads (e.g., modal container or hero headline). Supporting elements follow `40–80ms` later with overlap—never finish one entire animation before starting the next (causes robotic sequential sluggishness).
2. **Keep Structural Anchors Static**: Persistent navigation bars, sidebars, page backgrounds, and footer baselines should normally stay anchored so content transitions feel grounded rather than seasick.
3. **Cap Total Stagger Duration**:
   - Individual item stagger gap: `30–60ms`.
   - Maximum total stagger spread across a visible group: **~300–400ms**. If a table or gallery has 24 items, animate only the first `6–8` visible items or use a logarithmic stagger (`min(i * 0.04, 0.32)`) so item #24 doesn't appear two seconds late.
4. **Match Direction to Relationship**:
   - Stepped wizard forward → new step enters subtly from right (`+16px`), old exits left (`-16px`). Backward → mirror direction.
   - Modal/dialog → backdrop fades (`160ms`), surface pops slightly (`scale 0.97 → 1`, `220ms`), inner content remains stable (don't animate every input inside a modal separately).
   - Drawer → backdrop fades while drawer slides smoothly from its edge (`260ms` enter, `180ms` exit).
5. **Hero Entrance Sequence (Balanced Marketing Example)**:
   - `t = 0ms`: Navigation is already settled (no annoying nav drop-in that delays clicks).
   - `t = 0ms`: Primary display headline reveals (`450–550ms`, `--ease-out-expo`).
   - `t = 80ms`: Supporting lead paragraph + primary CTA enter subtly (`translateY: 12px → 0`, `400ms`).
   - `t = 140ms`: Focal product demo / hero visual settles (`scale: 0.985 → 1`, `opacity: 0 → 1`, `550ms`).
   - Total time to full interactive calm: **<= 700ms**. Never trap visitors behind a 3-second intro preloader.

## Auditing Bad Choreography

Flag and fix these immediately during motion review:
- Every card, heading, badge, and paragraph sliding in from four different directions (left, right, up, zoom).
- Below-the-fold scroll reveals re-triggering backwards every time the user scrolls slightly up and down (prefer `once: true` for standard content reveals; reserve scrubbed reversibility for intentional Style 2 scroll storytelling).
- Elements animating while off-screen or delaying interaction on buttons.
