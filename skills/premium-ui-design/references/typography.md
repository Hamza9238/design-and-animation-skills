# Typography Engineering

Typography carries 70%+ of an interface's personality and legibility. Never leave default system stacks or unstyled `Inter` at bland weights when a deliberate pairing elevates the product.

## Domain-Specific Font Pairings (Examples — Pick to Fit the Brand)

| Domain / Personality | Display / Heading | Body / UI | Mono / Data |
| --- | --- | --- | --- |
| Editorial / Luxury / Agency | `Instrument Serif`, `Fraunces`, `Playfair Display`, or `Newsreader` | `Plus Jakarta Sans`, `DM Sans`, or `Source Sans 3` | `JetBrains Mono` |
| Modern SaaS / Developer Tool | `Geist`, `Space Grotesk`, or `Satoshi` | `Geist`, `IBM Plex Sans`, or `Plus Jakarta Sans` | `Geist Mono` or `JetBrains Mono` |
| Enterprise / Fintech / Healthcare | `IBM Plex Sans` or `Public Sans` | `IBM Plex Sans`, `Source Sans 3`, or `Inter` *(only with crisp tabular tuning)* | `IBM Plex Mono` |
| Playful / Consumer / Creative | `Bricolage Grotesque`, `Outfit`, or `Fredoka` | `DM Sans` or `Nunito Sans` | `Fira Code` |
| Brutalist / Architectural | `Syne`, `Archivo Black`, or `Space Mono` | `Space Grotesk` or `IBM Plex Mono` | `IBM Plex Mono` |

*Always include clean system fallback stacks (`system-ui, -apple-system, sans-serif`) and `font-display: swap` so text renders immediately with minimal layout shift.*

## Fluid Type Scale (`clamp()`)

```css
:root {
  --text-xs: 0.75rem;      /* 12px — labels, dense metadata (min readable) */
  --text-sm: 0.875rem;     /* 14px — secondary UI, table cells, inputs */
  --text-base: 1rem;       /* 16px — body copy (never below 15px for long reading) */
  --text-lg: 1.125rem;     /* 18px — lead copy, card titles */
  --text-xl: clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem);
  --text-2xl: clamp(1.625rem, 1.3rem + 1.4vw, 2.25rem);
  --text-3xl: clamp(2.125rem, 1.5rem + 2.6vw, 3.25rem);
  --text-display: clamp(2.5rem, 1.6rem + 4.2vw, 4.75rem);
}
```

## Optical Typography Rules

- **Tighten display tracking**: Large headlines (`>= 32px`) look loose at `0` letter-spacing; tighten to `-0.02em` through `-0.04em` and line-height `1.02–1.14`.
- **Open up uppercase micro-labels**: `11px–12px` eyebrows/table headers need `+0.06em` to `+0.1em` tracking.
- **Line length (measure)**: Keep body paragraphs between `45ch` and `75ch` (`max-width: 65ch`). Wide 140-character lines cause readers to lose their place.
- **Balanced wrapping**: Apply `text-wrap: balance` to headings (`h1`–`h3`) and `text-wrap: pretty` to body paragraphs to prevent awkward single-word orphans.
- **Tabular numerals (mandatory for data)**: Always set `font-variant-numeric: tabular-nums;` on KPI counters, prices, currency columns, timers, percentages, and pagination so digits align vertically and never jitter when values update.
- **Split-weight headline tension**: Dimming a secondary clause (`color: var(--color-text-secondary)`) while keeping the core promise in crisp `--color-text-primary` focuses reading in milliseconds.
- **Never skip heading levels** (`h1` → `h2` → `h3`) for screen-reader navigation; separate visual font size (utility class/token) from semantic HTML heading level.
