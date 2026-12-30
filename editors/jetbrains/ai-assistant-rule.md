# JetBrains AI Assistant Rule — Premium Frontend Design & Motion Intelligence

Place this file in `.aiassistant/rules/frontend-design.md` (configured to trigger **Always** or via `#rule:frontend-design`).

## Entry Point & Skill Discovery

Load `.agents/skills/frontend-design-orchestrator/SKILL.md` for all frontend design, dashboard redesign, color palette, screenshot extraction, animation, responsive mobile, and visual polish work. Use progressive disclosure: read only the specialized `SKILL.md` and `references/` files routed for the current task.

## Mandatory Safeguards

- **Frontend Preservation Mode (Default ON)**: Never modify backend source files, database schemas/migrations, API routes, auth/authorization, server actions, `.env*`, or CI/deployment files. Preserve all live API fetches, forms, and navigation. End every redesign with a verified modified-file report confirming 0 backend changes.
- **`.design/` Profile Persistence**: Reuse `.design/profile.json` automatically; never overwrite an existing design system or `.design/` profile without explicit user approval.
- **Visual-First & Honest QA**: Show rendered color previews instead of hex lists, ask for animation feel instead of library names, enforce WCAG 2.2 contrast and `prefers-reduced-motion`, and never claim unexecuted browser or 60fps checks.
