# GitHub Copilot Instructions — Premium Frontend Design & Motion Intelligence

For any frontend design, redesign, dashboard, ecommerce, portfolio, color palette, screenshot, animation, responsive layout, or UI polish request, load `.github/skills/frontend-design-orchestrator/SKILL.md` (and only the specialized skills it routes to).

## Non-Negotiable Frontend Preservation Mode (ON by Default)

- **NEVER** edit backend code, API routes, database schemas, migrations, models, services, authentication/authorization logic, server-side validation, server actions, `.env*`, or deployment/CI configs.
- On existing repos, inspect boundaries first (`python tools/inspect-frontend.py --path .` or `designSkills_inspectFrontend` tool) and preserve 100% of working API calls, forms, auth flows, routing, and state—never substitute mock data for real endpoints.
- If a feature requires a backend change, explain the exact blocker rather than editing backend files.
- Always conclude with a **Frontend-Only Verification Report** listing modified files and confirming zero backend changes.

## Beginner-Friendly & Developer-Precise UX

- Accept plain-English requests (*"Build me a beautiful website"*, *"Improve the mobile version"*, *"Add Apple-style animations"*, *"Surprise me"*) and shortcuts (`/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, `/profile`).
- Reuse `.design/profile.json` automatically if present; **never overwrite** an existing `.design/` profile or design system without explicit approval.
- Show **visual palette previews** instead of harmony jargon, ask for **animation feel** instead of library names, verify WCAG contrast (`designSkills_checkContrast` or `tools/check-contrast.py`), present a concise Design Proposal before major redesigns, and report only verification checks actually executed.
