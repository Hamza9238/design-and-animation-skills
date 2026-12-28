# Pattern: Ecommerce Storefronts, PDPs & Cart Flows

Remove visual clutter and buying friction so product photography, variant clarity, pricing transparency, and checkout trust convert effortlessly on mobile and desktop.

## 1. Product Listing & Merchandising Grid
- **Grid**: `grid-template-columns: repeat(2, minmax(0, 1fr))` on mobile (`360px–639px` for fast comparison browsing) expanding to `3` on tablet and `3–4` on desktop with generous `16px–24px` gutters.
- **Product Card**:
  - Locked `aspect-ratio` (`3/4`, `4/5`, or `1/1`) with `object-fit: cover` and smooth alternate-image crossfade on desktop hover (`@media (hover: hover)`).
  - Clean metadata stack: title (max 2 lines clamped), `tabular-nums` price (plus muted strikethrough compare-at price if discounted), restrained swatch dots (`<= 5` + `+N`), optional single badge (`New` or `Sold Out`—never 4 overlapping stickers).
- **Filters & Sort**: Collapsible desktop facet rail or crisp horizontal filter bar + mobile slide-over filter drawer showing active count (`Filters (2)`), removable chips, and `"Clear all"`.

## 2. Product Detail Page (PDP)
- **Desktop (`>= 1024px`)**: `7/5` gallery-to-buybox split with sticky buy-box (`position: sticky; top: 88px`).
- **Mobile (`360px–768px`)**: Swipeable image gallery with clean pagination dots/counter (`1 / 5`) and visible next/prev buttons for non-swipe users.
- **Buy-Box Hierarchy**: Breadcrumb → Title → `tabular-nums` Price + tax/shipping clarity → Swatch/Size selectors (`44px` hit areas, clear selected ring, explicit unavailable state) → Full-width unmistakable **Add to Cart** primary button (with instant loading → `"Added"` feedback) → Expandable accordions for Specifications, Sizing, and Shipping/Returns.

## 3. Slide-Over Cart Drawer & Checkout UI
- **Cart Drawer**: Accessible right drawer (full/sheet on mobile) with thumbnail, variant label, `− / qty / +` stepper (`44px` touch-safe buttons), remove action, live `tabular-nums` subtotal, clear shipping note, and single primary **Proceed to Checkout** button.
- **Checkout**: Distraction-free minimal header, clear stepped or single-page sections (`Contact → Delivery → Payment`), proper `autocomplete` attributes, inline validation, and collapsible mobile order summary.
- **Preservation**: Always keep real cart state, inventory checks, promo endpoints, and payment/checkout integrations strictly intact.
