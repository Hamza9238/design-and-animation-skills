# Ecommerce Storefronts, Portfolios & Agency Websites

## Ecommerce Design Engineering

Merchandising clarity and buying confidence drive conversion—never let UI decoration fight the product photography.

- **Product Grids & Cards**:
  - Maintain consistent image aspect ratios (`3:4` fashion/editorial, `4:5` lifestyle, `1:1` hardware/goods) with `object-fit: cover` and zero distortion.
  - Reveal alternate product angle cleanly on desktop hover (`@media (hover: hover)`) without layout shift.
  - Show title, clear `tabular-nums` price (and compare-at price when on sale), restrained swatch/variant indicators, and quick-add affordance—avoid cramming 5 badges on every tile.
- **Filtering & Merchandising**:
  - Sticky filter bar or collapsible left facet panel on desktop; clean slide-over filter drawer with active-chip count and clear-all action on mobile.
  - Preserve filter/sort state cleanly and show immediate result count + helpful empty-filter reset state.
- **Product Detail Page (PDP)**:
  - High-resolution gallery with crisp thumbnail navigation / mobile swipe + zoom inspection.
  - Uncluttered buy-box: product name, price, variant selectors with explicit out-of-stock styling (diagonal strike + disabled state, never silent broken clicks), single unmistakable **Add to Cart** primary button, concise shipping/returns facts, expandable specs.
- **Cart Drawer & Checkout UI**:
  - Slide-over cart drawer allowing instant quantity increment/decrement, remove with undo or clear update, subtotal with `tabular-nums`, and direct checkout button—keeping real cart state/APIs intact.
  - Distraction-free checkout layout with clear progress steps, inline field validation, and persistent order summary.

## Portfolios, Agencies & Personal Websites

- **Lead with Work, Not Boilerplate**: Open with a clear statement of craft + immediate visual entry into flagship work rather than generic "We are a full-service digital agency" clichés.
- **Case Study Storytelling**: Structure each project around *Context & Constraint → Design Direction → Execution Highlights (full-bleed annotated visuals, typography/system details) → Real Measurable or Qualitative Outcome*.
- **Project Galleries**: Offer deliberate curation—editorial index list with hover preview, asymmetric 2-column lookbook, or chaptered scroll showcase. Avoid identical 3×3 thumbnail grids where every project looks interchangeable.
- **Navigation & Transitions**: Keep top navigation minimal (`Work`, `About`, `Contact`), optionally enhanced with smooth View Transitions or subtle editorial pacing that degrades cleanly under `prefers-reduced-motion`.
