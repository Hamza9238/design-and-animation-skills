# Framework & Tooling Integrations

`premium-frontend-design-skills` is framework-independent at the instruction layer and adapts cleanly to whatever frontend stack the target project already uses.

## Frontend Frameworks

### React & Next.js (App Router / Pages Router)
- **Server Components (RSC)**: Modify presentational JSX, Tailwind classes, CSS Modules, and layout structure only—never alter server data fetching, `"use server"` actions, auth guards, or `app/api/**/route.ts`.
- **Client Motion Wrappers**: Extract a lightweight `"use client"` wrapper component when adding Motion.dev (`motion/react` + `<MotionConfig reducedMotion="user">`) or GSAP (`gsap.context()` inside `useEffect` with `.revert()`).
- **Route Transitions**: Prefer progressive native CSS `@view-transition` or careful client wrapper handling per [skills/advanced-web-animation/references/view-transitions.md](../skills/advanced-web-animation/references/view-transitions.md).

### Vue 3 & Nuxt
- Place semantic tokens in `assets/css/tokens.css`, preserve `useFetch`/`useAsyncData` and `server/api/**` untouched.
- Use Vue `<Transition>` / CSS for micro-interactions or Motion for Vue / GSAP with `onUnmounted(() => ctx.revert())` for complex choreography.

### Svelte & SvelteKit
- Preserve `+page.server.ts`, `+server.ts`, and form actions strictly untouched; redesign `+page.svelte`, `+layout.svelte`, and scoped styles.
- Leverage Svelte's built-in transitions (gated on `prefers-reduced-motion`) before adding any external animation dependency.

### Astro & Static HTML/CSS/JS
- Ideal match for zero-JS CSS design tokens, `@view-transition`, progressive `document.startViewTransition()`, and islands of interactive UI only where needed.

### Server-Rendered Templates (Laravel Blade, Django, Rails ERB, Go `html/template`)
- Modify **presentational markup, semantic CSS tokens, stylesheets, and progressive client JS** only. Preserve template expressions, CSRF `@csrf`/`{% csrf_token %}` tags, form field `name` attributes, route helpers, and controller bindings verbatim.

## Styling Systems

- **Tailwind CSS v3 / v4**: Map semantic CSS custom properties (`:root` + `[data-theme="dark"]`) into `tailwind.config.*` (`theme.extend.colors`) or Tailwind v4 `@theme inline` so utility classes (`bg-surface`, `text-fg-secondary`, `border-border`) stay theme-aware without hardcoded hex clutter.
- **CSS Modules / SCSS / Vanilla CSS**: Centralize Tier-2 semantic variables in one token stylesheet imported globally, then reference `var(--color-*)`, `var(--space-*)`, and `var(--ease-*)` inside component styles.

## QA & Verification Tooling

- **Contrast Verification (Offline)**: `python tools/check-contrast.py --css path/to/tokens.css`
- **Local Screenshot Extraction (Offline)**: `python tools/extract-palette.py reference.png`
- **Frontend/Backend Boundary Audit**: `python tools/inspect-frontend.py --path .`
- **Browser Visual QA**: Playwright (`360px`, `390px`, `768px`, `1024px`, `1440px`, plus `emulateMedia({ reducedMotion: "reduce" })`), Chrome DevTools Performance profiler (for honest frame-timing checks), Lighthouse, and axe-core.
