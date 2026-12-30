---
description: Analyze a local reference screenshot privately to extract colors, visual language, or layout structure with explicit A/B/C scope control.
argument-hint: "[path to local screenshot or uploaded image]"
---

# `/from-screenshot` — Screenshot to Design System (Mode 4)

Follow `skills/screenshot-to-design-system/SKILL.md` (**Mode 4: Screenshot to design**):

1. Inspect the provided screenshot **strictly locally** (never upload private screenshots to external services). Use visual understanding plus `python tools/extract-palette.py <image>` as an offline clustering helper when needed.
2. Ask the user to pick their exact scope before building:
   - **Option A (Colors only)**: Extract only the color palette; design a 100% original layout, typography, and branding for the user's product.
   - **Option B (Colors + broader design language)**: Adopt palette plus spacing, elevation, and typographic mood on an original layout.
   - **Option C (Reconstruct layout structure)**: Match spatial layout and cadence while replacing all copy, logos, and imagery with the user's own real assets.
3. Separate real UI chrome colors from photographic/decorative noise, check contrast via `python tools/check-contrast.py`, and present `>= 3` coordinated palette variations with **visual UI previews** (`skills/color-intelligence/SKILL.md`).
4. Apply the selected variation cleanly while maintaining default-on Frontend Preservation Mode on existing projects.
