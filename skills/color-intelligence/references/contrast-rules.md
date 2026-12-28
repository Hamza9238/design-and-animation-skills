# WCAG 2.2 Contrast Rules & Adjustment Guide

Never let a raw brand color override readability. Keep the brand identity intact while shifting lightness so text, buttons, borders, and focus rings pass objective contrast thresholds.

## Required Contrast Ratios (WCAG 2.2)

| Element Type | AA Minimum | AAA Target | Notes |
| --- | --- | --- | --- |
| Normal body / UI text (`< 18pt` / `< 24px`, or bold `< 14pt` / `< 18.66px`) | **4.5 : 1** | **7.0 : 1** | Includes links, labels, captions, placeholder-like helper text |
| Large text (`>= 24px` regular or `>= 18.66px` bold) | **3.0 : 1** | **4.5 : 1** | Display headlines, hero titles, large KPI numbers |
| UI components & graphical objects (input borders, icons, chart series, toggles) | **3.0 : 1** | — | Non-text contrast (SC 1.4.11) |
| Focus indicators (`:focus-visible` ring) | **3.0 : 1** | — | Against adjacent background/surface |
| Disabled controls & purely decorative borders | Exempt | — | Keep disabled states still recognizable and legible where helpful |

## Hue-Preserving Contrast Fix

When a brand color fails contrast (common with bright yellows, oranges, mint greens, and sky blues used as button fills with white text or as links on white backgrounds):

1. **Test both text polarities first**: Bright emerald `#34D399` fails badly with white text (~1.9:1), yet passes strongly with deep pine text `#052018` (~10+:1).
2. **If white text is required on the fill**: Keep the Hue (`H`) constant, lower Lightness (`L`) slightly until contrast reaches `>= 4.5:1` (or `>= 7.0:1` for healthcare/finance).
3. **If the color is used as text on a light surface**: Darken `L` while preserving `H` (e.g., `#10B981` → `#047857`).
4. **Never drop saturation to flat gray** unless designing neutrals.

## Verify Automatically with `tools/check-contrast.py`

```bash
# Check a single pair
python tools/check-contrast.py --fg "#0F6B52" --bg "#F7F5F0"

# Check all semantic pairs in a CSS token file
python tools/check-contrast.py --css src/styles/tokens.css

# Check a JSON palette export
python tools/check-contrast.py --palette palette.json --json
```

When a pair fails, `check-contrast.py` outputs the **nearest adjusted HEX color** that preserves the hue and meets the target AA threshold.

## Additional Color Accessibility Rules

- **Never rely on color alone** to convey meaning (WCAG 1.4.1). Pair red/green status colors with icons, text labels, or shape differences.
- **Check hover, active, and selected states**, not just resting states.
- **Check muted/secondary text** carefully—this is the #1 contrast failure in AI-generated dashboards and footers.
- **Check dark-mode opacity text**: Translucent `rgba(255,255,255,0.4)` on dark gray almost always fails AA. Use solid or verified alpha tokens targeting `>= 4.5:1`.
