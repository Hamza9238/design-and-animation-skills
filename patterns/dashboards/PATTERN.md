# Pattern: Dashboards & Analytics Workspaces

Design operational dashboards for immediate signal extraction, low visual fatigue over multi-hour sessions, and graceful handling of messy real-world data.

## Core Workspace Anatomy

1. **Page Header Band**: Concise page title (`20–24px`), current timeframe/scope selector (e.g., `Last 30 days`), optional refresh/export button, and at most **one** primary action (`Create report`).
2. **KPI Metric Strip (`3–4` cards max)**:
   - Responsive grid: `grid-template-columns: repeat(auto-fit, minmax(220px, 1fr))`.
   - Anatomy: Quiet label (`12–13px`), bold `tabular-nums` primary value (`24–30px`), semantic delta chip (`+8.4%` with arrow icon + label—never green/red color alone), and short comparison context (`vs prior period`).
3. **Primary Visualization Grid (`8/4` or `7/5` asymmetric split on desktop, single column on mobile)**:
   - Main chart card (time-series line/area/bar with clean axes, restrained hairline gridlines, interactive hover+keyboard tooltip, crisp legend).
   - Supporting breakdown panel (ranked progress list, recent activity feed, or key alert queue).
4. **Operational Detail Table / Split Drawer**:
   - Filterable, sortable data table below or clicking any row opens a clean right-hand detail drawer (bottom sheet on mobile) without losing scroll/filter state.

## Mandatory Non-Happy-Path States

Never ship a dashboard that only looks good with perfect sample JSON:

- **Loading**: Geometry-matched skeleton cards, chart placeholder frame, and table rows (`aria-busy="true"`).
- **Empty / First Run**: Clean visual icon/diagram, concise explanation (`"No transactions recorded for this date range"`), and a single primary action (`Reset filters` or `Connect source`).
- **Error**: Non-destructive inline alert banner explaining what failed + working `Retry` button preserving current filter selections.
- **Zero / Extreme Values**: Test `$0.00`, `-100%`, `$14,892,301.44`, and 60-character entity names so nothing wraps catastrophically or overflows card bounds.

## Existing Dashboard Redesign Rule
When improving an existing analytics app, preserve all real data-fetching hooks, chart data transformations, filter URL params, and export/mutation handlers verbatim (`frontend-preservation`).
