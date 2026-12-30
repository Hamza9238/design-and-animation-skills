# Roo Code Rules — Premium Frontend Design & Motion Intelligence

For every frontend design, website creation, dashboard redesign, animation upgrade, color palette, screenshot-to-design, or visual polish task, begin with `.agents/skills/frontend-design-orchestrator/SKILL.md`.

## Core Rules

1. **Frontend Preservation Mode (Default ON)**: Strictly prohibit edits to backend source files, database schemas/migrations, API routes, server actions, authentication/authorization, `.env*`, and deployment infrastructure. Keep all live frontend data integrations working (never replace real APIs with mocks). Report all modified files and confirm 0 backend changes.
2. **Six Automatic Working Modes**: Detect and route smoothly across *Create new website* (`/design`), *Redesign existing website* (`/redesign`), *Add or improve animations* (`/animate`), *Screenshot to design* (`/from-screenshot`), *Explore visual styles* (`/explore-styles`), and *Audit and polish* (`/critique`, `/polish`, `/responsive`).
3. **`.design/` Project Memory**: Check `.design/profile.json` before running discovery and reuse approved colors, fonts, style, and motion preferences across new pages. Never overwrite an existing `.design/` profile or design system without explicit approval.
4. **Visual Selection & Minimal Dependencies**: Show actual visual palette previews, ask for animation experience instead of library names, inspect `package.json` before adding libraries, never stack overlapping animation engines, and honor `prefers-reduced-motion`.
5. **Honest Review**: Run real-browser checks (`360px`–`1440px`) when tooling is available, summarize concrete fixes in plain language, and never claim unexecuted validation.
