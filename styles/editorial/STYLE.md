# Style Preset: Editorial (Publication & Storytelling Craft)

## Visual & Interaction DNA
- **Core Philosophy**: Compose web pages with the pacing, typographic authority, and negative-space confidence of an art-directed magazine or monograph.
- **Layout Architecture**: Asymmetric grids (`7/5`, `8/4`, offset columns), full-bleed photographic plates, crisp `1px` index rules (`01 / ...`), generous section breathing room (`96px–144px` vertical cadence), and varied pacing so no two sections repeat the same grid.
- **Typography**: High-contrast serif or expressive display face (`Instrument Serif`, `Fraunces`, `Newsreader`, `Playfair Display`) paired with a quiet contemporary sans (`DM Sans`, `Plus Jakarta Sans`, `Source Sans 3`). Deliberate use of italic accents, tight `-0.03em` display tracking, and crisp uppercase micro-captions (`+0.08em`).
- **Color Behavior**: Warm paper/ivory/stone or deep archival ink canvases harmonized with the user's chosen palette. Let editorial photography and typography breathe without heavy card boxes.
- **Radii & Surface**: Sharp (`0–2px`) or subtly soft (`4px`) edges; hairline horizontal rules replace nested cards.
- **Motion Pairing**: Style 4 (*Editorial & Kinetic Typography*) — line-masked headline reveals, slow poised easing (`cubic-bezier(0.22, 1, 0.36, 1)`), subtle image scale-settle (`1.04 → 1.0`), and calm view transitions.

## Best For
Creative agencies, portfolios, publications, cultural institutions, personal websites, luxury storytelling, and distinctive AI/brand launches that want to break out of dark SaaS monotony.

## Anti-Patterns to Avoid
- Over-decorating dense operational dashboards with massive serif headlines that waste vertical working space.
- Allowing display typography to overflow `360px` mobile screens (`clamp()` min must stay graceful).
