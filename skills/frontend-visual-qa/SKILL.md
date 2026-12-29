---
name: frontend-visual-qa
description: Mandatory iterative real-browser visual quality assurance skill using Playwright/DevTools across 360px, 390px, 768px, 1024px, and 1440px viewports plus reduced-motion, contrast, interaction, and objective pass/fail gates. Use after implementing or modifying any frontend interface before declaring the task done.
license: MIT
compatibility: Framework-independent Agent Skill. Works with Playwright, browser automation tools, Chrome DevTools, Lighthouse, and existing project test suites.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: quality-assurance
---

# Frontend Visual Quality Assurance

**Never stop immediately after writing frontend code.** Code that looks neat in an editor routinely ships with clipped headlines, horizontal mobile scrollbars, broken image aspect ratios, low-contrast muted text, or janky transitions when rendered in a real browser.

## The Mandatory 13-Step Iterative QA Loop

1. **Inspect the existing interface** (baseline screenshots on redesigns).
2. **Confirm the design brief & objective criteria** (from `creative-direction`, `color-intelligence`, `animation-director`).
3. **Implement the frontend changes** (strictly respecting `frontend-preservation`).
4. **Run the frontend locally** (dev server or preview build).
5. **Open it in a real browser** (Playwright or browser automation tool).
6. **Capture screenshots** across the standard responsive matrix:
   - `360px` (compact mobile)
   - `390px` (modern mobile)
   - `768px` (tablet)
   - `1024px` (laptop)
   - `1440px` (desktop)
   *(Adjust the viewport set only when project requirements specify additional targets such as `1920px` ultrawide kiosks.)*
7. **Inspect every rendered screenshot** directly (see [references/screenshot-review.md](references/screenshot-review.md)).
8. **Identify visual, typographic, contrast, and layout inconsistencies** using [references/review-rubric.md](references/review-rubric.md).
9. **Inspect animations**: timing, easing, choreography, rapid-input interruptibility, scroll behavior, mobile touch feel, and `prefers-reduced-motion: reduce`.
10. **Test real interactions**: navigation, drawers, modals, dropdowns, forms, validation errors, filters, tabs, keyboard `Tab` / `Enter` / `Esc`, and preserved API/data flows.
11. **Fix the highest-impact issues first** (hard gates before micro-polish).
12. **Capture fresh screenshots** across affected viewports and states.
13. **Repeat** until all objective gates pass and visual craft meets the rubric.

## Honest Verification & Plain-English Review Summary (Non-Negotiable)

- **Show meaningful problems and concrete fixes**: Summarize QA findings in plain language anyone can understand (e.g., *"Mobile navigation overlapped the hero headline at 390px → converted to a compact single-row bar with slide-over menu"* and *"Muted subtitle text had 2.9:1 contrast → darkened to 5.4:1 for easy reading"*), rather than dumping raw DOM logs.
- **Never claim 60fps** without actual frame-timing/DevTools Performance measurement.
- **Never claim WCAG compliance** without running `python tools/check-contrast.py` and real keyboard/DOM accessibility checks (e.g., axe-core / Lighthouse / Playwright accessibility snapshot).
- **Never fake a browser review**: If no browser runtime or local server can run in the current environment, explicitly report what static checks ran (contrast script, build, unit tests) and state honestly that real-browser visual QA was not performed.
- **Run existing project test suites** (unit, lint, typecheck, e2e) whenever present and report real pass/fail output.

## Reference Files (Load On Demand)

- [references/review-rubric.md](references/review-rubric.md) — Objective pass/fail gates & weighted visual/motion/a11y scoring rubric
- [references/screenshot-review.md](references/screenshot-review.md) — Playwright capture scripts & rendered-pixel audit protocol
- [references/responsive-review.md](references/responsive-review.md) — Viewport-by-viewport responsive verification checklist (`360px`–`1440px`)
