---
description: Redesign an existing website, dashboard, or page safely with Frontend Preservation Mode ON (zero backend changes).
argument-hint: "[page, dashboard, or component to redesign]"
---

# `/redesign` — Redesign Existing Frontend Safely (Mode 2)

Follow `skills/frontend-design-orchestrator/SKILL.md` (**Mode 2: Redesign existing website**) with **Frontend Preservation Mode ON by default**:

1. Run `python tools/inspect-frontend.py --path .` and record `git status --short`. Activate `skills/frontend-preservation/SKILL.md` and lock all backend, database, migration, API route, auth, server action, `.env*`, and infrastructure files strictly out of bounds.
2. Check `.design/profile.json` first and reuse approved preferences automatically; **never** overwrite an existing design system or `.design/` profile without explicit user approval.
3. Ask only what cannot be inferred from the repo (supporting visual previews and `"Surprise me"`).
4. For major or multi-file redesigns, show a concise **Design Proposal** (visual direction, palette preview, typography, layout, animation feel, expected frontend files + `0 backend files` confirmation) and request approval first; skip ceremony for small explicit tweaks.
5. Preserve 100% of live API hooks, forms, auth flows, and routes (never replace real data with mocks). If a request needs a backend change, explain the blocker instead of editing backend code.
6. Run `skills/frontend-visual-qa/SKILL.md` and finish with the mandatory **Frontend-Only Verification Report**.
