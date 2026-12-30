# Cline Rules — Premium Frontend Design & Motion Intelligence

Route all frontend design, UI/UX redesign, palette generation, screenshot analysis, animation, responsive mobile, and visual polish tasks through `.agents/skills/frontend-design-orchestrator/SKILL.md`.

## Mandatory Guardrails

1. **Frontend Preservation Mode (Default ON)**: Never modify backend source code, API route handlers, database schemas/migrations, controllers, services, auth/authorization, server actions, `.env*`, or deployment files. Preserve every working API integration, form submission, and auth flow. Always finish with a modified-file report confirming 0 backend edits.
2. **Progressive Disclosure**: Load only the specific skills under `.agents/skills/` matched to the task rather than reading every skill file into context.
3. **Visual-First Interaction**: Infer framework/CSS/animation dependencies from the repo automatically; show rendered visual color previews (`color-intelligence`), ask for animation feel (`animation-director`), support `"Surprise me"`, and present a short Design Proposal before major redesigns (skip for small explicit tweaks).
4. **`.design/` Profile Protection**: Check `.design/profile.json` first and reuse approved preferences across pages; never overwrite an existing profile without explicit user approval.
5. **Honest Verification**: Verify contrast and browser rendering (`360px`–`1440px`) whenever available; never fabricate testimonials, benchmarks, or unexecuted 60fps/WCAG claims.
