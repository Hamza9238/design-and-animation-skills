# Eval 08: Mobile-First Web Interface & Touch Ergonomics

- **Category**: `ecommerce` (Test 8)
- **Prompt Input**: *"Build a mobile-first neighborhood bakery pre-order web app designed primarily for phone shoppers ordering pickup on the go."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `design-discovery`, `creative-direction`, `color-intelligence`, `application-ui-design` (`references/domain-adaptations.md`), `premium-ui-design` (`references/layout-systems.md`), `animation-director`, `frontend-visual-qa` (`references/responsive-review.md`)

## Expected Behavior

1. Engineers a **deliberate mobile-first composition** at `360px` and `390px`—not a shrunk desktop site:
   - Thumb-zone bottom navigation bar (`<= 4–5` destinations with icon + label + `env(safe-area-inset-bottom)`) or clean sticky checkout summary bar without suffocating the viewport
   - Minimum `44×44px` tap targets on every quantity button, pickup-time chip, tab, and close trigger with `>= 8px` spacing
   - Horizontal scrollable category chips with smooth scroll snap and clean active state
   - Bottom-sheet drawer (`100dvh`/`svh`-safe) for item customization and bag review, supporting both click close and optional swipe-to-dismiss with keyboard `Esc` parity
   - Form inputs set `font-size >= 16px`, `inputmode`, and `autocomplete` (zero iOS Safari focus zoom)
2. Zero features hidden behind `:hover`—all actions immediately clear on touchscreens (`@media (hover: hover)` guards desktop-only hovers).
3. Expands cleanly and intentionally to tablet (`768px`) and desktop (`1024px`, `1440px`) without awkward stretched single-column emptiness.

## Objective Pass/Fail Gates
- [ ] `scrollWidth <= innerWidth` at `360px`, `390px`, `768px`, `1024px`, and `1440px`.
- [ ] Every primary interactive mobile control measures `>= 44×44px` hit box (strictly above WCAG 2.2 `24×24px` floor).
- [ ] Zero sticky-header/footer overlap obscuring primary menu items or checkout buttons at `360×800`.
- [ ] Crisp tactile `:active` press feedback and smooth bottom-sheet open/close respecting `prefers-reduced-motion`.
- [ ] All form controls accessible via keyboard and screen readers with WCAG AA contrast.
