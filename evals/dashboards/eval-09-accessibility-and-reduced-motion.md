# Eval 09: Accessibility, Keyboard Navigation & Reduced Motion

- **Category**: `dashboards` (Test 9)
- **Prompt Input**: *"Audit and upgrade this interactive SaaS workspace (modals, tabs, dropdowns, forms, and animated panels) to meet strong accessibility and reduced-motion standards."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `frontend-preservation`, `accessible-motion`, `color-intelligence` (`references/contrast-rules.md`), `premium-ui-design` (`references/component-design.md`), `frontend-visual-qa`

## Expected Behavior

1. Audits contrast across light and dark themes using `python tools/check-contrast.py`, fixing muted text, input borders (`>= 3:1`), and focus rings (`>= 3:1`).
2. Ensures full keyboard navigation without a mouse:
   - Skip-to-content link at top of DOM
   - Visible `:focus-visible` outlines across all links, buttons, tabs, inputs, and table controls
   - Proper ARIA & keyboard patterns: modal focus trap + `Esc` close + focus restoration, `role="tablist"` arrow keys, labeled form inputs + `aria-invalid` + `aria-describedby` errors
3. Implements **tiered `prefers-reduced-motion: reduce`**:
   - Removes parallax, zoom, bounce, and spinning/sliding vestibular triggers
   - Preserves crisp state visibility via instant swaps or subtle opacity/color cues—never hiding scroll-animated content at `opacity: 0`
   - Adds `@media (prefers-reduced-transparency: reduce)` solid fallbacks for any frosted glass headers/modals
4. Never relies on color alone for form errors, status pills, or chart deltas.

## Objective Pass/Fail Gates
- [ ] `python tools/check-contrast.py` passes all text (`>= 4.5:1`) and UI/focus (`>= 3.0:1`) pairs.
- [ ] Entire primary workflow completable via keyboard (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Esc`, Arrows).
- [ ] Playwright `emulateMedia({ reducedMotion: "reduce" })` confirms zero stuck-hidden elements and zero decorative transform loops.
- [ ] Single `<h1>`, logical heading hierarchy, explicit `<label>` on 100% of form controls.
- [ ] Honest reporting: claims only checks actually executed (never claims unverified full WCAG certification).
