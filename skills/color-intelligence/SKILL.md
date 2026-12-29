---
name: color-intelligence
description: Generates at least three coordinated, accessible, domain-fit color palettes from any user input (named colors, HEX, RGB, brand palette, mood, or screenshot), renders visual UI previews, checks WCAG 2.2 contrast, and outputs semantic CSS/Tailwind design tokens. Use whenever colors are chosen, generated, or audited for any website or application.
license: MIT
compatibility: Framework-independent Agent Skill. Uses tools/check-contrast.py when Python 3 is available to compute exact WCAG 2.2 contrast ratios.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: color-systems
---

# Color Intelligence

Transform any color input—from a single word like "emerald green" to a full brand guide or extracted screenshot—into **at least 3 distinct, harmonious, WCAG-verified palette options** with a real visual preview and semantic design tokens.

**Never** assume every project wants purple, blue, black, or white. **Never** present only a raw list of hex codes.

## Visual Selection Over Technical Jargon

- Do **not** ask beginners to pick a mathematical color harmony algorithm (such as *split-complementary* vs *tetradic*) or explain OKLCH theory unless they ask.
- Internally compute harmonious palettes using [references/palette-generation.md](references/palette-generation.md), then present **actual rendered UI previews** (cards, buttons, headings, body text, borders, inputs) with a 1-sentence plain-English mood label so the user simply picks the option that looks best.
- If the user says `"Surprise me"`, propose 3 domain-authentic palettes immediately and highlight one recommended choice.
- For experienced developers who request specific token schemas (Tailwind v4 `@theme`, W3C DTCG JSON, CSS custom properties), emit exact technical tokens cleanly.

## Supported Inputs

- Named colors (`forest green`, `terracotta`, `cobalt`)
- HEX values (`#0F766E`, `#C2410C`)
- RGB / HSL / OKLCH values (`rgb(15, 118, 110)`)
- Multiple brand colors (primary + secondary)
- A complete existing palette (audit + extend into semantic tokens)
- Mood descriptions (`warm and natural`, `dark and sophisticated`, `luxury and muted`)
- Uploaded screenshots/images (route through [screenshot-to-design-system](../screenshot-to-design-system/SKILL.md) first)

## Mandatory Workflow

1. **Interpret the input & domain**: Identify the anchor hue(s), desired temperature, and domain expectations (see [references/color-theory.md](references/color-theory.md)).
2. **Generate >= 3 distinct candidate palettes**: Use distinct harmony strategies from [references/palette-generation.md](references/palette-generation.md) (e.g., for emerald green: *Emerald + Warm Neutral*, *Emerald + Muted Gold*, *Emerald + Deep Navy*, or *Emerald + Complementary Coral*).
3. **Populate the complete token role set for every option**:
   - `primary`, `primary-hover`, `primary-active`, `primary-foreground`
   - `secondary`, `secondary-hover`
   - `accent`
   - `background`, `surface`, `surface-elevated`
   - `text-primary`, `text-secondary`, `text-muted`
   - `border`, `border-strong`
   - `focus`
   - Semantic status roles: `success`, `warning`, `danger`, `info` (never reuse `primary` for destructive actions!)
4. **Provide Light & Dark variants** when relevant to the product (dark UIs must use stepped dark surfaces—never pure `#000000` with `#FFFFFF` blinding contrast everywhere unless brutalist/explicitly requested).
5. **Verify WCAG 2.2 contrast**: Run `python tools/check-contrast.py` on every `text`/`background`, `text`/`surface`, `button text`/`primary`, and `focus`/`background` pair. Follow [references/contrast-rules.md](references/contrast-rules.md): if a brand color fails, preserve its hue and adjust lightness until it passes.
6. **Show a visual UI preview for EVERY option** (mandatory):
   - Render an interactive HTML preview snippet (or SVG/artifact when supported by the editor) displaying:
     - Page background + elevated card + hairline border
     - Heading, body copy, and muted caption text
     - Primary button, secondary button, and hover/focus states
     - Link, input border, focus ring, and status badge
   - Do **not** dump only hex lists in prose.
7. **Explain why each palette works** (1–2 sentences on mood, contrast balance, and ideal brand fit).
8. **Ask the user to pick one option** (or blend/tweak it) before writing the final codebase tokens.
9. **Emit semantic design tokens** matching the host project's styling stack (CSS `:root` custom properties, Tailwind v3/v4 `@theme`, SCSS variables, or W3C DTCG JSON) per [references/semantic-color-tokens.md](references/semantic-color-tokens.md).

## Reference Files (Load On Demand)

- [references/color-theory.md](references/color-theory.md) — OKLCH perceptual lightness, 60-30-10 & 5% accent restraint, domain psychology
- [references/palette-generation.md](references/palette-generation.md) — 10 harmony strategies & worked algorithmic derivations
- [references/semantic-color-tokens.md](references/semantic-color-tokens.md) — W3C DTCG 3-tier hierarchy, `:root` template, Tailwind & dark-mode mapping
- [references/contrast-rules.md](references/contrast-rules.md) — WCAG 2.2 AA/AAA thresholds, hue-preserving adjustment, `check-contrast.py` usage

See a full worked example in [examples/color-palettes/emerald-green-palettes.md](../../examples/color-palettes/emerald-green-palettes.md).
