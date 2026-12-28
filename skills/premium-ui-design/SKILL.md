---
name: premium-ui-design
description: Universal UI engineering skill covering layout systems, expressive typography, spacing scales, visual hierarchy, composition, intentional responsive design, and complete 8-state component craftsmanship. Use when building or refining any website, application screen, or reusable UI component.
license: MIT
compatibility: Framework-independent Agent Skill for HTML/CSS, Tailwind, React, Vue, Svelte, Astro, Angular, and design systems.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: ui-engineering
---

# Premium UI Design

Engineer interfaces that feel intentional, legible, tactile, and structurally resilient across every viewport and interaction state. Load only the specific reference file(s) needed for the current task.

## Core Design Engineering Pillars

1. **Deliberate Spatial Architecture** ([references/layout-systems.md](references/layout-systems.md)):
   - Choose a layout grid suited to the content, never default every page to centered blocks + 3 cards.
   - Use CSS Grid, Flexbox, and Container Queries (`@container`) so components adapt gracefully to both viewport and sidebar-constrained containers.
   - Design intentional mobile compositions (`360px–390px`) instead of merely shrinking desktop layouts.
2. **Expressive, Readable Typography** ([references/typography.md](references/typography.md)):
   - Pair fonts purposefully for the domain; avoid defaulting blindly to raw Inter everywhere.
   - Use fluid `clamp()` scales, tight display tracking, comfortable body measure (`45ch–75ch`), and `font-variant-numeric: tabular-nums` for numbers, prices, and tables.
3. **Disciplined Spacing & Optical Rhythm** ([references/spacing.md](references/spacing.md)):
   - Follow a strict `4px`/`8px` spacing ladder; use clear internal-vs-external spacing ratios (grouping related elements tighter than unrelated neighbors).
   - Calibrate density to the product (`compact` for enterprise/trading/admin, `balanced` for SaaS/ecommerce, `spacious` for editorial/luxury).
4. **Unmistakable Visual Hierarchy** ([references/visual-hierarchy.md](references/visual-hierarchy.md)):
   - Every screen and viewport gets **one** primary focal point and **one** dominant primary CTA.
   - Create hierarchy through scale, weight, contrast, and negative space—not loud boxes around every paragraph.
5. **Balanced, Non-Generic Composition** ([references/composition.md](references/composition.md)):
   - Alternate visual density across sections; break monotonous walls of identical cards.
   - Let photography, real product demos, or structured typography breathe.
6. **Complete 8-State Component Craft** ([references/component-design.md](references/component-design.md)):
   - Every interactive control must handle `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `error`, and `success` cleanly.
   - Enforce keyboard operability, visible focus rings (`>= 3:1` contrast), semantic HTML (`<button>`, `<a>`, `<label>`, `<dialog>`), and comfortable touch targets (`>= 44×44px` on touch viewports; WCAG 2.2 minimum `24×24px`).

## Universal Responsive Rules

Always verify these across `360px`, `390px`, `768px`, `1024px`, and `1440px`:

- **Zero unintentional horizontal overflow** (`document.documentElement.scrollWidth <= window.innerWidth`).
- **Navigation**: Convert dense topbars into clean drawers or bottom tab bars on mobile; never wrap 8 nav links into two cramped rows.
- **Tables**: Transform wide tables into sticky-first-column scroll wrappers with subtle fade hints or responsive stacked cards on mobile.
- **Forms**: Single-column on mobile with full-width primary action; clear inline validation below fields, never tooltip-only errors.
- **Modals & Drawers**: Full-height or bottom-sheet drawers on mobile with safe-area padding (`env(safe-area-inset-bottom)`), Esc/backdrop close, and focus trap.

## Reference Files (Load On Demand)

- [references/layout-systems.md](references/layout-systems.md) — Grids, container queries, app shells, responsive restructuring
- [references/typography.md](references/typography.md) — Domain font pairings, fluid type scales, optical tracking, tabular numerals
- [references/spacing.md](references/spacing.md) — 4/8px scales, Law of Proximity, density modes
- [references/visual-hierarchy.md](references/visual-hierarchy.md) — Focal-point planning, CTA restraint, contrast ladders
- [references/composition.md](references/composition.md) — Tension moves, section rhythm, figure-ground balance
- [references/component-design.md](references/component-design.md) — 8-state anatomy for 14 core UI components
