---
name: frontend-preservation
description: Non-negotiable frontend-only safety boundary for existing projects. Prevents any modification to backend code, APIs, database schemas, auth/authorization, server actions, env files, or deployment configs, preserves all live integrations, and produces a verified file-change report. Use on every existing repository before making edits.
license: MIT
compatibility: Framework-independent Agent Skill. Uses git and optional tools/inspect-frontend.py to verify frontend-only changes.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: safety
---

# Frontend Preservation (Non-Negotiable — ON by Default)

**Frontend Preservation Mode is ALWAYS enabled by default on every existing project**—users never have to ask for it or remember a flag. When redesigning, polishing, or animating an existing repository, **NEVER modify the backend**. Visual polish must never destroy working functionality or alter server-side contracts.

## Mandatory 6-Step Pre-Change Audit

Before editing a single file in an existing project:

1. **Inspect the repository structure**: Run `python tools/inspect-frontend.py --path .` (or inspect directory layout manually).
2. **Identify frontend vs backend responsibilities**: Classify every relevant directory and file into `safe_frontend` or `prohibited_backend`.
3. **Inspect the existing frontend framework and architecture**: Framework, router (App Router, Pages Router, Vue Router, SvelteKit), styling solution, state management, component library, animation packages.
4. **Identify API integrations and data dependencies**: Note all `fetch`/Axios/React Query/SWR/GraphQL calls, form submissions, auth hooks, URL query params, and server-action imports consumed by target components.
5. **Record current Git status and existing changes**: Run `git status --short` (and save the baseline list of already-modified files so you can distinguish your edits from the user's prior work).
6. **Establish the safe edit allowlist**: Write down explicitly which files you plan to modify before starting.

## Strictly Prohibited Modifications

**DO NOT** create, modify, rename, or delete:

- Backend source code (Node/Express/Fastify/Nest, Python/Django/Flask/FastAPI, Ruby/Rails, Go, Java, PHP/Laravel, .NET, etc.)
- Backend business logic
- Database schemas (`schema.prisma`, `drizzle/`, SQL definitions)
- Database migrations and seed scripts
- Models, entities, repositories, and ORMs
- Backend controllers and services
- API route handlers (`app/api/**`, `pages/api/**`, `routes/api.*`, `server/api/**`)
- Authentication implementation (NextAuth/Auth.js config, JWT/session logic, OAuth callbacks, middleware auth checks)
- Authorization and RBAC/permission logic
- Server-side validation schemas used by APIs/actions
- API contracts, request payloads, or response structures
- Existing server actions (`"use server"` functions, loaders' data logic, mutations)
- Backend environment variables (`.env`, `.env.local`, `.env.production`, etc.)
- Backend configuration (`next.config.*` server rewrites/headers, `tsconfig` backend paths, ORM configs)
- Deployment infrastructure (`Dockerfile`, `docker-compose.*`, CI/CD workflows, Terraform, Kubernetes, serverless configs)
- Existing database connections and connection pools

## Permitted Frontend Work

You **may** modify:

- HTML and presentational JSX / TSX
- React, Vue, Svelte, Astro, Angular, and frontend template files (presentation layer)
- CSS, SCSS, Less, CSS Modules, and Tailwind utility classes / theme tokens
- Client-side animations, transitions, and motion utilities
- Frontend design tokens (`tokens.css`, `globals.css`, `tailwind.config.*` theme section)
- Frontend typography (font imports, sizes, weights, tracking, line heights)
- Frontend layouts, grids, spacing, and visual hierarchy
- Frontend navigation markup and client-side drawer/menu presentation
- UI component structure and visual sub-components (preserving prop/event contracts)
- Client-side interaction behavior (hover, focus, transitions, view toggles, UI-only state)
- Responsive styling and container/media queries
- Frontend assets, icons, SVGs, and frontend-only static images

### Mixed Server-Rendered Components (Critical Rule)

In Next.js App Router (React Server Components), Remix, SvelteKit, Laravel Blade, Django, or Rails:

- You **may** change **presentational markup, classNames, layout wrappers, and styling** only.
- You **must NOT** change server-side data fetching (`await db...`, `fetch(...)`, `loader`, `getServerSideProps`), server actions, authorization/redirect checks, or business logic.
- When adding interactive client motion or UI state (like tabs/drawers/animations), extract a small `"use client"` presentational wrapper component that receives serialized data as props rather than converting a data-fetching Server Component into a client component.

## Preserve Existing Functionality

If a component currently does any of the following, keep the **exact** integration intact:

- Fetches data from an API or query hook (preserve URL, params, loading/error states, types)
- Displays database records (preserve keys, field names, empty-state guards, pagination)
- Submits forms (preserve `name`, `id`, `type`, `value`, `onSubmit`, `action`, CSRF tokens, validation error bindings)
- Handles authentication (preserve login/logout/signup flows, protected routes, error messages)
- Updates application state (preserve store actions, URL search params, context providers)
- Performs navigation (preserve `href`, route paths, dynamic params, active-route logic)
- Uses existing server actions (preserve action reference and `FormData` contract)

**Never** replace real production API calls or database records with hardcoded mock/demo data.

## When Backend Limitations Block a Feature

If a requested frontend feature cannot be built purely in the frontend (e.g., missing sort/filter endpoint, missing field in API response, missing role permission, missing pagination total):

1. Do **NOT** edit the backend.
2. Implement the best honest frontend state supported by the existing data (or omit the unsupported control).
3. Clearly report the backend limitation and propose what backend change would be needed—letting the user decide whether to handle it separately.

## Mandatory Post-Change Verification Report

End **every** existing-project transformation with this exact section (verified via `git status --short` and `git diff --name-only`):

```markdown
### Frontend-Only Verification Report
- **Baseline git status**: [clean / list of pre-existing modified files]
- **Files modified by this task**:
  - `path/to/file.tsx` — [presentational/styling/animation change]
- **Files created by this task**:
  - `path/to/new-ui-component.tsx` — [purpose]
- **Backend verification**:
  - Backend source code modified: **NO (0 files)**
  - Database schemas / migrations / models modified: **NO (0 files)**
  - API routes / contracts / server actions modified: **NO (0 files)**
  - Auth / authorization / env / infra modified: **NO (0 files)**
- **Preserved integrations**: [brief confirmation of API calls, forms, auth, routing kept intact]
- **Backend limitations encountered**: [None / exact description]
```
