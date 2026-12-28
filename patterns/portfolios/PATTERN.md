# Pattern: Portfolios & Case Study Storytelling

A strong portfolio or studio site proves craft in the first two seconds through visual judgment, typography, and pacing—not buzzword hero paragraphs or generic 3-column thumbnail templates.

## 1. Curated Project Index Patterns (Choose One)
- **Editorial Index List with Hover Preview**: Full-width hairline-separated rows (`Project Name | Discipline | Year`) where hovering or focusing a row smoothly crossfades a crisp preview plate on desktop (`@media (hover: hover)`) while mobile renders compact paired thumbnails inline.
- **Asymmetric Lookbook Grid**: Vary card aspect ratios deliberately (e.g., `16:10` flagship lead spanning 8 columns beside a `3:4` vertical plate spanning 4 columns), alternating rhythm so every project feels individually art-directed.
- **Selected Chapter Showcase**: Minimal full-bleed project cards separated by generous whitespace (`96px–144px`), concise 1-line role/year caption, and direct entry into full case studies.

## 2. Case Study Narrative Blueprint
Structure case-study pages like a well-edited monograph:
1. **Header Plate**: Project title, concise 1-sentence thesis, clean metadata bar (`Role`, `Timeline`, `Scope`, `Live Link`—using only real project details), and crisp hero image (`aspect-ratio: 16/9` or `16/10`).
2. **Problem & Constraint**: Short `60ch` editorial narrative explaining the real design/engineering problem.
3. **Visual Artifacts**: Alternate full-bleed plates, 2-up detail comparisons, system typography/color callouts, and optional interactive embeds—keep captions crisp and informative.
4. **Real Outcome & Next Project**: Share verified factual outcomes (never invented percentages) followed by a decisive `"Next project →"` visual bridge at the footer.

## 3. Navigation & Motion Craft
- Keep header quiet (`Name / Studio` + `Work`, `About`, `Contact`).
- Pair cleanly with Style 4 (*Editorial & Kinetic Typography*) or Style 2 (*Cinematic Scroll Storytelling*) and native View Transitions (`view-transition-name` on project hero media), respecting `prefers-reduced-motion: reduce`.
