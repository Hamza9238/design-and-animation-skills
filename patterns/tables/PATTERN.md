# Pattern: Enterprise & Operational Data Tables

Tables power dashboards, CRMs, admin tools, finance apps, and marketplaces. Engineer them for high-speed scanning, clean alignment, keyboard usability, and zero mobile breakage.

## Desktop Table Craft
- **Toolbar**: Left side holds search input + compact filter dropdowns/chips + active filter reset; right side holds optional density toggle (`Compact / Comfortable`), column picker, export action, and single primary CTA.
- **Sticky Header & Alignment**:
  - `position: sticky; top: 0` header with solid `--color-surface` fill and `1px solid var(--color-border)` bottom divider.
  - **Left-align** text, dates, and IDs; **right-align** numbers, currency, percentages, and counts with `font-variant-numeric: tabular-nums`.
  - Use semantic `<th>` with `scope="col"` and `<button>` inside sortable headers setting `aria-sort="ascending" | "descending" | "none"`.
- **Row Readability**:
  - Row heights: `40px` compact, `48px–52px` default.
  - Subtle row hover highlight (`--color-muted` at low alpha) and crisp hairline row dividers—avoid heavy alternating zebra stripes unless tables exceed 10+ wide numerical columns.
  - Keep action columns tidy: 1 primary inline action or clean `•••` menu button (never 5 unlabelled tiny icon buttons jammed together).
- **Bulk Selection**: Selecting row checkboxes reveals a clean contextual bulk-action bar (`3 selected — Export | Archive | Clear`) without jumping the whole table violently.

## Responsive Mobile Strategy (`360px` – `768px`)

Never shrink a 9-column table to `7px` unreadable text or blow out viewport `scrollWidth`. Pick the strategy fitting the data:

1. **Contained Horizontal Scroll + Sticky First Column** *(best for financial/comparison tables)*: Wrap `<table>` inside a container with `overflow-x: auto; -webkit-overflow-scrolling: touch`, pin column 1 (`position: sticky; left: 0; background: var(--color-surface)`), and add a subtle right-edge scroll fade hint.
2. **Structured Mobile Card List** *(best for orders, users, tickets, bookings)*: At `< 768px`, render each record as a crisp bordered card showing primary title + status badge on line 1, key-value metadata grid below, and full-width or clear `44px` action trigger.

## Edge Cases & Preservation
- Include geometry-matched loading skeleton rows, clear empty/no-filter-matches state (`"No results match 'xyz'"` + `Clear filters` button), error banner with retry, and clear pagination (`Showing 1–25 of N`).
- Preserve all existing API pagination, sorting query params, and mutation handlers untouched.
