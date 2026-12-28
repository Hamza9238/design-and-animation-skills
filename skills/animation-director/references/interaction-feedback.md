# Interaction Feedback & Gesture Engineering

Micro-interactions bridge human intent and system state. When tuned properly, users barely notice the animation consciously—they simply feel that the product is responsive and trustworthy.

## Button & Control Feedback

- **Hover** (`@media (hover: hover)`): Crisp surface/border/color shift (`140ms`). Avoid huge upward jumps (`translateY(-6px)`) on dense UI buttons—subtle `1px` or tonal contrast reads cleaner.
- **Active / Press**: `transform: scale(0.975)` (`90ms`) gives instant physical click confirmation. Never scale full-width hero cards or huge containers on click (it distorts text badly); restrict press scale to compact controls (`<= 280px` wide).
- **Loading Transition**: Crossfade button label to spinner while preserving exact button width (`min-width`) and disabling repeat clicks cleanly.
- **Toggle / Segmented Control**: Slide the active thumb via `transform: translateX(...)` (or Motion `layoutId`) with a snappy spring (`stiffness: 500, damping: 35`).

## Hover Intent & Anti-Flicker

- **Tooltips**: Wait `200–300ms` before opening the first tooltip so casual cursor sweeps don't trigger visual noise; once one tooltip is open in a toolbar, skip the delay (`0ms`) when moving to adjacent buttons.
- **Submenus / Dropdowns**: Keep hover bridges clean or prefer click-triggered menus for accessibility and touch parity.
- **Touch Guard**: Always wrap pointer hover animations inside `@media (hover: hover) and (pointer: fine)` so touch taps don't leave stuck hover states.

## Gesture-Driven Drawers, Sheets & Carousels

1. **Threshold + Velocity**: Dismiss a bottom sheet if dragged past `35%` of its height **OR** flicked downward faster than `500px/s`.
2. **Axis Lock**: Detect drag direction within the first `8–10px` so vertical scrolling inside a sheet never accidentally fights horizontal swipe gestures (and vice versa).
3. **Rubber-Band Clamping**: Beyond the open resting edge, damp excess drag (`drag * 0.2`) so the sheet resists smoothly instead of tearing away from the viewport edge.
4. **Always Provide Non-Gesture Controls**: Every swipeable drawer, carousel, or dismissible toast must also provide clickable buttons and keyboard support (`Esc`, Arrow keys) for WCAG 2.5.1 (Pointer Gestures) compliance.

## Form & State-Change Feedback

- **Validation Error**: Smoothly expand inline error message below the input (`160ms`) and focus border to `--color-danger`. Keep any subtle error nudge (`±4px`) disabled under `prefers-reduced-motion`.
- **Optimistic Save / Copy Feedback**: Swap copy icon to checkmark with quick scale/opacity crossfade (`150ms`), announce `"Copied"` via `aria-live="polite"`, and restore after `1800ms`.
- **Toasts**: Slide cleanly from the nearest edge (`12px` + opacity, `220ms`), stack neatly using layout transitions, pause auto-dismiss timer while hovered or focused, and dismiss quickly (`150ms`).
