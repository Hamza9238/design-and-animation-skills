# Example Design Brief: Treasury & Cashflow Analytics App (Fintech)

A worked example demonstrating how `design-discovery`, `creative-direction`, `color-intelligence`, and `application-ui-design` produce a high-trust operational interface—without defaulting to a flashy dark SaaS marketing template.

## Discovery Summary
- **Project Type & Mode**: #7 Analytics Dashboard / #14 Financial Application — `operate`
- **Existing Repo**: Yes (React + Tailwind CSS + existing REST hooks; strict `frontend-preservation` active)
- **Audience & Goal**: Corporate finance controllers reconciling multi-currency accounts and forecasting 90-day liquidity under time pressure.
- **Color Input**: Deep slate navy brand anchor (`#16324F`) — Light & Minimal primary direction with optional dark theme.
- **Animation Selection**: Primary **Style 7 (Functional Micro-interactions)**, Secondary **Style 5 (Minimal & Subtle)**, Intensity: `subtle`.
- **Devices**: Primarily `1024px–1440px` desktop monitors + quick executive checks on `390px` mobile.

## Design Brief
- **Personality**: Decisive, archival, calm *(Not: neon-crypto, Not: playful-rounded-toy)*
- **Visual Concept**: *"Swiss Ledger"* — crisp paper-tinted light surfaces separated by `1px` architectural hairlines where typography, strict tabular columns, and restrained ink-navy primary actions let liquidity curves and exception flags stand out immediately.
- **Layout Family**: High-Density Workspace (`240px` collapsible sidebar → `56px` sticky breadcrumb/date header → `minmax(0, 1fr)` fluid workspace: 4-card KPI strip → `8/4` cashflow chart + pending approvals panel → sortable ledger table).
- **Color Palette (Selected Option: Slate Navy + Warm Paper)**:
  - Primary `#16324F`, Hover `#0F243A`, Accent `#0F766E` (positive inflows), Danger `#B91C1C` (overdraft/reject), Background `#F6F7F9`, Surface `#FFFFFF`, Text Primary `#0F172A`, Text Secondary `#475569`, Border `#DCE1E7`, Focus `#16324F`.
- **Typography**: Display & UI `IBM Plex Sans`, Tabular Data & Account Codes `IBM Plex Mono` (`font-variant-numeric: tabular-nums` enforced on every balance, currency, delta, and table column).
- **Surface & Elevation**: Matte flat surfaces + `1px` hairlines (`4px–6px` tight radius); shadows reserved strictly for dropdowns, tooltips, and confirmation dialogs.
- **Imagery Strategy**: Real chart curves (2-series restrained ink + teal) and clean monochrome SVG bank/currency icons; zero decorative illustrations or stock photos.
- **Motion Language**: Pure CSS transitions (`120–180ms`, `--ease-out-quart`) — zero added JS animation library; instant swap under `prefers-reduced-motion: reduce`.
- **Anti-Slop Guardrails**:
  1. Zero glowing gradient KPI cards or rainbow chart bars.
  2. Never rely on green/red alone—pair every cashflow delta with `+`/`-` sign and directional arrow.
  3. Zero modifications to existing `/api/ledger` endpoints, auth middleware, or export server handlers.
