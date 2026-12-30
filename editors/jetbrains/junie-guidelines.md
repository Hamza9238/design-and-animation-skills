# JetBrains Junie Guidelines — Premium Frontend Design & Motion Intelligence

Use `.agents/skills/frontend-design-orchestrator/SKILL.md` as the single entry point for all frontend UI/UX design, redesign, color palette, screenshot analysis, animation, responsive layout, and visual polish tasks across IntelliJ IDEA, WebStorm, PyCharm, PhpStorm, Rider, and GoLand.

## Strict Frontend-Only Preservation (ON by Default)

- **NEVER** modify backend controllers, services, entities, database schemas, migrations, API routes, server actions, authentication/authorization code, `.env*`, or deployment configs.
- Inspect the project first (`python tools/inspect-frontend.py --path .`) and keep every working API integration, form submission, auth guard, and route untouched.
- If a requested UI feature requires a backend change, report the exact blocker rather than editing server code.
- Always list every modified file at completion and confirm `0` backend files were modified.

## Design & Motion Workflow

1. Check `.design/profile.json` first and reuse approved preferences across pages; **never overwrite** an existing `.design/` profile or design system without explicit user approval.
2. Run concise progressive discovery accepting natural language and `"Surprise me"`, showing rendered visual palette previews (`color-intelligence`) and asking for animation feel (`animation-director`) rather than library jargon.
3. Show a concise 6-point Design Proposal before major redesigns; skip formal proposals for small explicit tweaks.
4. Keep dependencies minimal (never install overlapping animation libraries), verify WCAG 2.2 contrast and `prefers-reduced-motion`, and report only visual/browser/performance checks actually run.
