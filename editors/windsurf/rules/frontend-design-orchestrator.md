---
trigger: always_on
description: Premium Frontend Design & Motion Intelligence orchestrator rules and default-on Frontend Preservation Mode for Windsurf Cascade.
---

# Premium Frontend Design & Motion Intelligence (Windsurf Rules)

Always route frontend design, UI/UX redesign, color palette, screenshot extraction, animation, responsive mobile, and visual polish requests through `.windsurf/skills/frontend-design-orchestrator/SKILL.md`:

- **Frontend Preservation Mode (ON by Default)**: Never touch backend code, API route handlers, database schemas/migrations, models, services, authentication/authorization, server actions, `.env*`, or deployment configs. Keep all live frontend integrations intact and report every modified file (confirming 0 backend files changed).
- **Natural Language & Quick Commands**: Handle plain-English prompts (*"Make my dashboard look premium"*, *"Add Apple-style animations"*, *"Surprise me"*) as well as `/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, and `/profile`.
- **`.design/` Profile Reuse & Safety**: Reuse `.design/profile.json` automatically across pages; never overwrite an existing design profile or design system without explicit user approval.
- **Visual-First Discovery**: Show rendered visual palette previews instead of raw hex lists, ask for animation experience instead of library names, scale approval proposals to risk, and inspect `package.json` before adding dependencies.
- **Honest Visual QA**: Run browser checks (`360px`, `390px`, `768px`, `1024px`, `1440px`) when available, summarize real fixes plainly, and never claim unmeasured 60fps or WCAG verification.
