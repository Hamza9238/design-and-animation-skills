# Style Preset: Hand-Drawn (Strictly Opt-In — Imperfect Doodles)

> **STRICT OPT-IN GATE**: **NEVER** apply this style automatically. Activate **ONLY** when the user explicitly asks for a hand-drawn, sketchy, doodle, notebook, organic imperfect, or whimsical illustrated aesthetic.
>
> Inspired by [072777/imperfect-doodles](https://github.com/072777/imperfect-doodles) (MIT License; see `SOURCES.md`).

## Visual & Interaction DNA
- **Core Philosophy**: Warm human imperfection that feels sketched in ink on real paper—relaxed compositions, slightly uneven hand-drawn borders, organic SVG doodles, and approachable personality while preserving complete modern usability and accessibility.
- **Line & Border Craft**:
  - Use subtle organic SVG borders/dividers (`stroke-linecap: round`, `stroke-linejoin: round`) or gentle irregular CSS border-radii (`border-radius: 255px 15px 225px 15px / 15px 225px 15px 255px` toned subtly) rather than harsh robotic rectangles.
  - Keep decorative ink strokes crisp (`1.75px–2.25px`) and aligned with `--color-text-primary` or tinted ink hues from the user's selected palette.
- **Icons & Illustrations**: Custom lightweight inline SVGs with organic slight wobble, hand-drawn arrows, circled highlights, and relaxed editorial margins—never mixing hyper-glossy 3D icons next to pencil sketches.
- **Typography**: Pair an expressive warm display or neat handwritten accent font (`Caveat` / `Patrick Hand` **for short accents/notes ONLY**) with a super-readable humanist sans (`Plus Jakarta Sans`, `DM Sans`, or `Nunito Sans`) for all body copy, forms, and UI labels so readability never suffers!
- **Color Behavior**: Warm paper/cream/newsprint canvas (`#FAF7F0` or user-selected light/warm palette), rich charcoal-ink text (not harsh `#000000`), and 1–2 joyful highlighter/marker accents verified via `tools/check-contrast.py`.
- **Motion Pairing**: Style 3 (*Playful & Expressive*) or Style 7 (*Functional Micro-interactions*) — subtle SVG stroke draw-ons (`pathLength="1"`), gentle tactile hover tilt (`rotate(-1deg)`), and crisp reduced-motion static ink fallbacks.

## Best For
Creative personal sites, indie newsletters, educational/note-taking apps, community projects, playful consumer brands, and editorial side projects (when explicitly requested).

## Guardrails
- Never apply handwritten script fonts to body copy, dense tables, error messages, or form inputs.
- Never apply continuous jitter/boil SVG filters that trigger motion sensitivity or burn mobile CPU.
- Maintain full WCAG 2.2 AA contrast, keyboard navigation, and crisp `360px` mobile layouts.
