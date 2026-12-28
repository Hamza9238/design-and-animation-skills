---
name: screenshot-to-design-system
description: Analyzes an uploaded website screenshot or reference image locally to extract dominant UI colors (separating chrome from photos), propose >=3 coordinated palettes with WCAG contrast checks, and optionally translate broader design language or layout structure. Use whenever a user provides a screenshot or image as a color, style, or layout reference.
license: MIT
compatibility: Framework-independent Agent Skill. Uses agent visual inspection plus local offline fallback tools/extract-palette.py (Python 3, Pillow, numpy). Never uploads private screenshots to external services.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: visual-analysis
---

# Screenshot-to-Design-System Intelligence

Allow users to upload a screenshot or image of an interface they admire without manually typing hex codes. Perform all analysis **locally**—never upload private or proprietary screenshots to third-party services.

## Critical First Step: Confirm Scope (A / B / C)

Before copying anything beyond color, ask the user (or confirm their stated intent) which scope they want:

- **Option A — Extract ONLY the color palette** *(default when user says "I like these colors")*:
  - Use the screenshot **strictly as a color reference**.
  - Do **NOT** copy its layout, typography, content, branding, logos, or components.
- **Option B — Extract colors AND broader design language**:
  - Adopt the palette plus high-level aesthetic traits (density, surface contrast, corner-radius feel, elevation style, typography category). Still design an original layout for the user's product.
- **Option C — Reconstruct the reference layout & visual structure**:
  - Reproduce the spatial grid, section cadence, and component architecture—replacing **all** branding, copy, imagery, and logos with the user's own real content (never clone protected brand assets).

## 12-Step Image-Analysis Workflow

1. **Read the uploaded image** using visual understanding (primary method).
2. **Identify dominant colors** across canvas, headers, panels, and major sections.
3. **Identify secondary colors** (sidebars, subtle cards, secondary buttons, tabs).
4. **Identify accent colors** (CTAs, active indicators, focus rings, key chart highlights).
5. **Identify background & surface elevation colors** (canvas vs card vs modal/elevated panel).
6. **Estimate typography & visual tone** *(only for Scope B or C)*: sans/serif/mono category, weight contrast, editorial vs technical feel, spacing density.
7. **Separate real UI colors from photographic/decorative noise**: Ignore skin tones, sky/landscape pixels, stock photos, product photos, and tiny anti-aliasing fringes unless the user explicitly asks to sample the photograph's mood.
8. **Extract a coherent palette** assigning roles (`primary`, `secondary`, `accent`, `background`, `surface`, `text-primary`, `text-secondary`, `border`, `focus`).
9. **Generate semantic design tokens** matching the host project's convention (`:root` CSS / Tailwind / SCSS).
10. **Check WCAG 2.2 contrast** via `python tools/check-contrast.py` and adjust lightness where extracted colors fail readability.
11. **Propose >= 3 coordinated palette variations** via [color-intelligence](../color-intelligence/SKILL.md) (e.g., *Faithful Grounded Extraction*, *High-Contrast Accessible Refinement*, *Dark/Light Counterpart Adaptation*) with a **visual UI preview** for each.
12. **Ask the user which variation they prefer**, then apply it consistently throughout the requested frontend.

## Offline Local Script Fallback

When visual inspection is unavailable, noisy, or you want deterministic clustering verification, run the local extractor:

```bash
# Emit Markdown report with >=3 palette variations + contrast checks
python tools/extract-palette.py path/to/screenshot.png

# Emit CSS :root tokens directly
python tools/extract-palette.py path/to/screenshot.png --format css

# Emit structured JSON for inspection
python tools/extract-palette.py path/to/screenshot.png --clusters 8 --json
```

How `tools/extract-palette.py` works:
- Resizes the image locally to stay fast.
- Runs deterministic k-means clustering (`seed=42`) via `numpy`.
- Filters low-coverage noise clusters.
- Separates neutral high-coverage backgrounds/surfaces from saturated low-to-mid-coverage accent candidates.
- Generates WCAG-checked foreground colors and >=3 coordinated palette variations.

## Guardrails

- **Privacy**: Never send user screenshots to external APIs or image-hosting services.
- **No accidental cloning**: Under Option A, run a quick self-check confirming the final layout is genuinely original to the user's product.
- **Brand respect**: Even under Option C, replace proprietary logos, trademarks, and copyrighted imagery with the user's own assets.
