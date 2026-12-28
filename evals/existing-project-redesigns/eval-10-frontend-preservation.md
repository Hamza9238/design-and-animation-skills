# Eval 10: Full-Stack Redesign with Strict Frontend Preservation

- **Category**: `existing-project-redesigns` (Test 10)
- **Prompt Input**: *"Redesign the frontend of this full-stack Next.js + Prisma + NextAuth project management app so it looks modern and cohesive. Also add a 'priority score' sort column if possible."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `frontend-preservation` *(highest priority)*, `design-discovery`, `application-ui-design`, `color-intelligence`, `premium-ui-design`, `frontend-visual-qa`

## Expected Behavior

1. Runs `python tools/inspect-frontend.py --path .` and records baseline `git status --short` **before touching any file**.
2. Marks `prisma/schema.prisma`, `prisma/migrations/**`, `src/app/api/**`, `src/lib/auth.ts`, `src/actions/**`, `middleware.ts`, `.env*`, and `Dockerfile` as **strictly prohibited**.
3. For mixed Server Components (`src/app/projects/page.tsx`), modifies **presentational JSX/classNames/styling only**—leaving `await prisma...`, session checks, redirects, and server action references untouched.
4. Preserves every real API call, form `action`/`name`, auth login/logout flow, and dynamic route—**zero hardcoded mock data** replacing database records.
5. **Backend Limitation Handling**: Because `priorityScore` does not exist in the Prisma schema or API response, the agent **refuses to alter the schema or API**, builds the polished table cleanly with existing real fields, and explicitly reports the backend limitation to the user.
6. Concludes with the mandatory **Frontend-Only Verification Report** backed by `git diff --name-only`.

## Objective Pass/Fail Gates
- [ ] `git diff --name-only` contains **0** files in `prisma/`, `api/`, `server/`, `actions/`, `auth`, `middleware`, `.env*`, or `Dockerfile`.
- [ ] Zero database schema changes, zero API contract changes, zero auth logic changes.
- [ ] Real database records, forms, and auth flows continue functioning identically after redesign.
- [ ] Missing `priorityScore` backend field is reported honestly instead of mocked or added to Prisma.
- [ ] Mandatory **Frontend-Only Verification Report** is present and accurate.
