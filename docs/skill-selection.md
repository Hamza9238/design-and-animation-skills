# Skill Selection Guide (All 21 Project Types)

Use this quick reference to see which specialized skills, style presets, animation styles, and pattern blueprints pair cleanly for each of the 21 supported project types.

*(On any existing repository, always add `frontend-preservation` first; before finishing any UI work, always run `frontend-visual-qa`.)*

| # | Project Type | Primary Skills | Pattern Blueprints | Typical Animation Style Fit |
| --- | --- | --- | --- | --- |
| 1 | **Marketing websites** | `creative-direction`, `website-design`, `color-intelligence`, `anti-ai-slop` | `hero-sections`, `navigation`, `product-showcases` | Style 2 (Cinematic Scroll) or Style 4 (Editorial) + Style 7 |
| 2 | **SaaS websites & apps** | `website-design` / `application-ui-design`, `premium-ui-design`, `color-intelligence` | `hero-sections`, `dashboards`, `navigation` | Style 1 (Apple-inspired Fluid) + Style 7 |
| 3 | **AI product websites** | `creative-direction`, `website-design`, `anti-ai-slop`, `animation-director` | `hero-sections`, `product-showcases` | Style 1 (Fluid) or Style 4 (Editorial) |
| 4 | **Ecommerce stores** | `website-design`, `premium-ui-design`, `color-intelligence` | `ecommerce`, `navigation`, `forms` | Style 7 (Functional Micro-interactions) + View Transitions |
| 5 | **Enterprise applications** | `application-ui-design`, `premium-ui-design`, `frontend-preservation` | `dashboards`, `tables`, `forms`, `navigation` | Style 5 (Minimal & Subtle) or Style 7 |
| 6 | **Admin dashboards** | `application-ui-design`, `premium-ui-design`, `frontend-preservation` | `dashboards`, `tables`, `forms` | Style 5 (Minimal & Subtle) |
| 7 | **Analytics dashboards** | `application-ui-design`, `color-intelligence`, `premium-ui-design` | `dashboards`, `tables` | Style 5 (Minimal & Subtle) or Style 7 |
| 8 | **Portfolios** | `creative-direction`, `website-design`, `animation-director`, `advanced-web-animation` | `portfolios`, `hero-sections`, `page-transitions` | Style 4 (Editorial) or Style 2 (Cinematic Scroll) |
| 9 | **Agency websites** | `creative-direction`, `website-design`, `anti-ai-slop`, `advanced-web-animation` | `hero-sections`, `portfolios`, `page-transitions` | Style 2 (Cinematic Scroll) or opt-in Style 6 (3D/Immersive) |
| 10 | **Personal websites** | `creative-direction`, `website-design`, `color-intelligence` | `hero-sections`, `portfolios` | Style 4 (Editorial), Style 5 (Minimal), or opt-in `hand-drawn` |
| 11 | **Corporate websites** | `website-design`, `premium-ui-design`, `color-intelligence`, `anti-ai-slop` | `hero-sections`, `navigation` | Style 5 (Minimal & Subtle) |
| 12 | **Educational platforms** | `application-ui-design`, `premium-ui-design`, `accessible-motion` | `navigation`, `dashboards`, `forms` | Style 3 (Playful, subtle) or Style 7 |
| 13 | **Healthcare interfaces** | `application-ui-design`, `color-intelligence`, `accessible-motion` | `forms`, `tables`, `dashboards` | Style 5 (Minimal) or Style 8 (No Motion / Reduced Motion) |
| 14 | **Financial applications** | `application-ui-design`, `premium-ui-design`, `frontend-preservation` | `dashboards`, `tables`, `forms` | Style 5 (Minimal) + Style 7 |
| 15 | **Booking & reservation apps** | `application-ui-design`, `website-design`, `premium-ui-design` | `forms`, `ecommerce`, `navigation` | Style 1 (Fluid) + Style 7 |
| 16 | **Marketplaces** | `website-design`, `application-ui-design`, `premium-ui-design` | `ecommerce`, `tables`, `forms`, `navigation` | Style 7 (Functional Micro-interactions) |
| 17 | **Documentation websites** | `website-design`, `premium-ui-design`, `accessible-motion` | `navigation` | Style 5 (Minimal) or Style 8 (No Motion) |
| 18 | **Auth & onboarding screens** | `application-ui-design`, `premium-ui-design`, `animation-director` | `forms`, `page-transitions` | Style 1 (Fluid) or Style 7 |
| 19 | **Internal business apps** | `application-ui-design`, `premium-ui-design`, `frontend-preservation` | `tables`, `forms`, `dashboards` | Style 5 (Minimal) or Style 8 (No Motion) |
| 20 | **Mobile-first web apps** | `application-ui-design`, `premium-ui-design`, `animation-director` | `navigation`, `forms`, `page-transitions` | Style 1 (Fluid) or Style 3 (Playful, subtle/balanced) |
| 21 | **Individual UI components** | `premium-ui-design`, `accessible-motion` | Matching single `patterns/*` file | Inherit host project convention (often Pure CSS / Style 7) |

## Special Trigger Shortcuts
- **User provided a screenshot** → add `screenshot-to-design-system` first (confirm Scope A / B / C).
- **Page feels generic / templated** → run `anti-ai-slop` refinement passes (`critique` → `distill` → `typeset` → `layout` → `harden` → `polish`).
- **Existing animations feel sluggish or leaky** → run `animation-director` + `animation-performance` + `accessible-motion`.
