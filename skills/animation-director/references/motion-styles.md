# The 8 Animation Styles & Calibration Matrix

Use this specification to configure timing, physics, choreography, and scope once the user selects a primary style, optional secondary style, and intensity (`subtle` | `balanced` | `expressive`).

## Style 1: Apple-inspired Fluid Motion
- **Characteristics**: Damped natural spring physics, smooth spatial continuity (elements emerge from their trigger), 1:1 pointer/drag tracking, momentum projection on flick, subtle scale (`0.96–1.0`), interruptible mid-flight transitions.
- **Best For**: Premium product sites, SaaS applications, dashboards, mobile-first web apps.
- **Tech Fit**: CSS + Motion.dev springs (`stiffness: 350–450, damping: 28–36, mass: 1`).
- **Avoid**: Cartoon overshoot bounce or sluggish 900ms transitions on everyday buttons.

## Style 2: Cinematic Scroll Storytelling
- **Characteristics**: Scroll-triggered narrative chapters, scrubbed timelines, selective pinned sections, gentle parallax depth, large-scale image/product reveals, deliberate pacing between quiet and dramatic moments.
- **Best For**: Product launches, agencies, portfolios, creative marketing sites.
- **Tech Fit**: GSAP + ScrollTrigger (optionally paired with Lenis smooth scroll) or Motion.dev `scroll()`.
- **Avoid**: Pinning every single section, hijacking scroll speed unpredictably, or breaking mobile touch scrolling (`ScrollTrigger.matchMedia()` simplifies mobile cleanly).

## Style 3: Playful & Expressive
- **Characteristics**: Bouncy under-damped springs (`damping: 14–20`), subtle magnetic cursor pull on key CTAs, tactile hover lift, elastic toggles, expressive SVG icon reactions.
- **Best For**: Consumer apps, creative platforms, lifestyle brands, friendly educational tools.
- **Tech Fit**: Motion.dev + SVG animations + CSS micro-states.
- **Avoid**: Letting bounce interfere with form input accuracy, reading focus, or accessibility.

## Style 4: Editorial & Kinetic Typography
- **Characteristics**: Line-masked headline reveals (`overflow: hidden` mask with vertical slide), crisp word/character pacing, slow editorial eases (`cubic-bezier(0.22, 1, 0.36, 1)`), image-and-text choreography, dignified negative space.
- **Best For**: Publications, portfolios, luxury/fashion, editorial agencies, storytelling pages.
- **Tech Fit**: CSS mask reveals, Motion.dev stagger, or GSAP SplitText/timelines.
- **Avoid**: Splitting long paragraphs into 400 individual animated `<span>` nodes (hurts DOM performance and screen readers—always add `aria-label` on the parent heading and `aria-hidden="true"` on split spans).

## Style 5: Minimal & Subtle
- **Characteristics**: Small opacity transitions (`120–200ms`), micro-shifts (`4–8px` max), quiet hover/focus indicators, crisp panel crossfades, zero theatrical spectacle.
- **Best For**: Enterprise apps, financial platforms, healthcare, productivity tools, data dashboards, documentation.
- **Tech Fit**: Pure CSS transitions (zero extra JS animation dependency needed).
- **Avoid**: Zero feedback at all (instant jarring pop-ins on modals/dropdowns still benefit from a crisp `140ms` opacity/scale cue).

## Style 6: 3D & Immersive *(Strictly Opt-In)*
- **Characteristics**: WebGL canvases, interactive shaders, fluid backgrounds, 3D product inspection, subtle pointer perspective, spatial camera movement.
- **Best For**: Creative agencies, gaming sites, luxury/hardware product launches, interactive portfolios.
- **Tech Fit**: Three.js / React Three Fiber or scoped WebGL fluid canvas with DPR cap (`<= 2`), IntersectionObserver pause, mobile simplified fallback, and static reduced-motion fallback.
- **Avoid**: Blocking First Contentful Paint, overheating mobile batteries, or obscuring body text legibility.

## Style 7: Functional Micro-interactions
- **Characteristics**: Tactile button press (`scale(0.97–0.98)`), crisp switch/toggle thumbs, segmented-control sliding indicator, smooth dropdown/modal/drawer reveals, inline validation shakes (gentle, reduced-motion safe), skeleton shimmers, toast enter/exit.
- **Best For**: Dashboards, SaaS workspaces, ecommerce carts/filters, complex application UIs.
- **Tech Fit**: Pure CSS + Motion.dev `layoutId` / transitions (if React/Vue).
- **Avoid**: Adding decorative scroll reveals to productivity workspaces.

## Style 8: No Motion / Reduced Motion
- **Characteristics**: Zero decorative motion; instant or ultra-subtle (`<= 100ms`) opacity-only state indicators; accessibility-first clarity; instant route/modal swaps.
- **Best For**: Motion-sensitive users, clinical/safety-critical software, high-speed trading/ops tools.
- **Tech Fit**: Pure CSS with crisp focus/hover color shifts and zero transform movement.

## Intensity Calibration & Pairing

| Intensity | Distance (`translateY/X`) | Duration Multiplier | Stagger Gap | Scope |
| --- | --- | --- | --- | --- |
| `subtle` | `4–10px` | `0.85×` | `20–35ms` | Key state changes & primary landmarks only |
| `balanced` | `10–20px` | `1.0×` | `40–60ms` | Hero, focal sections, interactive controls |
| `expressive` | `20–36px` | `1.15×` | `55–80ms` | Full narrative chapters, gestures, hero spectacle |

**Safe Primary + Secondary Pairings**:
- Style 2 (Cinematic Scroll) + Style 7 (Functional Micro-interactions)
- Style 4 (Editorial Typography) + Style 5 (Minimal & Subtle)
- Style 6 (3D & Immersive hero) + Style 1 (Apple-inspired UI chrome)
- Style 1 (Apple-inspired) + Style 7 (Functional Micro-interactions)
