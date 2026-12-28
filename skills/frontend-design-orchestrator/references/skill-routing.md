# Skill Routing Matrix & Conflict Resolution

Load **only** the skills and references matched to the user's task. Never load the entire `skills/` directory at once.

## Routing Table — All 21 Project Types

| # | Project Type | Primary Mode | Core Skills | Recommended Pattern(s) | Default Style Fit (only if user hasn't chosen) |
| --- | --- | --- | --- | --- | --- |
| 1 | Marketing websites | persuade | `creative-direction`, `website-design`, `color-intelligence`, `premium-ui-design`, `animation-director`, `anti-ai-slop` | `hero-sections`, `navigation`, `product-showcases` | Editorial, Cinematic, or Apple-inspired |
| 2 | SaaS websites & apps | persuade / operate | `website-design` (marketing) or `application-ui-design` (app), `color-intelligence`, `premium-ui-design`, `animation-director` | `hero-sections`, `dashboards`, `navigation` | Apple-inspired or Minimal |
| 3 | AI product websites | persuade | `creative-direction`, `website-design`, `color-intelligence`, `anti-ai-slop`, `animation-director` | `hero-sections`, `product-showcases` | Editorial, Minimal, or Futuristic |
| 4 | Ecommerce stores | persuade / operate | `website-design`, `color-intelligence`, `premium-ui-design`, `animation-director` | `ecommerce`, `navigation`, `forms` | Luxury, Minimal, or Playful (brand-dependent) |
| 5 | Enterprise applications | operate | `application-ui-design`, `premium-ui-design`, `color-intelligence`, `frontend-preservation` | `dashboards`, `tables`, `forms`, `navigation` | Minimal |
| 6 | Admin dashboards | operate | `application-ui-design`, `premium-ui-design`, `color-intelligence`, `frontend-preservation` | `dashboards`, `tables`, `forms` | Minimal |
| 7 | Analytics dashboards | operate / read | `application-ui-design`, `premium-ui-design`, `color-intelligence`, `frontend-preservation` | `dashboards`, `tables` | Minimal or Apple-inspired |
| 8 | Portfolios | experience / persuade | `creative-direction`, `website-design`, `animation-director`, `advanced-web-animation` | `portfolios`, `hero-sections`, `page-transitions` | Editorial, Cinematic, or Brutalist |
| 9 | Agency websites | persuade / experience | `creative-direction`, `website-design`, `animation-director`, `advanced-web-animation`, `anti-ai-slop` | `hero-sections`, `portfolios`, `page-transitions` | Cinematic, Editorial, or Immersive (opt-in) |
| 10 | Personal websites | read / experience | `creative-direction`, `website-design`, `color-intelligence`, `premium-ui-design` | `hero-sections`, `portfolios` | Editorial, Minimal, or Hand-drawn (opt-in) |
| 11 | Corporate websites | persuade / read | `website-design`, `color-intelligence`, `premium-ui-design`, `anti-ai-slop` | `hero-sections`, `navigation` | Minimal or Editorial |
| 12 | Educational platforms | read / operate | `application-ui-design`, `premium-ui-design`, `color-intelligence`, `accessible-motion` | `navigation`, `dashboards`, `forms` | Minimal or Playful |
| 13 | Healthcare interfaces | operate / read | `application-ui-design`, `premium-ui-design`, `color-intelligence`, `accessible-motion` | `forms`, `tables`, `dashboards` | Minimal (calm, high-trust, AAA-leaning contrast) |
| 14 | Financial applications | operate | `application-ui-design`, `premium-ui-design`, `color-intelligence`, `frontend-preservation` | `dashboards`, `tables`, `forms` | Minimal or Luxury |
| 15 | Booking & reservation apps | operate | `application-ui-design`, `website-design`, `premium-ui-design`, `color-intelligence` | `forms`, `ecommerce`, `navigation` | Apple-inspired or Minimal |
| 16 | Marketplaces | operate / persuade | `website-design`, `application-ui-design`, `premium-ui-design`, `color-intelligence` | `ecommerce`, `tables`, `forms`, `navigation` | Minimal or Apple-inspired |
| 17 | Documentation websites | read | `website-design`, `premium-ui-design`, `color-intelligence`, `accessible-motion` | `navigation` | Minimal or Editorial |
| 18 | Auth & onboarding screens | operate | `application-ui-design`, `premium-ui-design`, `color-intelligence`, `animation-director` | `forms`, `page-transitions` | Minimal or Apple-inspired |
| 19 | Internal business apps | operate | `application-ui-design`, `premium-ui-design`, `frontend-preservation` | `tables`, `forms`, `dashboards` | Minimal |
| 20 | Mobile-first web apps | operate / experience | `application-ui-design`, `premium-ui-design`, `animation-director`, `accessible-motion` | `navigation`, `forms`, `page-transitions` | Apple-inspired or Playful |
| 21 | Individual UI components | operate | `premium-ui-design`, `accessible-motion` (+ `animation-director` if animated) | Relevant single pattern (`forms`, `tables`, etc.) | Inherit host project style |

*Always add `frontend-preservation` for any existing repository and `frontend-visual-qa` before completing implementation.*

## Intent-Based Overlay Routing

| User Intent / Trigger | Add These Skills / Files |
| --- | --- |
| Provides brand colors, hex/RGB, or asks for color ideas | `color-intelligence` + `references/palette-generation.md` |
| Uploads a screenshot or image for colors/inspiration | `screenshot-to-design-system` + `color-intelligence` |
| "It looks too generic / AI-generated" | `anti-ai-slop` + `creative-direction` + `frontend-visual-qa` |
| "Add / improve / fix animations" | `animation-director` + `animation-performance` + `accessible-motion` |
| Requests scroll storytelling / pinning / horizontal scroll | `advanced-web-animation` (`references/gsap.md`, `references/scrolltrigger.md`) |
| Requests React/Vue springs, gestures, or `animate()` | `advanced-web-animation` (`references/motion.md`) |
| Requests route/page transitions | `advanced-web-animation` (`references/view-transitions.md`) + `patterns/page-transitions/PATTERN.md` |
| Requests animated logos, icons, or Lottie | `advanced-web-animation` (`references/svg.md` or `references/lottie.md`) |
| Explicitly asks for 3D / WebGL / fluid background | `styles/immersive/STYLE.md` + `advanced-web-animation` (`references/webgl.md`) + `animation-performance` |
| Explicitly asks for hand-drawn / sketchy / doodle UI | `styles/hand-drawn/STYLE.md` |
| Pre-rendered explainer videos / motion graphics assets | Note optional external extension `iart-ai/motion-skills` (see `SOURCES.md`); do NOT confuse with interactive UI animation |

## Opt-In Gate Rules

- **`styles/hand-drawn/STYLE.md`**: Never apply automatically. Activate **only** when the user explicitly requests hand-drawn, sketchy, playful doodle, or organic imperfect aesthetics.
- **`styles/immersive/STYLE.md`** and **WebGL fluid backgrounds**: Never apply automatically. Activate **only** when explicitly requested or approved after discussing mobile/GPU/battery tradeoffs and reduced-motion fallbacks.
- **Glassmorphism**: Never default to heavy `backdrop-filter: blur()`. Use sparingly where depth adds clarity, and always include `@media (prefers-reduced-transparency: reduce)` fallback.

## Conflict Resolution Rules

1. **Frontend-only beats everything**: Even if `creative-direction` or `anti-ai-slop` suggests restructuring data, never alter APIs, schemas, server actions, or backend logic.
2. **Accessibility beats motion/aesthetics**: If a chosen brand color fails WCAG 4.5:1 text contrast, preserve the hue and adjust lightness via `color-intelligence` rather than shipping unreadable text. If a user picks Style 6 (3D & Immersive), still respect `prefers-reduced-motion: reduce`.
3. **User preferences beat defaults**: Never override an explicit user palette, animation style, or screenshot scope (A/B/C) with a preset default.
4. **Performance beats spectacle**: Cap DPR, pause off-screen canvases/animations, animate `transform`/`opacity`, and avoid installing multiple overlapping animation libraries.
5. **Existing repo conventions beat greenfield preferences**: Match the host repo's framework, router, TypeScript/JS style, and CSS token convention before introducing new patterns.
