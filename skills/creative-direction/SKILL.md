---
name: creative-direction
description: Establishes a distinctive, non-generic visual concept, typography pairing, layout family, hierarchy, imagery plan, and design brief tailored to a specific product and audience. Use when starting a new website or portfolio, rebranding an existing frontend, or rescuing a generic AI-looking interface.
license: MIT
compatibility: Framework-independent Agent Skill. Works for marketing sites, SaaS products, ecommerce, portfolios, agencies, editorial, corporate, and application UIs.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: creative-direction
---

# Creative Direction

> *"A beautiful layout without an idea is decoration; an idea without craft is a pitch slide. Deliver both."*

Establish an authentic, memorable visual direction for every project before writing layout or component code. Quality benchmarks (Apple, Linear, Stripe, Framer, and independent design studios) inform **craft, restraint, and precision**—never copy their branding or clone their websites.

## The 10-Step Creative Direction Process

1. **Understand the Product**: Write one sentence describing what the product actually does, what makes it genuinely different, and what real proof/content exists (never invent testimonials, logos, or stats).
2. **Understand the Audience**: Identify their sophistication, expectations, time pressure, and emotional register (e.g., a surgeon reading patient alerts needs calm precision; an indie game buyer expects energy).
3. **Define the Visual Personality**: Pick 3 concrete adjectives and 2 anti-adjectives (e.g., *"tactile, archival, decisive — NOT corporate-blue, NOT neon-cyber"*).
4. **Generate & Pick a Distinctive Visual Concept**: Ideate 3–6 distinct angles (different visual metaphors, grid rhythms, color temperatures, and focal devices) instead of jumping to the first cliché. Select one anchor concept and explain in 2 sentences why it belongs to *this* product alone.
5. **Select an Appropriate Layout Family**: Choose a layout architecture matched to the content rather than recycling a SaaS landing template:
   - *Editorial Split*: Asymmetric headline + full-bleed plate, alternating dense/open rhythm
   - *Product Stage*: Crisp interactive product demo framed by wide breathing room and quiet chrome
   - *Swiss / Tabular Grid*: Exposed structural hairlines, disciplined columns, index numbers
   - *Warm Lookbook / Merchandising*: Large photography, tactile cards, generous whitespace
   - *High-Density Workspace*: Collapsible rail, sticky filter bar, scannable KPIs and data tables
   - *Poster / Monolithic*: Dramatic scale shock, cropped typography, bold focal image
6. **Choose Expressive Typography**: Pair fonts purposefully by domain (never default blindly to Inter-for-everything). Define display, body, and optional monospace roles, weight contrast, and tight display tracking.
7. **Establish Visual Hierarchy & Tension Moves**: Pick 1–2 intentional tension moves per key view—never stack five competing tricks at once:
   - *Scale shock*: Oversized display headline against quiet 13px metadata
   - *Value contrast*: Dimmed lead-in phrase paired with crisp primary focal words
   - *Focal restraint*: Strict accent budget (~5% of viewport area) so the primary CTA commands immediate attention
   - *Negative space*: Generous asymmetric breathing room isolating the hero proof
   - *Type–image overlap*: Cropped editorial framing where type engages media cleanly
8. **Plan Imagery & Visual Assets**: Specify real photography style, lighting, crop ratios, bespoke SVG diagrams, or real product UI previews. Never use blurry stock filler or floating abstract 3D blobs unrelated to the product.
9. **Define the Motion Language**: Align physical temperament (crisp mechanical snap, damped fluid spring, quiet editorial dissolve, or playful elastic bounce) with the user's selected style from [animation-director](../animation-director/SKILL.md).
10. **Lock a Cohesive System**: Document rules for border radii (sharp vs subtle vs organic—consistent, never random), elevation model (flat hairlines vs tonal steps vs restrained shadows), and surface contrast.

## Domain Differentiation Check

Before writing code, confirm the chosen direction would **never** be mistaken for an unrelated domain:

- A **healthcare interface** must not feel like a crypto landing page.
- A **luxury ecommerce store** must not feel like a developer admin panel.
- A **financial analytics app** must not feel like a playful sticker-board consumer app.
- A **developer CLI tool** must not feel like a wedding photographer portfolio.

## Output: Concise Design Brief

Produce this compact brief (10–18 lines) before starting implementation:

```markdown
### Design Brief: [Project Name]
- **Mode & Audience**: [persuade | operate | read | experience] — [audience]
- **Personality**: [3 adjectives] (Not: [2 anti-adjectives])
- **Visual Concept**: [1–2 sentence anchor idea unique to this product]
- **Layout Family**: [family] | Section rhythm: [brief sequence, no duplicate consecutive layouts]
- **Color Palette**: [selected option name + primary/bg/surface/accent HEX]
- **Typography**: Display `[font]`, Body `[font]`, Mono `[font if needed]`
- **Surface & Elevation**: [hairline / tonal / shadow rule + radius scale]
- **Imagery Strategy**: [real product UI / photography direction / SVG diagrams]
- **Motion Language**: [selected style + intensity + temperament]
- **Anti-Slop Guardrails**: [2–3 clichés explicitly avoided for this project]
```

## Optional Reference Alignment

- For hand-drawn/organic/doodle direction (explicit opt-in only): read [styles/hand-drawn/STYLE.md](../../styles/hand-drawn/STYLE.md).
- For WebGL/immersive art-directed hero (explicit opt-in only): read [styles/immersive/STYLE.md](../../styles/immersive/STYLE.md).
- For other aesthetics (`apple-inspired`, `minimal`, `editorial`, `cinematic`, `playful`, `brutalist`, `luxury`, `futuristic`), consult the matching `styles/<name>/STYLE.md`.
- See worked examples in [examples/design-briefs/fintech-analytics-brief.md](../../examples/design-briefs/fintech-analytics-brief.md) and [examples/design-briefs/editorial-studio-brief.md](../../examples/design-briefs/editorial-studio-brief.md).
