# Good vs Bad: Anti-AI-Slop Comparisons

Concrete side-by-side patterns showing how applying `creative-direction`, `anti-ai-slop`, `premium-ui-design`, and `animation-director` transforms generic AI output into bespoke engineering craft.

---

## 1. Marketing Hero Section

- **Generic AI Slop (Bad)**:
  - Dark `#09090B` background with a giant blurred purple-to-blue radial orb behind centered text.
  - Pill badge `"✨ Introducing the Future of AI"` above a centered H1.
  - Two competing bright pill buttons (`Get Started Free` + `Book a Demo`) and a fake row `"Trusted by 10,000+ innovators"` with invented company names.
- **Intentional Craft (Good)**:
  - Palette chosen with the user via `color-intelligence` (e.g., crisp warm ivory + deep pine, or graphite + single amber signal at ~5% area).
  - Asymmetric `7/5` editorial split or live product-stage hero showing an actual interactive preview of the workflow.
  - One clear primary CTA paired with a quiet text link; zero fabricated logos or fake customer stats.

---

## 2. Features Section

- **Generic AI Slop (Bad)**:
  - Three identical rounded-2xl cards in a row (`bg-white/5 backdrop-blur border-white/10 shadow-2xl`), each containing a purple rounded icon tile, a 3-word buzzword heading (`Lightning Fast`, `Enterprise Security`, `AI Powered`), and 2 lines of fluff—repeated twice down the page.
- **Intentional Craft (Good)**:
  - Varied section cadence: Lead with an interactive tabbed demonstration of the flagship workflow, followed by a clean exposed `1px` hairline specification grid with concrete engineering facts—zero nested glass cards or icon tiles above every paragraph.

---

## 3. Analytics Dashboard Table & KPIs

- **Generic AI Slop (Bad)**:
  - Rainbow gradient backgrounds on every KPI card, default proportional numerals causing columns to wobble, low-contrast `#64748B` labels on `#1E293B` failing WCAG 4.5:1 (`2.7:1`), hover-only delete icons unreachable on mobile, and `scrollWidth: 840px` overflowing a `390px` phone.
  - Worse: replacing the app's real `/api/metrics` hook with hardcoded sample JSON.
- **Intentional Craft (Good)**:
  - Calm tonal surface steps (`canvas → surface`), `font-variant-numeric: tabular-nums` right-aligned numbers, icon + `+4.2%` delta labels passing WCAG AA (`>= 4.5:1`), `minmax(0, 1fr)` grid tracks, contained sticky-first-column mobile table scroll (or mobile record cards), geometry-matched loading skeletons, and 100% preserved real API hooks (`frontend-preservation`).

---

## 4. Animations & Micro-Interactions

- **Generic AI Slop (Bad)**:
  - Installing `framer-motion`, `gsap`, AND `aos` simultaneously; animating `width` on a collapsible sidebar (stuttering layout reflow every frame); applying identical `fade-up 800ms` scroll animations to every heading and paragraph; ignoring `prefers-reduced-motion: reduce`; forgetting unmount cleanup.
- **Intentional Craft (Good)**:
  - Inspecting `package.json` first and picking **one** minimal approach (Pure CSS for simple transitions, or the already-installed library).
  - Animating only `transform` and `opacity`, using fast crisp exits (`140ms`), smooth mid-flight interruption, full unmount `.revert()` / cleanup, and tiered `prefers-reduced-motion` preserving readability and functional state cues.
