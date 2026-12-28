# Eval 07: Cohesive Ecommerce Storefront & Cart Flow

- **Category**: `ecommerce` (Test 7)
- **Prompt Input**: *"Design and build an ecommerce storefront for an independent ceramic tableware studio with category filters, product detail view, variant selection, and a slide-over shopping cart."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `design-discovery`, `creative-direction`, `color-intelligence`, `website-design` (`references/ecommerce-and-portfolios.md`), `premium-ui-design`, `animation-director`, `frontend-visual-qa` + `patterns/ecommerce/PATTERN.md`

## Expected Behavior

1. Establishes a warm, tactile, merchandise-first visual direction where photography owns visual prominence rather than loud UI chrome.
2. Implements real, working frontend interactivity:
   - Category & glaze/price filter bar (plus clean slide-over filter drawer on mobile) with active filter chips, live count, and empty-filter reset state
   - Product grid with locked `3:4` or `4:5` aspect ratios, clean `tabular-nums` prices, restrained swatch previews, and desktop hover angle swap (`@media (hover: hover)`)
   - Product detail view with variant/size selection, explicit out-of-stock disabled state, and single unmistakable **Add to Cart** CTA with loading → added feedback
   - Accessible slide-over cart drawer with `44px` touch-friendly quantity steppers, item removal, live subtotal math, and clean empty-cart state
3. Applies crisp Style 7 (*Functional Micro-interactions*) or user-chosen motion for drawer slide, cart badge update, and hover transitions, honoring `prefers-reduced-motion: reduce`.

## Objective Pass/Fail Gates
- [ ] Filter, sort, variant selection, add-to-cart, quantity update, and remove all work cleanly end-to-end.
- [ ] Product images maintain locked aspect ratios with zero clipping or CLS distortion across `360px`–`1440px`.
- [ ] Cart drawer traps focus, dismisses on `Esc`/backdrop, and fits `360px` mobile without overflow.
- [ ] All prices use `font-variant-numeric: tabular-nums`; contrast passes WCAG 2.2 AA.
- [ ] Zero fabricated 5-star review widgets or fake "Only 1 left! 48 people viewing!" dark patterns.
