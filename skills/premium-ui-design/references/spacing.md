# Spacing Systems, Proximity & Density Modes

Inconsistent spacing is the fastest way to make a custom UI feel amateur. Commit to a strict modular scale and clear grouping relationships.

## The 4px / 8px Spacing Scale

```css
:root {
  --space-1: 0.25rem;   /* 4px  — tight inline icon gap, micro badge pad */
  --space-2: 0.5rem;    /* 8px  — label-to-input gap, compact list gap */
  --space-3: 0.75rem;   /* 12px — button vertical pad, chip gap */
  --space-4: 1rem;      /* 16px — compact card pad, mobile gutter */
  --space-5: 1.25rem;   /* 20px — standard grid gap */
  --space-6: 1.5rem;    /* 24px — card padding, section inner gap */
  --space-8: 2rem;      /* 32px — major component separation */
  --space-12: 3rem;     /* 48px — subsection separation */
  --space-16: 4rem;     /* 64px — mobile section vertical rhythm */
  --space-24: 6rem;     /* 96px — desktop marketing section rhythm */
  --space-32: 8rem;     /* 128px — luxury / editorial breathing room */
}
```

## Law of Proximity (Internal vs External Spacing)

Elements that belong together must always sit **closer** to each other than to unrelated groups:

- Label → its input: `6px–8px`
- Input + error message → next form field: `20px–24px`
- Card internal padding (`20px–24px`) >= spacing between card title and body (`8px–12px`)
- Section heading → section content (`24px–32px`) < distance from previous section (`64px–120px`)

## Density Calibration by Domain

| Mode | Card Padding | Table Row Height | Control Height | Best For |
| --- | --- | --- | --- | --- |
| **Compact** | `12px–16px` | `36px–40px` | `32px–36px` | Enterprise tables, fintech trading, dense admin panels, power-user tools |
| **Balanced** | `20px–24px` | `44px–52px` | `40px–44px` | SaaS apps, ecommerce, healthcare portals, booking flows |
| **Spacious** | `28px–40px` | N/A | `44px–52px` | Editorial websites, portfolios, luxury ecommerce, marketing heroes |

## Optical Alignment Details

- **Icons + Text**: Center-align (`align-items: center`), and nudge optically asymmetric glyphs (like play triangles inside circles) `+1px` to `+2px` toward visual center.
- **Nested Border Radii**: Follow concentric radius math: `innerRadius = max(0, outerRadius - padding)`. A `16px` card with `8px` padding should hold `8px` inner panels—never mismatched curves that pinch corners.
- **Consistent Border Weight**: Pair `1px` crisp hairlines with clean radii; never mix `1px`, `2px`, and `3px` outlines randomly on sibling cards.
