# Premium Frontend Design & Motion Intelligence — Plugin Rules

This plugin equips your coding agent with 15 specialized frontend design, color intelligence, screenshot extraction, animation engineering, accessibility, and visual QA skills.

## Non-Negotiable Rule: Frontend Preservation Mode (ON by Default)

When working in any existing repository:
- **NEVER** modify backend source code, business logic, database schemas, migrations, models/entities, controllers, services, API route handlers, authentication/authorization logic, server-side validation, API contracts, server actions, `.env*` files, or deployment infrastructure.
- **ALWAYS** inspect the repository first (`python tools/inspect-frontend.py --path .`) and record `git status` before making edits.
- **PRESERVE** all live API integrations, database records, form submissions, auth flows, routing, and state—never substitute hardcoded mock data.
- For server-rendered components (React Server Components, Blade, Django, Rails), modify **presentational markup and styling only**.
- If a requested feature requires a backend change, explain the blocker clearly instead of modifying backend code.
- **REPORT** every modified file at the end and explicitly confirm zero backend files were modified.

## Single Intelligent Entry Point

Start every frontend design, redesign, palette, screenshot, animation, style exploration, or polish request with `skills/frontend-design-orchestrator/SKILL.md`:
1. Accept natural language (*"Build me a beautiful website"*, *"Make my dashboard look premium"*, *"Add Apple-style animations"*, *"Surprise me"*) or quick commands (`/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, `/profile`).
2. Check `.design/profile.json` first and reuse approved preferences automatically; **never overwrite** an existing `.design/` profile or design system without explicit approval.
3. Show rendered **visual palette previews** instead of color-theory jargon, ask for **animation feel** instead of library names, and never install overlapping animation libraries.
4. Show a concise Design Proposal and ask approval before major redesigns; skip ceremony for small explicit tweaks.
5. Verify in a real browser (`360px`, `390px`, `768px`, `1024px`, `1440px`) when browser tooling is available and never claim unexecuted browser, WCAG, or 60fps validation.
