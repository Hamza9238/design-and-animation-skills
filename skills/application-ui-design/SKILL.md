---
name: application-ui-design
description: Specialized skill for web applications, SaaS workspaces, admin and analytics dashboards, enterprise software, fintech, healthcare, education, booking, marketplaces, authentication/onboarding, internal tools, and mobile-first web apps. Use when designing or improving operational, data-heavy, or interactive application screens.
license: MIT
compatibility: Framework-independent Agent Skill for React, Next.js, Vue, Nuxt, SvelteKit, Angular, Blade/Rails/Django templates, and component libraries. Always pair with frontend-preservation on existing repos.
metadata:
  author: premium-frontend-design-skills
  version: "1.0.0"
  category: application-ui
---

# Application UI Design

Design operational software for clarity, speed, low cognitive fatigue, and high trustworthiness—never dress an analytics dashboard or enterprise app up like a flashy marketing hero.

## Core Operational Principles

1. **Task Speed & Scannability Over Spectacle**: Users spend hours inside applications. Favor calm neutral surfaces, crisp hairline hierarchy, predictable navigation, keyboard shortcuts, and fast micro-interactions (`120–220ms`) over heavy parallax or decorative blurs.
2. **Data Integrity & Tabular Clarity**:
   - Always apply `font-variant-numeric: tabular-nums` to KPIs, currency, percentages, counts, timestamps, and table columns.
   - Right-align numeric columns, left-align text columns, and never truncate critical identifiers without hover/expand access.
3. **Every Screen Handles All Operational States**:
   - **Populated state** (normal data + dense edge cases)
   - **Empty state** (clear explanation + single concrete next action—never a blank white void)
   - **Loading state** (geometry-matched skeletons preventing layout jump)
   - **Error state** (actionable retry/recovery guidance without losing user form input)
   - **Permission-aware / read-only state** (graceful disabled/hidden UI reflecting existing frontend auth/role state—never modify backend RBAC logic!)
4. **Distinct Domain Character**: Never give healthcare, finance, booking, and internal admin apps the exact same aesthetic. Load [references/domain-adaptations.md](references/domain-adaptations.md) to calibrate visual tone, contrast, density, and ergonomics to the specific vertical.
5. **Strict Frontend-Only Preservation**: When redesigning an existing application, preserve **every** real API hook, query parameter, table sort/filter callback, form submission, auth guard, and route. Never replace live API responses with hardcoded demo JSON.

## Reference Files (Load On Demand)

- [references/dashboards-and-enterprise.md](references/dashboards-and-enterprise.md) — App shells, KPI cards, charts, dense data tables, filters, search, settings, notifications, permission states
- [references/domain-adaptations.md](references/domain-adaptations.md) — Healthcare, financial apps, education, booking/reservation, marketplaces, auth/onboarding, mobile-first web apps

## Companion Patterns

- [patterns/dashboards/PATTERN.md](../../patterns/dashboards/PATTERN.md)
- [patterns/tables/PATTERN.md](../../patterns/tables/PATTERN.md)
- [patterns/forms/PATTERN.md](../../patterns/forms/PATTERN.md)
- [patterns/navigation/PATTERN.md](../../patterns/navigation/PATTERN.md)
