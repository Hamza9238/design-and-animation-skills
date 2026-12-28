# Palette Generation Strategies

When given any seed color(s), derive **at least 3 meaningfully distinct candidate palettes**—never just shift lightness by 5% and call it three options.

## The 10 Supported Harmony Strategies

1. **Monochromatic**: Single hue, varied lightness and chroma. Best for ultra-calm, focused editorial or product UIs.
2. **Warm Neutral + Brand**: Anchor hue paired with linen, sand, stone, espresso, or warm charcoal neutrals. Feels crafted and human.
3. **Cool Neutral + Brand**: Anchor hue paired with slate, mist, graphite, or crisp paper. Feels technical, modern, and precise.
4. **Analogous (`±25°–40°`)**: Adjacent hues on the wheel for fluid, harmonious depth (e.g., teal + emerald + deep cyan).
5. **Complementary (`180°`)**: Opposite hue reserved strictly for tiny high-impact accent moments (`<= 5%`), never split 50/50 at full saturation.
6. **Split Complementary (`±150°`)**: Anchor hue plus two softened opposite neighbors—high visual interest with less vibration than pure complementary.
7. **Triadic (`±120°`)**: Three balanced hues—use one dominant (~70%), one supporting (~20%), one accent (~10%) at controlled chroma.
8. **Tetradic (Muted)**: Four hues only for complex data visualization / multi-category apps; keep UI chrome neutral.
9. **High Contrast**: Maximum figure-ground clarity (`>= 7:1` text ratios) for enterprise, healthcare, accessibility-first, or brutalist brands.
10. **Brand-Driven (Multi-input)**: Preserves two or more user-supplied colors while synthesizing missing neutrals, borders, interactive states, and accessible text ramps.

## Derivation Algorithm (Apply to Any Input Color)

Given seed color `P` with hue `H`, saturation/chroma `S`, lightness `L`:

1. **Extract `H` as the anchor**. Check whether `P` itself passes `>= 4.5:1` with white (`#FFFFFF`) or near-black (`#0B1215`) text. If not, record a slightly darker/lighter variant for `primary-text` or button fills.
2. **Select 3–4 distinct pairings** suited to the product domain.
   - *Example (input: Emerald Green, `H ≈ 155°`)*:
     - Option A (*Warm Neutral*): Emerald + warm stone/ivory (`#F7F5F0`) + deep espresso-charcoal text
     - Option B (*Muted Gold*): Deep emerald + antique brass/gold accent (`H ≈ 42°`, muted chroma) + cream or obsidian surface
     - Option C (*Deep Navy*): Emerald + midnight navy secondary (`H ≈ 220°`) + cool slate paper
     - Option D (*Soft Mint*): Deep forest primary + soft mint tint surfaces (`H ≈ 152°`, high L, low C)
     - Option E (*Monochrome Green*): Full botanical ramp from `#062019` to `#EFF7F4`
     - Option F (*Complementary Coral*): Emerald + restrained warm coral accent (`H ≈ 14°`, `<= 5%` use)
3. **Derive Neutrals**: Tint background/surface/border grays with `3–8%` saturation near the chosen neutral temperature (warm, cool, or anchor hue).
4. **Derive Interactive States**:
   - **Light mode**: `primary-hover` is `6–10%` darker than `primary`; `primary-active` is `12–16%` darker.
   - **Dark mode**: `primary-hover` is `6–10%` lighter (or higher chroma) than `primary`.
   - `focus`: High-visibility ring passing `>= 3.0:1` against **both** adjacent surface and background (typically `2px solid` with `2px` offset).
5. **Derive Semantic Status Colors**: Keep `success`, `warning`, `danger`, and `info` distinct from `primary` (e.g., if `primary` is green, shift `success` to a clear functional leaf/teal tone and give `danger` an unmistakable crimson-red `#DC2626` / `#F87171`).
6. **Verify Contrast**: Run `python tools/check-contrast.py` across all pairs before presenting the options.

## Mandatory Candidate Presentation Format

For each of the >=3 candidate palettes, show:

1. **Name & Harmony Strategy** + 1–2 sentence rationale explaining *why* it fits this product.
2. **Exact HEX table** for both Light & Dark modes (where relevant) covering all required roles.
3. **Visual UI Preview** (self-contained HTML/CSS snippet or inline rendered artifact) showing background, surface card, hairline border, heading/body/muted copy, primary & secondary buttons, focus ring, input, and badge.
4. **WCAG Contrast Summary** (exact ratio + AA/AAA status for primary text, secondary text, and CTA text).
