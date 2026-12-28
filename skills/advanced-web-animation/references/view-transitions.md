# View Transitions & Route Transitions

Create spatial continuity between pages and UI views without trapping visitors in slow, blocking page loaders.

## 1. Native View Transitions API (Progressive Enhancement)

### Same-Document Transitions (SPAs, Tabs, Filters, Detail Views)

```js
export function navigateWithTransition(updateDom) {
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!document.startViewTransition || reduced) {
    updateDom();
    return;
  }
  document.startViewTransition(() => updateDom());
}
```

### Cross-Document Transitions (Multi-Page Apps, Astro, Static Sites)

```css
@view-transition {
  navigation: auto;
}

::view-transition-old(root) {
  animation: vt-fade-out 180ms cubic-bezier(0.25, 1, 0.5, 1) both;
}

::view-transition-new(root) {
  animation: vt-fade-in 240ms cubic-bezier(0.16, 1, 0.3, 1) both;
}

/* Shared hero element continuity (e.g., product card image -> PDP hero) */
.product-hero-media {
  view-transition-name: product-hero;
}

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation: none !important;
  }
}
```

## 2. SPA / Next.js App Router Pitfalls & Fixes

- **Unique `view-transition-name`**: Never assign the same `view-transition-name` to two simultaneously visible elements on the page—doing so aborts the entire View Transition silently. Only tag the clicked/active card right before transition or use unique IDs (`product-img-42`).
- **Keep Persistent Chrome Stable**: Give persistent navigation bars/sidebars their own `view-transition-name: site-header` so only the main content crossfades while the header stays rock-solid.
- **Next.js App Router + `AnimatePresence` Exit Bug**: In React/Next.js App Router, wrapping `{children}` directly in `<AnimatePresence>` often fails to play exit animations because the App Router updates segment context immediately. Either:
  1. Prefer native CSS `@view-transition` / `startViewTransition` for route transitions (cleaner, lower JS overhead), OR
  2. Freeze the exiting route's `LayoutRouterContext` only inside a small client transition wrapper without altering server data fetching or layouts.
- **Never Block Navigation**: Keep route transitions fast (`180–300ms` total). A 900ms black-curtain overlay on every link click ruins perceived speed.
- **Restore Scroll & Focus Cleanly**: Ensure focus moves appropriately on route change (or announce route update to assistive tech) and scroll resets cleanly unless returning via Back button.
