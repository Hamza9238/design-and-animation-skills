# Pattern: Product Showcases & Interactive Demos

Replace vague bullet-point feature cards with concrete, interactive demonstrations that let visitors *experience* the product's clarity immediately.

## 1. Tabbed Interactive Feature Frame
- **Structure**: Clean selector strip (`3–5` concrete capabilities) paired with a single crisp product viewport (`border: 1px solid var(--color-border)`, realistic live HTML/SVG UI state rather than blurry screenshots).
- **Interaction**: Switching tabs updates the showcased UI state cleanly (`180–240ms` crossfade/shared pill indicator), keyboard-accessible (`role="tablist"`), and responsive (accordion or swipeable horizontal selector on `360px` mobile).

## 2. Before / After Interactive Comparison
- **Structure**: Clean split view or toggle (`Legacy workflow` vs `With [Product]`) showing real time/clarity/code differences—never fabricate benchmark numbers.
- **Accessibility**: Any draggable split divider must also support keyboard Left/Right arrows (`role="slider"`, `aria-valuemin="0"`, `aria-valuemax="100"`).

## 3. Annotated Walkthrough (Desktop Split → Mobile Stack)
- **Structure**: Concise numbered chapters (`01`, `02`, `03`) scrolling cleanly beside a sticky product stage on desktop (`position: sticky; top: 96px`—native CSS sticky first before reaching for JS ScrollTrigger!). On `< 1024px`, each chapter renders directly paired with its own visual plate.
- **Best For**: Complex SaaS workflows, developer APIs, AI assistants, fintech platforms.

## 4. Asymmetric Capability Index (Exposed Hairline Grid)
- **Structure**: Instead of 6 shadowed rounded boxes with floating icons, lay out capabilities on an exposed `1px` structural hairline grid (`gap: 1px; background: var(--color-border)` with surface cells) pairing crisp typographic titles, short plain-English descriptions, and occasional inline UI micro-previews.

## Guardrails
- Keep every demonstrated UI state crisp at `1x` and `2x` displays (prefer live styled DOM/SVG components or high-res crisp assets—never pixelated raster captures).
- Maintain authentic copy inside demo widgets—no "Lorem ipsum" and no fabricated customer names/revenue claims.
