# Example Design Brief: Independent Architectural Lighting Studio (Portfolio / Agency)

A worked example showing how `creative-direction`, `website-design`, and `animation-director` craft an art-directed editorial portfolio that breaks completely free of SaaS templates.

## Discovery Summary
- **Project Type & Mode**: #8 Portfolio / #9 Agency Website — `experience` + `persuade`
- **Existing Repo**: Greenfield static site (Astro + CSS Custom Properties)
- **Audience & Goal**: Architects, interior designers, and hospitality directors commissioning bespoke lighting installations.
- **Color Input**: Warm limestone & aged bronze (`#8A6234`), *Warm and natural* editorial direction.
- **Animation Selection**: Primary **Style 4 (Editorial & Kinetic Typography)**, Secondary **Style 2 (Cinematic Scroll Storytelling)**, Intensity: `balanced`.
- **Devices**: Balanced desktop (`1440px`), tablet (`768px`), and mobile (`360px–390px`) portfolio review.

## Design Brief
- **Personality**: Tactile, quiet, sculptural *(Not: dark-tech-SaaS, Not: cluttered-card-grid)*
- **Visual Concept**: *"Light on Plaster"* — generous warm-stone negative space and sharp publication grids where full-bleed architectural photography and refined serif headlines carry the narrative without boxes, pills, or drop shadows.
- **Layout Family**: Editorial Split & Asymmetric Lookbook.
  - Section rhythm (zero repeated consecutive layouts): Asymmetric `7/5` Hero → Crisp `1px` index bar (`01–04 Selected Works`) → Alternating asymmetric case-study lookbook plates → Quiet full-width studio philosophy statement → Hover-preview archive index list → Minimal inquiry footer.
- **Color Palette (Selected Option: Limestone + Espresso + Aged Bronze)**:
  - Primary `#6E4B23` *(darkened slightly from raw `#8A6234` to clear WCAG AA 4.5:1 with white CTA text)*, Background `#F6F2EB`, Surface `#FDFBF7`, Text Primary `#1C1917`, Text Secondary `#57534E`, Border `#DDD6CC`, Accent `#8A6234` (large decorative rules/accents), Focus `#6E4B23`.
- **Typography**: Display `Instrument Serif` (`-0.025em` tracking, italic accents), Body `Plus Jakarta Sans` (`62ch` max reading measure), Technical Specs/Years `IBM Plex Mono`.
- **Surface & Elevation**: Sharp `0–2px` architectural edges, `1px` structural rules, zero drop shadows, zero rounded pill badges.
- **Imagery Strategy**: Full-bleed client-supplied architectural photography with locked `3:4` and `16:10` aspect ratios (`loading="eager"` + `fetchpriority="high"` on hero plate). Zero fake press logos or invented awards.
- **Motion Language**: Native CSS `@view-transition` + lightweight masked headline reveals (`480ms`, `cubic-bezier(0.22, 1, 0.36, 1)`) and subtle `once: true` chapter reveals (`14px` rise). Under `prefers-reduced-motion: reduce`, instant static typography and zero travel.
- **Anti-Slop Guardrails**:
  1. Zero 3-column feature cards or bento grids.
  2. Zero generic "We craft digital experiences" copy; lead immediately with real commissions.
  3. Zero scroll hijacking on `< 1024px` mobile viewports.
