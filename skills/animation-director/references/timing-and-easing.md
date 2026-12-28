# Timing, Easing Curves & Spring Presets

Bad timing and generic default CSS `ease` / `linear` curves are what make animations feel robotic or sluggish.

## Duration Budgets by Interaction Scale

| Category | Duration Range | Examples |
| --- | --- | --- |
| **Instant tactile** | `80–120ms` | Button `:active` press, checkbox fill, icon hover tint |
| **Micro UI** | `140–220ms` | Hover transitions, tooltips, dropdown open, tab indicator slide, toggle thumb |
| **Overlay / Surface** | `200–320ms` | Modal enter, drawer slide-in, accordion expand, toast enter |
| **Exit / Dismiss** | `120–200ms` | Always **20–30% faster** than the corresponding enter—get out of the user's way |
| **Macro / Editorial** | `400–680ms` | Hero masked text reveal, full-bleed showcase entry, page transition |

*Rule of thumb*: If a frequent UI transition feels "noticeable", it is usually 50–100ms too slow.

## Production Cubic-Bezier Curves

Never use CSS `linear` for UI movement (reserve `linear` strictly for continuous spinners, progress scrubbers, or color/opacity fades tied 1:1 to scroll).

```css
:root {
  /* Decisive UI entrance — fast departure, smooth settle (best general-purpose UI ease) */
  --ease-out-quart: cubic-bezier(0.25, 1, 0.5, 1);

  /* Crisp Apple/editorial settle — slightly snappier start, silky landing */
  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);

  /* Element moving within the screen (tab indicator, drawer reposition) */
  --ease-in-out-cubic: cubic-bezier(0.65, 0, 0.35, 1);

  /* Fast exit leaving the viewport */
  --ease-in-quad: cubic-bezier(0.55, 0.085, 0.68, 0.53);

  /* Subtle spring-like CSS overshoot (use sparingly in Style 3 Playful) */
  --ease-spring-soft: cubic-bezier(0.34, 1.4, 0.64, 1);
}
```

### When to Choose Each Curve
- **Entering screen / opening overlay** → `ease-out` (`--ease-out-quart` or `--ease-out-expo`): feels immediately responsive because peak speed happens right when the user clicks.
- **Moving between two on-screen positions** → `ease-in-out` (`--ease-in-out-cubic`): smooth acceleration and deceleration like a physical object.
- **Exiting / closing** → fast `ease-out` or subtle `ease-in` at shorter duration (`140–180ms`). Never use slow `ease-in` on enters—it feels laggy.

## Spring Physics Presets (Motion.dev / Physics Engines)

Springs feel alive because they preserve velocity across interruptions and don't force artificial fixed durations:

| Preset | Parameters | Feel & Use Case |
| --- | --- | --- |
| **Snappy UI** | `{ type: "spring", stiffness: 500, damping: 35, mass: 1 }` | Switches, tab indicators, command palette, tooltips |
| **Fluid Apple-like** | `{ type: "spring", stiffness: 360, damping: 32, mass: 1 }` | Drawers, sheets, shared-layout cards, modals |
| **Gentle Editorial** | `{ type: "spring", stiffness: 220, damping: 28, mass: 1 }` | Large showcase panels, image lightbox transitions |
| **Playful Bounce** | `{ type: "spring", stiffness: 420, damping: 18, mass: 0.9 }` | Style 3 consumer reactions, badge pops *(never on forms/tables)* |
| **Duration-based Spring** | `{ type: "spring", duration: 0.35, bounce: 0.15 }` | Predictable visual settle with subtle organic feel (Motion.dev) |
