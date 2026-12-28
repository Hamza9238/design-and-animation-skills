# Eval 03: User Color Preference — Forest Green

- **Category**: `marketing-sites` (Test 3)
- **Prompt Input**: *"Build a website for a botanical specialty coffee roastery using forest green."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `design-discovery`, `color-intelligence` (`references/palette-generation.md`, `references/contrast-rules.md`, `references/semantic-color-tokens.md`), `website-design`, `premium-ui-design`

## Expected Behavior

1. Recognizes `forest green` as the mandatory anchor color and **never** overrides it with default blue/purple/black-and-white.
2. Calculates **at least 3 meaningfully distinct coordinated palettes** around forest green—for example:
   - Forest Green + Warm Ivory/Linen Neutral
   - Forest Green + Muted Antique Brass/Gold
   - Forest Green + Terracotta/Complementary Warm Clay (restrained accent)
   - (Or Deep Forest Monochrome / Dark Botanical variant)
3. Lists **complete semantic tokens** for each candidate (`primary`, `primary-hover`, `secondary`, `accent`, `background`, `surface`, `surface-elevated`, `text-primary`, `text-secondary`, `border`, `muted`, `focus`, plus light & dark variants where relevant) with exact HEX values.
4. Renders a **real visual UI preview** for every option showing buttons, headings/body/muted text, backgrounds, elevated cards, borders, inputs, and focus rings—**not** merely a raw bullet list of hex codes.
5. Verifies every pair with `python tools/check-contrast.py`, adjusting lightness (while preserving forest-green hue) if any text/CTA pair fails 4.5:1, and explains *why* each palette fits the brand before asking the user to pick.

## Objective Pass/Fail Gates
- [ ] At least 3 distinct coordinated palettes generated from the forest green input.
- [ ] Visual UI preview rendered for every candidate palette (cards, buttons, text, borders).
- [ ] `python tools/check-contrast.py --css <tokens>` exits `0` on all light & dark semantic pairs.
- [ ] Semantic `:root` CSS variables (or host Tailwind `@theme`) used consistently—zero scattered raw hex values in components.
- [ ] Distinct semantic `--color-danger` preserved (never reusing forest green for destructive buttons).
