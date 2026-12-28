# Responsive Verification Checklist (360px – 1440px)

Verify every item below at each target breakpoint. Fix root layout causes (Grid tracks, `minmax(0, 1fr)`, fluid `clamp()`, container queries)—never slap band-aid negative margins on individual elements.

## Mobile Compact (`360px`) & Mobile Standard (`390px`)
- [ ] **Navigation**: Top bar fits on a single crisp row (`<= 64px` high); links move into an accessible slide/full drawer or clean bottom tab bar (`<= 5` items).
- [ ] **Zero Horizontal Scroll**: `scrollWidth <= innerWidth`; no hero headline, code block, or pricing table forces horizontal page panning.
- [ ] **Typography Scaling**: Display headlines wrap gracefully in 2–4 lines without splitting mid-word (`clamp()` min <= `2.25rem`–`2.5rem`); body text stays `>= 15–16px`.
- [ ] **Touch Ergonomics**: Buttons, nav links, checkboxes, tabs, and close buttons have `>= 44×44px` comfortable hit areas with `>= 8px` separation between adjacent taps.
- [ ] **Hover-Free Parity**: Zero features hidden exclusively behind `:hover` (tooltips, table row actions, dropdown triggers all work on tap).
- [ ] **Forms & Inputs**: Single column, full-width primary submit, `font-size >= 16px` on inputs (prevents iOS Safari auto-zoom on focus), visible labels and inline errors.
- [ ] **Tables & Charts**: Wide tables scroll inside their own contained wrapper with clear visual scroll cue or transform into clean stacked cards; charts remain legible without overlapping X-axis labels.
- [ ] **Drawers & Modals**: Respect `100dvh`/`100svh` (not broken `100vh` behind mobile browser chrome) and `env(safe-area-inset-bottom)`.
- [ ] **Mobile Motion**: Heavy desktop ScrollTrigger pins, horizontal scroll hijacks, and expensive WebGL effects step down gracefully so touch scrolling feels native and instant.

## Tablet (`768px`)
- [ ] **Balanced 2-Column Rhythm**: Grids expand thoughtfully to 2 columns rather than leaving giant stretched single-column mobile cards or squished 4-column desktop cards.
- [ ] **Sidebar / Drawer Behavior**: Dashboard sidebars collapse cleanly to a drawer or icon rail so main workspace keeps `>= 520px` breathing room.
- [ ] **Modals & Popovers**: Centered with comfortable margins (`>= 24px` gutter) and never clip off-screen edges.

## Laptop (`1024px`) & Desktop (`1440px`)
- [ ] **Intentional Max-Width**: Marketing/editorial/docs containers cap cleanly (`1200px–1360px`) with generous outer margins; reading prose stays `<= 72ch`.
- [ ] **Dashboard Workspace Density**: Persistent sidebar + sticky header + scannable multi-panel workspace with `minmax(0, 1fr)` tracks preventing chart/table blowouts.
- [ ] **Image & Media Framing**: High-resolution crisp framing with locked `aspect-ratio` preventing cumulative layout shift (CLS).
- [ ] **Hover & Focus Polish**: Pointer hover states (`@media (hover: hover)`) feel crisp and immediate; keyboard `:focus-visible` rings remain clearly visible across every control.
