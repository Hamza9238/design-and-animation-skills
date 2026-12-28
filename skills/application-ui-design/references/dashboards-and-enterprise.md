# Dashboards, SaaS Workspaces & Enterprise Applications

## Application Shell Architecture

- **Collapsible Sidebar (`240px–260px` expanded, `64px` icon rail, drawer on `< 1024px`)**: Group links logically (`Core`, `Operations`, `Settings`), highlight active route with subtle tonal pill + left indicator (`aria-current="page"`), keep workspace/account switcher clean at top or bottom.
- **Sticky Top Header (`56px–60px`)**: Page title or concise breadcrumbs on the left; global search (`Cmd/Ctrl+K`), date-range selector or quick action, notifications trigger, and profile menu on the right. Never overload the header with 10 buttons.
- **Main Content Area**: Use `minmax(0, 1fr)` on the grid column so charts and wide tables never cause horizontal body overflow. Keep comfortable container padding (`20px–32px` desktop, `16px` mobile).

## KPI & Analytics Panels

- **KPI Summary Strip**: 3–4 core metrics max in a balanced responsive grid (`repeat(auto-fit, minmax(220px, 1fr))`). Each card shows: crisp label (`12–13px`), primary tabular value (`24–32px`), clear directional delta badge with icon + text (not color alone), and comparison timeframe (`vs prior 30d`).
- **Chart Containers**:
  - Give every chart a clear title, unit/timeframe subtitle, crisp legend, and subtle hairline gridlines (`6–10%` opacity).
  - Never use 3D pie charts, rainbow palettes, or noisy gradient fills under every line. Use 2–4 distinct, colorblind-considered hues drawn from the active palette.
  - Provide crisp interactive tooltips on hover AND keyboard focus, plus clean empty/loading/error fallbacks.

## Dense Data Tables, Filters & Search

- **Toolbar**: Search input (instant or debounced), segmented quick filters or compact filter dropdowns, active filter chips with one-click reset, column visibility/export menu, and single primary action (`New record`).
- **Table Craft**:
  - Sticky header (`position: sticky; top: 0`) with crisp bottom border and clear sort indicators (`aria-sort`).
  - Left-align text, right-align numbers with `tabular-nums`, keep status badges concise (1 badge per row with subtle tinted fill + semantic dot/icon).
  - Row hover highlight + clean bulk-selection bar appearing contextually when checkboxes are checked.
  - Clear pagination (showing `"Showing 1–25 of 312"`, page size selector, previous/next buttons).
  - Mobile (`360px–768px`): Horizontal scroll wrapper with sticky primary identifier column OR clean responsive card view—zero clipped buttons.

## Settings, Forms & Notifications

- **Settings Pages**: Sectioned left sub-nav or clean tabs (`General`, `Team`, `Billing`, `Security`, `Notifications`), logical field cards with clear descriptions, sticky or contextual unsaved-changes bar (`Discard` / `Save changes`), and separate danger zone styled strictly with `--color-danger`.
- **Notifications**: Unread dot + filterable popover/drawer distinguishing informational updates from actionable alerts, with `Mark all read` and empty state.
- **Permission-Aware UI**: Reflect the existing frontend user role gracefully—show read-only badges or disabled controls with explanatory helper text when an action isn't permitted, while preserving existing authorization checks untouched.
