# Visual QA Objective Gates & Review Rubric

Do not rely solely on subjective "looks nice" opinions. Fail the build and fix any **Hard Gate** before doing subjective polish.

## Part 1: Hard Objective Pass/Fail Gates

Every interface MUST pass all 10 objective gates:

| Gate | Requirement | How to Verify |
| --- | --- | --- |
| **G1. Backend Untouched** | Zero modifications outside permitted frontend files on existing repos | `git status --short` & `git diff --name-only` |
| **G2. Zero Console / Page Errors** | Zero uncaught JS exceptions, hydration mismatches, or failed critical assets | Browser console / Playwright `pageerror` listener |
| **G3. Zero Horizontal Overflow** | `document.documentElement.scrollWidth <= window.innerWidth` at `360`, `390`, `768`, `1024`, `1440` | Playwright DOM assertion |
| **G4. WCAG Contrast Pass** | `>= 4.5:1` normal text, `>= 3.0:1` large text, UI borders & focus rings across light/dark modes | `python tools/check-contrast.py` + computed style check |
| **G5. Keyboard & Visible Focus** | All interactive controls reachable via `Tab`, actionable via `Enter`/`Space`, dismissible via `Esc`, visible `:focus-visible` outline | Real keyboard walkthrough |
| **G6. Touch Target Sizing** | Interactive mobile controls `>= 44×44px` target (minimum WCAG 2.2 `24×24px` with spacing) | DOM bounding-box assertion at `360px`/`390px` |
| **G7. Semantic & Form Accessibility** | Single `<h1>`, logical heading hierarchy, explicit `<label>` per input, `alt` on informative images, `aria-invalid`/`aria-describedby` on errors | DOM/a11y tree inspection / axe |
| **G8. Reduced-Motion Safety** | Emulating `prefers-reduced-motion: reduce` disables parallax/pinning/bounce/WebGL loops while keeping all content visible & interactive | Playwright `emulateMedia({ reducedMotion: "reduce" })` |
| **G9. Live Integrations Preserved** | Real API calls, forms, auth flows, routes, and database tables still render/submit real data | End-to-end interaction verification |
| **G10. Authentic Proof Only** | Zero fabricated testimonials, fake partner logos, or made-up stats | Copy & visual audit |

## Part 2: Craft & Engineering Rubric (Score 1–5 Each)

Target **>= 4/5** in every applicable category before finishing:

1. **Visual Distinctiveness & Creative Concept**: Feels bespoke to the domain; avoids generic AI clichés (purple gradients, 3 identical cards, gratuitous bento/glows).
2. **Typography & Visual Hierarchy**: Clear 4-level ladder, purposeful font pairing, tight display tracking, comfortable measure, tabular numerals on numbers, unmistakable single primary CTA per fold.
3. **Color System Consistency**: Faithful to the user's chosen palette/screenshot; cohesive tinted neutrals; semantic status separation (`danger` != `primary`); no stray hardcoded hex mismatches.
4. **Spacing, Alignment & Composition**: Consistent modular scale, aligned baselines, balanced whitespace, varied section rhythm, concentric border radii.
5. **Component State Completeness**: Hover, focus-visible, active, disabled, loading, empty, error, and success states all styled and functional.
6. **Responsive Craft**: Mobile (`360px`, `390px`) feels intentionally designed for touch—not awkwardly squished desktop.
7. **Motion Quality & Interruptibility** *(when animated)*: Matches selected animation style & intensity; fast exits; smooth mid-flight interruption; compositor-only properties; clean unmount teardown.
