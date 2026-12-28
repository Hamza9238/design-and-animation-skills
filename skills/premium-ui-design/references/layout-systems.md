# Layout Systems & Intentional Responsive Architecture

## Core Grid Foundations

Choose a grid structure matched to the screen's purpose:

- **Marketing & Editorial (12-column fluid grid)**: `max-width: 1200px–1360px`, generous outer gutter (`clamp(1rem, 4vw, 3rem)`), `24px–32px` column gap. Break symmetry intentionally (`7/5`, `5/7`, `8/4`, or offset `col-start-2 col-span-10`) rather than endless `6/6` splits.
- **Reading & Documentation**: Constrain prose column to `60ch–72ch` (`~680px–760px`) flanked by a quiet left navigation rail (`240px–264px`) and optional right on-page TOC (`200px–220px`) on desktop.
- **Application / Dashboard Shell**: Collapsible sidebar (`240px–260px`, icon rail `64px–72px`), sticky `56px–64px` top header with breadcrumbs + global actions, and a fluid main canvas (`minmax(0, 1fr)` — **always** use `minmax(0, 1fr)` so wide charts/tables never blow out CSS Grid tracks!).

## Container Queries Over Viewport Guesswork

A card placed inside a 3-column grid or next to a sidebar needs to respond to its *container* width, not only `window.innerWidth`:

```css
.card-slot {
  container-type: inline-size;
}

@container (min-width: 420px) {
  .metric-card {
    display: grid;
    grid-template-columns: 1fr auto;
    align-items: end;
  }
}
```

## Intentional Mobile Composition (Not Shrunk Desktop)

Design `360px` and `390px` viewports as first-class layouts:

1. **Reorder for thumb reach & task priority**: Put the core value, status, or primary action immediately visible without scrolling past 3 decorative banners.
2. **Replace hover-dependent controls**: Any action revealed only on `:hover` (e.g., row edit/delete buttons) must have an explicit touch-accessible trigger or overflow menu on touch devices (`@media (hover: none)`).
3. **Convert desktop modals to bottom sheets** on mobile where one-handed dismissal feels natural, respecting `env(safe-area-inset-bottom)`.
4. **Prevent sticky-element suffocation**: Never stack a sticky promo bar + sticky nav + sticky filter bar + sticky bottom CTA so only 40% of a `390×844` screen remains readable.
5. **Prevent horizontal scroll traps**: Audit `overflow-x: clip` (prefer `clip` over `hidden` so `position: sticky` still works!) and ensure long URLs/IDs use `overflow-wrap: anywhere` or `truncate` with full-text access.

## Breakpoint Reference Scale

| Viewport | Typical Context | Layout Adaptation |
| --- | --- | --- |
| `360px` | Compact Android / narrow mobile | Single column, full-width CTAs, zero clipping, `16px` safe padding |
| `390px` | Modern mobile portrait | Drawer/bottom-bar nav, stacked or horizontal-scroll filter pills |
| `768px` | Tablet portrait | 2-column grids, collapsible rail or compact topbar, comfortable forms |
| `1024px` | Laptop / tablet landscape | Persistent sidebar or 12-col editorial grid, split panes appear |
| `1440px` | Desktop standard | Full workspace density, generous gutters, capped max-width so lines never stretch edge-to-edge |
