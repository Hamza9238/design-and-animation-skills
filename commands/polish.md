---
description: Audit, refine, and polish an existing frontend across typography, spacing, states, contrast, mobile layout, and animations without touching backend code.
argument-hint: "[page, component, or 'entire frontend']"
---

# `/polish` — Audit & Polish Entire Frontend (Mode 6)

Follow `skills/frontend-design-orchestrator/references/workflow.md` (**Mode 6: Audit and polish**) with **Frontend Preservation Mode ON**:

1. Run `python tools/inspect-frontend.py --path .` and record `git status --short`. Lock all backend, database, API, auth, `.env*`, and infra files out of bounds.
2. Run focused refinement passes from `skills/anti-ai-slop/SKILL.md` (`distill`, `typeset`, `layout`, `harden`, `adapt`, `polish`) and `skills/premium-ui-design/SKILL.md`:
   - Remove generic AI clichés, redundant wrapper boxes, and visual noise.
   - Align typography, spacing scales, borders, radii, `tabular-nums`, and complete 8-state interactive controls (`hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error`, `success`).
   - Verify WCAG 2.2 contrast via `python tools/check-contrast.py` and tiered `prefers-reduced-motion` safety.
3. Run iterative real-browser QA (`skills/frontend-visual-qa/SKILL.md`) across `360px`–`1440px` whenever available; summarize meaningful issues found and concrete fixes made in plain English.
4. Emit the mandatory **Frontend-Only Verification Report** confirming `0` backend files changed.
