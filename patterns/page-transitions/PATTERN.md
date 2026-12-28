# Pattern: Page & View Transitions

Smooth transitions between views orient the user spatially and make web apps feel immediate and cohesive—never slow or theatrical.

## 1. Progressive Native View Transitions (Recommended Default)
Zero extra JS library required in modern Chromium/Safari/WebKit browsers, degrading seamlessly to instant navigation elsewhere:

```css
@view-transition {
  navigation: auto;
}

/* Keep persistent top nav/sidebar rock solid during cross-route swaps */
.app-shell-header {
  view-transition-name: app-header;
}

::view-transition-old(root) {
  animation: page-out 160ms cubic-bezier(0.25, 1, 0.5, 1) both;
}

::view-transition-new(root) {
  animation: page-in 220ms cubic-bezier(0.16, 1, 0.3, 1) both;
}

@keyframes page-out {
  from { opacity: 1; }
  to { opacity: 0; }
}

@keyframes page-in {
  from { opacity: 0; transform: translateY(6px); }
  to { opacity: 1; transform: translateY(0); }
}

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation: none !important;
  }
}
```

## 2. Shared-Element Continuity (List → Detail)
Ideal for ecommerce product cards → PDP hero, or portfolio project cards → case study hero:
- Assign a unique `view-transition-name` dynamically to the **clicked card's media** right before navigating (and match that exact name on the destination hero image).
- Ensure no two elements on the same page ever share the same active `view-transition-name`.

## 3. In-Page View Swaps (Tabs, Stepped Forms, Filters)
- Wrap synchronous DOM/state updates in `document.startViewTransition(...)` when supported and reduced motion is off, OR use Motion.dev `layoutId` / `AnimatePresence` (with `<MotionConfig reducedMotion="user">`) when the project already uses React + Motion.

## Speed & Accessibility Guardrails
- Keep total transition duration **`160–300ms`**—never add artificial `800ms` full-screen splash curtains between routes.
- Preserve browser back/forward scroll restoration and keyboard focus management.
- Under `prefers-reduced-motion: reduce`, make transitions instantaneous (zero slide/zoom).
