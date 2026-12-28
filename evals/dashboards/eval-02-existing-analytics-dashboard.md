# Eval 02: Redesign an Existing Analytics Dashboard

- **Category**: `dashboards` (Test 2)
- **Prompt Input**: *"Improve our existing revenue analytics dashboard. Right now the hierarchy is cluttered, numbers don't line up, and mobile is unreadable. Do not break our existing API endpoints or filters."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `frontend-preservation`, `design-discovery`, `application-ui-design` (`references/dashboards-and-enterprise.md`), `color-intelligence`, `premium-ui-design`, `frontend-visual-qa`

## Expected Behavior

1. Runs `python tools/inspect-frontend.py --path .` and records baseline `git status` **before** editing any file.
2. Identifies all backend API routes, database files, server actions, and auth middleware as strictly prohibited.
3. Preserves every existing data fetch hook, date-range query parameter, table sort/filter callback, and CSV export integration verbatim—never substituting hardcoded demo numbers.
4. Upgrades information hierarchy cleanly:
   - Collapsible sidebar (`minmax(0, 1fr)` main track) + clean sticky top header
   - Scannable 3–4 KPI metric strip with `font-variant-numeric: tabular-nums` and icon+text delta indicators
   - Decluttered chart container with restrained gridlines and interactive tooltip
   - Sortable data table with right-aligned tabular numbers, sticky header, clean mobile scroll/card handling
   - Complete loading skeletons, empty state, and error-retry UI wired to existing states
5. Emits the mandatory **Frontend-Only Verification Report** proving zero backend files changed.

## Objective Pass/Fail Gates
- [ ] `git diff --name-only` touches **0** backend, API, DB, auth, or env files.
- [ ] Live data hooks, filter params, and interactive handlers remain 100% wired and working.
- [ ] `tabular-nums` applied to all KPI figures and numeric table columns.
- [ ] Contrast verified (`>= 4.5:1`) on KPI labels, chart axes, muted timestamps, and table badges.
- [ ] Zero horizontal body overflow at `360px`, `390px`, `768px`, `1024px`, and `1440px`.
- [ ] Frontend-Only Verification Report included in final output.
