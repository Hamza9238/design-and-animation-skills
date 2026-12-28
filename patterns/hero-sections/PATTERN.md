# Pattern: Hero Sections (6 Anti-Template Archetypes)

Stop opening every website with a centered H1, blurred purple orb, and two pill buttons. Select the hero archetype that best exposes the real product or brand value above the fold on both `390px` and `1440px`.

## 1. Asymmetric Editorial Split (`7/5` or `6/6`)
- **Structure**: Left column holds crisp index/context line, display headline (`text-wrap: balance`), concise 2-line value statement (`max-width: 52ch`), and **one** dominant primary CTA + quiet secondary link. Right column displays full-bleed art-directed photography, live product window, or bespoke SVG diagram.
- **Mobile (`360px–390px`)**: Stack headline + CTA immediately above a crisp `16:10` or `4:3` cropped visual—never bury the primary action 900px down.
- **Best For**: Marketing sites, editorial brands, corporate, booking, luxury ecommerce.

## 2. Live Interactive Product Stage
- **Structure**: Compact top copy block (`<= 35%` viewport height) leading cleanly into a real interactive product viewport (working prompt/query switcher, live filterable workspace preview, or real code/output pane).
- **Best For**: AI products, SaaS workspaces, developer tools, analytics platforms.

## 3. Monolithic Typographic Statement
- **Structure**: Oversized fluid display typography (`clamp(2.75rem, 7vw, 6rem)`, tracking `-0.035em`) anchored to left or grid columns, split-weight emphasis, crisp `1px` structural rule separating bottom metadata strip (location/scope/real credentials + direct CTA).
- **Best For**: Agencies, portfolios, brutalist/editorial personal sites, design studios.

## 4. Merchandising Lookbook Banner
- **Structure**: High-craft full-bleed product photography (`min-height: 76svh`) with calibrated directional bottom-left scrim ensuring `>= 4.5:1` text contrast, minimal collection title, price/context line, and unmistakable single shop CTA.
- **Best For**: Ecommerce storefronts, fashion/lifestyle, hospitality/booking.

## 5. Conversion-Focused Utility Hero
- **Structure**: Clear headline paired directly with an embedded primary task widget (search bar, date/destination availability picker, domain lookup, or instant calculator) so users begin the core task in 1 second.
- **Best For**: Marketplaces, booking/reservation apps, documentation portals, fintech calculators.

## 6. Opt-In Atmospheric / Immersive Stage
- **Structure**: Scoped `100svh` canvas or subtle sculpted lighting behind clean typography (`z-index: 2`) with verified contrast scrim (`z-index: 1`), scroll cue, and automatic static fallback under `prefers-reduced-motion: reduce`.
- **Best For**: Only when explicitly requested via `styles/immersive/STYLE.md` or `styles/cinematic/STYLE.md`.

## Universal Hero Guardrails
- Keep above-the-fold CTA count to **1 primary + at most 1 quiet secondary**.
- Never include fake "4.9/5 from 10,000+ customers" pills or invented partner logo bars.
- Lock media `aspect-ratio` and preload the hero image (`fetchpriority="high"`) to protect LCP and prevent CLS.
