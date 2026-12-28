# Style Preset: Minimal (Quiet Precision)

## Visual & Interaction DNA
- **Core Philosophy**: Subtract everything that does not serve comprehension or user velocity. Let typography, grid alignment, negative space, and a single restrained accent carry the entire experience.
- **Surfaces & Depth**: Matte, glare-free surfaces separated primarily by `1px` crisp hairlines and subtle tonal contrast—avoid heavy drop shadows, neon glows, and decorative gradients.
- **Typography**: Crisp architectural or humanist sans (`Geist`, `IBM Plex Sans`, `Plus Jakarta Sans`, `Public Sans`) paired with clean monospace for metadata, codes, or tabular numbers. Strong scale steps and strict `60–70ch` prose measure.
- **Color Behavior**: Monochrome-tinted warm or cool neutrals paired with **one** unmistakable brand accent chosen by the user (`<= 5%` surface coverage), plus clear semantic status colors (`success`/`warning`/`danger`). High contrast targeting `>= 7:1` for primary copy.
- **Radii & Density**: Tight, disciplined radii (`4px–8px`), crisp aligned baselines, balanced or compact spacing calibrated to workflow speed.
- **Motion Pairing**: Style 5 (*Minimal & Subtle*) or Style 7 (*Functional Micro-interactions*) — fast opacity and small transform cues (`120–180ms`, `--ease-out-quart`), zero bounce or scroll hijacking.

## Best For
Enterprise software, analytics & admin dashboards, fintech/banking, healthcare portals, documentation websites, developer tools, and restrained corporate sites.

## Anti-Patterns to Avoid
- Confusing "minimal" with "unpolished wireframe": borders, spacing, hover/focus states, loading skeletons, and empty states still require obsessive optical craft.
- Removing visible `:focus-visible` rings or softening secondary text below WCAG 4.5:1 contrast.
