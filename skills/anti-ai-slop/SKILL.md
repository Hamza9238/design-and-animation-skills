---
name: anti-ai-slop
description: Identifies and eliminates repetitive, generic AI-generated UI patterns using structured critique, audit, distill, typeset, layout, harden, adapt, polish, overdrive, and animate refinement passes. Use when an interface looks generic or templated, after generating a first draft, or when reviewing frontend code before shipping.
license: MIT
compatibility: Framework-independent Agent Skill. Applies to HTML, CSS, Tailwind, React, Vue, Svelte, and design systems. Inspired by pbakaus/impeccable (Apache-2.0) command vocabulary.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: quality
---

# Anti-AI-Slop Design Engineering

Eliminate lazy, repetitive AI defaults that make websites and apps look identical. None of the patterns below are universally banned when a brand genuinely calls for them—the failure mode is **automatic, unthinking repetition**.

## The AI-Slop Detection Checklist

Audit every screen against these 14 clichés before shipping:

1. **Purple-to-blue gradients**: Default indigo/violet glows slapped onto unrelated domains. *Fix*: Use the user's chosen palette and restrained single-accent focus (~5% area).
2. **Centered headline + random glow**: Generic dark canvas, centered H1, glowing orb behind it, two pill buttons. *Fix*: Anchor with a real product visual, asymmetric split, editorial composition, or crisp typographic statement.
3. **Three identical feature cards**: Three equal rectangles with icon + 3-word title + 2-line blurb repeated down the page. *Fix*: Vary hierarchy—lead with one flagship interactive demo, alternate split sections, compact specs, or asymmetric grids.
4. **Gratuitous bento grids**: Turning every section into a rounded-box mosaic regardless of content. *Fix*: Use bento only when genuinely showing distinct modular product views of unequal importance.
5. **Excessive rounded rectangles**: Nesting cards inside cards inside cards with `rounded-2xl` everywhere. *Fix*: Remove outer wrappers; use whitespace, hairlines, and subtle tonal shifts.
6. **Generic pill-shaped buttons everywhere**: Pill badges above every heading, pill filters, pill CTAs, pill tags competing for attention. *Fix*: Reserve badges for real status/metadata; match button radius to the brand's system.
7. **Random floating decorative objects**: Unrelated glowing spheres, tilted chips, or fake sparkle icons. *Fix*: Delete anything that doesn't clarify the product, guide the eye, or deepen the brand concept.
8. **Unnecessary glassmorphism**: Heavy blur on unreadable backgrounds across cards and navbars. *Fix*: Limit translucent glass to purposeful floating chrome (nav/modals) with crisp borders and `prefers-reduced-transparency` fallbacks.
9. **Generic icon tiles above every heading**: A tinted rounded square holding a Lucide icon above every single block. *Fix*: Let typography and hierarchy carry structure; use icons only where they speed scanning.
10. **Repetitive section layouts**: Repeating `Eyebrow → H2 → Subtitle → 3-card grid` four times in a row. *Fix*: Change rhythm every section (narrative split → full-bleed showcase → structured comparison → crisp FAQ → focused CTA).
11. **Excessive drop shadows**: Muddy, multi-layer shadows on flat interfaces. *Fix*: Prefer tonal surface steps and hairline borders (`1px` at low alpha); reserve shadows for true floating layers (popovers, modals, dragged cards).
12. **Unnecessary backdrop blur / glow noise**: Layering radial blurs that tank GPU performance and muddy contrast. *Fix*: Sculpt lighting subtly once or keep surfaces crisp and matte.
13. **Unrelated animations**: Bouncing buttons, spinning badges, or identical fade-up delays on every paragraph. *Fix*: Align motion strictly to [animation-director](../animation-director/SKILL.md) with clear trigger and purpose.
14. **Generic typography & fake proof**: Unpaired default Inter at safe sizes, plus invented testimonials ("Sarah J., CEO of Acme"), fake customer logos, or made-up metrics ("99.9% faster"). *Fix*: Pair expressive fonts purposefully, tune scale/tracking/line-height, and use **only** real supplied content (or clearly marked placeholder slots if requested).

## Refinement Commands (Impeccable-Inspired Passes)

Run these focused passes sequentially or target the specific problem reported by the user. Note: **`animate` is a refinement command inside this workflow** (delegating implementation to `animation-director`), not a standalone skill folder.

| Command | Purpose | Concrete Action |
| --- | --- | --- |
| `critique` | UX & hierarchy review | Rank top 5 issues affecting clarity, focal point, emotional resonance, and user task completion. Be specific ("Color carries 4 conflicting meanings"), never vague. |
| `audit` | Technical quality check | Inspect contrast (via `tools/check-contrast.py`), heading order, semantic HTML, focus states, touch targets (>=44px mobile / >=24px WCAG 2.2), and overflow. |
| `distill` | Ruthless subtraction | Remove decorative cards, redundant wrappers, extra pills, duplicate copy, and visual clutter that doesn't earn its pixels. |
| `typeset` | Typography upgrade | Replace monotonous font defaults, tighten display tracking (`-0.02em` to `-0.04em`), fix line measure (`45ch–75ch`), add `tabular-nums` for data/prices. |
| `layout` | Spatial rhythm fix | Establish consistent spacing scale, break monotonous consecutive sections, improve grid balance and alignment. |
| `harden` | Edge-case resilience | Stress-test empty states, loading skeletons, errors, long/unbroken text, i18n expansion, zero-data charts, and very narrow screens (`360px`). |
| `adapt` | Responsive refinement | Restructure navigation, grids, tables, drawers, and density deliberately for mobile (`360px–390px`), tablet (`768px`), and widescreen (`1440px+`). |
| `animate` | Motion pass | Route to [animation-director](../animation-director/SKILL.md) to add or tighten purposeful, interruptible, reduced-motion-safe transitions and choreography. |
| `polish` | Final craft pass | Align baselines, sharpen hairline borders, unify icon stroke widths, tighten active/focus rings, remove leftover debug styles. |
| `overdrive` | Ambitious upgrade | *Only when explicitly requested*: push craft with bespoke shaders, choreographed scroll timelines, or rich interactive demos while respecting performance & reduced-motion gates. |

## Before / After Verification

Pair this skill with [examples/good-vs-bad/anti-ai-slop-comparisons.md](../../examples/good-vs-bad/anti-ai-slop-comparisons.md) and confirm improvements visually via [frontend-visual-qa](../frontend-visual-qa/SKILL.md). Always record what changed and verify that `frontend-preservation` was never violated.
