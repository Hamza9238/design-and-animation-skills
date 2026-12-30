---
description: Fix and upgrade mobile, tablet, laptop, and desktop layouts (360px to 1440px) with intentional touch ergonomics and zero overflow.
argument-hint: "[page, component, or 'entire app']"
---

# `/responsive` — Mobile & Multi-Viewport Upgrade (Mode 6)

Follow `skills/premium-ui-design/references/layout-systems.md`, `skills/anti-ai-slop/SKILL.md` (`adapt`), and `skills/frontend-visual-qa/references/responsive-review.md`:

1. Inspect the repository via `python tools/inspect-frontend.py --path .` (Frontend Preservation Mode ON — never alter backend APIs, data shapes, or auth).
2. Automatically analyze existing responsive layout patterns without quizzing the user on breakpoint pixels.
3. Build **intentional mobile compositions** (`360px` and `390px`) rather than squishing desktop views:
   - Eliminate horizontal overflow (`scrollWidth <= innerWidth` across `360px`, `390px`, `768px`, `1024px`, `1440px`).
   - Convert dense headers into clean mobile drawers or thumb-zone bottom navigation (`>= 44×44px` tap targets).
   - Ensure zero hover-only controls on touch screens, `>= 16px` input font size (preventing iOS zoom), `100dvh`/`env(safe-area-inset-bottom)` drawers, and clean mobile table scroll/card layouts.
   - Simplify heavy desktop scroll-pinning or WebGL effects cleanly on `< 1024px`.
4. Inspect live viewports in a real browser when available, summarize every fix clearly, and emit the Frontend-Only Verification Report.
