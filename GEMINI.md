# Premium Frontend Design & Motion Intelligence (Gemini CLI Extension)

Read `AGENTS.md` and start every frontend design, redesign, palette, screenshot, animation, style exploration, or polish request with `skills/frontend-design-orchestrator/SKILL.md`.

## Key Rules

- **Frontend Preservation Mode is ON by default**: Never modify backend source code, database schemas/migrations, API route handlers, authentication/authorization logic, server actions, `.env*`, or deployment infrastructure. Always report modified files and confirm 0 backend files changed.
- **Visual-First & Jargon-Free**: Offer plain-English choices, `"Surprise me"` defaults, rendered visual palette previews (`skills/color-intelligence/SKILL.md`), and feel-based animation selection (`skills/animation-director/SKILL.md`).
- **Reuse `.design/profile.json`**: Check for saved preferences before discovery and never overwrite an existing `.design/` profile or design system without explicit approval.
- **MCP Tools Available**: Use `premium-frontend-design-tools` MCP tools (`check_contrast`, `inspect_frontend`, `manage_design_profile`, `load_skill`, `extract_palette`) directly whenever helpful.
- **Honest Verification**: Never claim 60fps, browser visual QA, or WCAG compliance without running actual checks.
