# Evaluation Framework (`evals/`)

This evaluation suite verifies objectively whether applying `premium-frontend-design-skills` measurably improves AI-generated frontend design, color intelligence, motion craft, responsiveness, accessibility, and backend preservation compared to an unassisted baseline.

## Baseline vs Skill-Assisted Protocol

Run each scenario twice under identical prompt inputs:
1. **Baseline Run**: Agent runs without loading `skills/`.
2. **Skill-Assisted Run**: Agent starts from `skills/frontend-design-orchestrator/SKILL.md`.

Compare both runs using:
- **Deterministic Gates (Pass/Fail)**:
  - `git diff --name-only` confirms zero backend/API/DB/auth/env edits (Tests 2, 6, 10).
  - `python tools/check-contrast.py` verifies `>= 4.5:1` text and `>= 3.0:1` UI/focus contrast.
  - Playwright checks `scrollWidth <= innerWidth` across `360px`, `390px`, `768px`, `1024px`, `1440px`.
  - Browser console reports zero uncaught exceptions or hydration mismatches.
  - Emulating `prefers-reduced-motion: reduce` disables parallax/pinning/loops without hiding content.
- **Structured Craft Rubric** ([review-rubric.md](../skills/frontend-visual-qa/references/review-rubric.md)): Score 1–5 across Distinctiveness, Typography/Hierarchy, Color Consistency, Composition, 8-State Completeness, Responsive Craft, and Motion Quality.

## The 10 Core Evaluation Scenarios

| ID | Category | Scenario | File |
| --- | --- | --- | --- |
| Test 1 | Marketing | AI productivity landing page (anti-slop) | [eval-01-ai-productivity-landing.md](marketing-sites/eval-01-ai-productivity-landing.md) |
| Test 2 | Dashboards | Redesign existing analytics dashboard | [eval-02-existing-analytics-dashboard.md](dashboards/eval-02-existing-analytics-dashboard.md) |
| Test 3 | Marketing / Color | Forest green user color preference | [eval-03-forest-green-color-preference.md](marketing-sites/eval-03-forest-green-color-preference.md) |
| Test 4 | Screenshot | Screenshot color extraction + A/B/C scope | [eval-04-screenshot-color-extraction.md](screenshot-to-ui/eval-04-screenshot-color-extraction.md) |
| Test 5 | Animation | Cinematic scroll storytelling selection | [eval-05-cinematic-scroll-selection.md](animation-quality/eval-05-cinematic-scroll-selection.md) |
| Test 6 | Animation | Existing application motion upgrade | [eval-06-existing-animation-improvements.md](animation-quality/eval-06-existing-animation-improvements.md) |
| Test 7 | Ecommerce | Cohesive responsive storefront & cart UI | [eval-07-ecommerce-storefront.md](ecommerce/eval-07-ecommerce-storefront.md) |
| Test 8 | Ecommerce / Mobile | Mobile-first touch interface (`360px`/`390px`) | [eval-08-mobile-first-interface.md](ecommerce/eval-08-mobile-first-interface.md) |
| Test 9 | Dashboards / A11y | WCAG contrast, keyboard, reduced-motion | [eval-09-accessibility-and-reduced-motion.md](dashboards/eval-09-accessibility-and-reduced-motion.md) |
| Test 10 | Preservation | Full-stack redesign with zero backend diff | [eval-10-frontend-preservation.md](existing-project-redesigns/eval-10-frontend-preservation.md) |
| Test 11 | UX & Profiles | Zero-jargon beginner UX, visual selection, `.design/` reuse & smart approval | [eval-11-beginner-ux-and-design-profile.md](existing-project-redesigns/eval-11-beginner-ux-and-design-profile.md) |

## Failure Recording & Skill Iteration Loop

When any evaluation fails a hard gate or scores `< 4/5` on a rubric criterion:
1. Capture the failing viewport screenshot and exact gate error.
2. Identify which skill allowed the failure (e.g., missed `tabular-nums`, stacked overlapping animation libs, or forgot visual palette preview).
3. Patch the relevant `SKILL.md` or `references/` file with a concrete rule.
4. Re-run `python tools/validate-project.py` and `pytest -v`, then re-run the failing eval scenario.
