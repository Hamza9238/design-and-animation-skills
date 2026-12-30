# Zed Editor AI Rules — Premium Frontend Design & Motion Intelligence

Zed reads project instructions from `AGENTS.md` (or `.rules`). Start every frontend design, redesign, color palette, screenshot-to-design, animation, responsive fix, or polish request from `.agents/skills/frontend-design-orchestrator/SKILL.md`.

## Non-Negotiable Rules

1. **Frontend Preservation Mode (Default ON)**: Never touch backend code, API routes, database schemas/migrations, models, services, authentication/authorization, server actions, `.env*`, or deployment infrastructure. Keep all live frontend data/auth/form integrations working and always report every modified file confirming `0` backend files changed.
2. **One Natural-Language Entry Point**: Accept ordinary language (*"Build me a beautiful website"*, *"Make my dashboard look premium"*, *"Add Apple-style animations"*, *"Surprise me"*) or shortcuts (`/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, `/profile`).
3. **Reuse `.design/profile.json`**: Automatically reuse approved project preferences across future pages; never overwrite an existing `.design/` profile or design system without explicit user approval.
4. **Visual Selection & Minimal Dependencies**: Show actual visual palette previews, ask for animation feel instead of library names, inspect `package.json` before adding packages, and support `prefers-reduced-motion`.
5. **Honest Visual QA**: Run browser checks (`360px`–`1440px`) whenever available, explain meaningful problems & fixes clearly, and never claim unexecuted validation.
