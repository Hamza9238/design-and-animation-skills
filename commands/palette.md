---
description: Generate at least 3 coordinated, WCAG-verified color palettes with rendered visual UI previews and semantic CSS/Tailwind tokens.
argument-hint: "[color name, HEX, RGB, brand colors, mood, or 'Surprise me']"
---

# `/palette` — Visual Color Palette Intelligence

Follow `skills/color-intelligence/SKILL.md`:

1. Accept any user color input—named color (`forest green`), HEX (`#0F766E`), RGB, multiple brand colors, mood description (`warm and natural`), or `"Surprise me"`. Never default automatically to purple, blue, black, or white.
2. Generate **at least 3 meaningfully distinct coordinated palettes** with complete semantic roles (`primary`, `primary-hover`, `primary-foreground`, `secondary`, `accent`, `background`, `surface`, `surface-elevated`, `muted`, `text-primary`, `text-secondary`, `border`, `focus`, `danger`) in Light & Dark modes where relevant.
3. Show **rendered visual UI previews** (cards, buttons, headings, body text, borders, inputs, focus rings)—never only a plain list of hex codes, and never quiz beginners on color-harmony math.
4. Verify contrast ratios using `python tools/check-contrast.py` (`>= 4.5:1` normal text, `>= 3.0:1` large text, UI borders & focus rings), adjusting lightness while preserving brand hue if any pair fails.
5. After the user picks a palette, emit framework-native semantic tokens (`:root` CSS / Tailwind `@theme` / SCSS / DTCG JSON) and offer to save to `.design/profile.json`.
