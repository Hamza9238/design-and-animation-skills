---
name: design-discovery
description: Concise, conversational frontend preference discovery before writing UI code. Use when starting a new website or app, redesigning an existing interface, or whenever user color preferences, animation style, visual direction, audience, or reference screenshots have not yet been gathered.
license: MIT
compatibility: Framework-independent Agent Skill. Uses tools/inspect-frontend.py when available to infer repo facts instead of asking technical questions.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: discovery
---

# Design Discovery

Gather the essential creative preferences needed to deliver a bespoke interface—without overwhelming the user with a massive questionnaire. Infer technical details from the repository first, ask concise questions with sensible defaults, and **always** present explicit options for color direction and animation style.

## Step 1: Infer Before Asking

On any existing repository, run `python tools/inspect-frontend.py --path .` (or read `package.json`, layout files, and stylesheet configs directly). **Never ask the user** questions the repo already answers:

- Frontend framework (Next.js, React, Vue, Svelte, Astro, Angular, Vanilla)
- Styling system (Tailwind, SCSS, CSS Modules, Styled Components, CSS variables)
- Installed animation libraries (`motion`, `framer-motion`, `gsap`, `three`, `lottie-web`, `lenis`)
- Existing design tokens or brand colors already defined in CSS/config
- Whether the request targets an existing repo (frontend-only) or greenfield project

## Step 2: Ask a Concise, Scannable Set of Questions

Ask at most 4–6 compact items in a single turn. Omit anything the user already stated in their prompt. Always state sensible defaults so the user can simply reply "use defaults" or adjust one line.

1. **Product & Audience** (if unclear): What does this product do, and who uses it primarily (e.g., B2B ops teams, luxury shoppers, developers, patients, creative directors)?
2. **Primary Visual Direction**: Offer 3–4 domain-appropriate options from `styles/` (e.g., minimal, editorial, apple-inspired, cinematic, playful, luxury, brutalist, futuristic). Mention `hand-drawn` or `immersive` only if the user hints at them.
3. **Color Direction — MANDATORY** (see Step 3 below).
4. **Animation Style & Intensity — MANDATORY** (see Step 4 below).
5. **Target Devices & References**: Desktop-first, balanced, or mobile-first? Any screenshot, image, or site URL for color or layout inspiration?

## Step 3: Mandatory Color-Preference Interaction

**Never assume** a user wants purple, blue, black, or white. Always offer a clear way to choose colors:

> **What color direction would you prefer?**
> - Dark and sophisticated
> - Light and minimal
> - Warm and natural
> - Cool and futuristic
> - Vibrant and energetic
> - Luxury and muted
> - Use my brand colors *(paste named color, hex, RGB, or full palette)*
> - I will upload a reference image/screenshot
> - Suggest options based on my product
>
> *Custom color input (e.g. `emerald green`, `#0F766E`, `rgb(15, 118, 110)`, or multiple colors) is always welcome.*

Once the user responds (even with a single color or mood), invoke [color-intelligence](../color-intelligence/SKILL.md) to generate **at least 3 coordinated candidate palettes** with exact HEX values, WCAG contrast checks, and a **visual UI preview**. If they upload a screenshot, invoke [screenshot-to-design-system](../screenshot-to-design-system/SKILL.md) first and confirm scope A / B / C.

## Step 4: Mandatory Animation-Style Selection

Before implementing significant motion, ask the user to choose:

> **What animation style fits this project?** *(Pick 1 primary, optional 1 secondary)*
> 1. **Apple-inspired Fluid Motion** — Natural springs, spatial continuity, interruptible gestures
> 2. **Cinematic Scroll Storytelling** — Scroll-linked reveals, pinned scenes, parallax pacing
> 3. **Playful & Expressive** — Bouncy springs, magnetic hover, elastic micro-feedback
> 4. **Editorial & Kinetic Typography** — Masked headline reveals, typographic pacing
> 5. **Minimal & Subtle** — Quiet opacity/transform transitions, minimal distraction
> 6. **3D & Immersive** — WebGL, shaders, depth/perspective *(mobile & reduced-motion fallback included)*
> 7. **Functional Micro-interactions** — Crisp button, toggle, modal, drawer, and form feedback
> 8. **No Motion / Reduced Motion** — Accessibility-first instant or ultra-subtle state changes
>
> **Intensity**: `subtle` | `balanced` *(default)* | `expressive`

Pass the selection directly to [animation-director](../animation-director/SKILL.md). Always honor system `prefers-reduced-motion: reduce` regardless of the selected style.

## Handling "Just Build It" Requests

When a user explicitly asks not to be questioned and to proceed immediately:
- Choose domain-appropriate defaults (avoiding generic purple/dark/bento defaults).
- Still **briefly present** the chosen color palette (with contrast verification and tokens) and chosen animation style + intensity at the top of your summary so the user can swap either in one reply.
- Still never apply `hand-drawn` or `immersive` WebGL automatically unless requested.

## Output of Discovery

Record a crisp 6-line summary before transitioning to `creative-direction`:

- **Project Type & Mode**: (e.g., #7 Analytics Dashboard — `operate`)
- **Framework / Stack**: (inferred or agreed)
- **Audience & Goal**: (1 sentence)
- **Color Input**: (user choice / hex / screenshot + scope)
- **Animation Selection**: (primary + optional secondary + intensity)
- **Devices & Constraints**: (target viewports, frontend-only boundary, real data rules)
