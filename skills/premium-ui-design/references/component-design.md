# Component Design & Complete 8-State Engineering

Every interactive component must be designed and built across **all 8 applicable states**, never just the static happy-path screenshot:

1. **Default**: Clear affordance, balanced padding, accessible resting contrast.
2. **Hover** (`@media (hover: hover)` only—prevents sticky hover states on touch): Crisp background/border/elevation shift (`120–180ms`).
3. **Focus** (`:focus-visible` strictly, never `outline: none` without a replacement): `2px solid var(--color-focus)` with `2px` offset, passing `>= 3:1` contrast.
4. **Active / Pressed**: Tactile feedback (`scale(0.98)` or deeper tone) giving instant physical confirmation.
5. **Disabled**: Reduced contrast + `cursor: not-allowed` + `disabled` or `aria-disabled="true"` (preventing click/submit).
6. **Loading**: Preserve button/container width to avoid layout shift; inline spinner or clean skeleton with `aria-busy="true"` and screen-reader status text.
7. **Error**: High-contrast `--color-danger` border + icon + concise, actionable inline message wired via `aria-invalid="true"` and `aria-describedby`.
8. **Success**: Clear `--color-success` icon + brief confirmation copy (never color alone) with polite live announcement (`role="status"`).

## Core Component Engineering Checklist (14 Components)

| Component | Must-Have Craft & Accessibility Details |
| --- | --- |
| **Buttons** | Clear hierarchy (`primary`, `secondary`, `ghost`, `danger`); minimum `40–44px` touch target on mobile; preserve width during loading spinner; never use `<div>` instead of `<button>`. |
| **Inputs & Textareas** | Persistent visible `<label>` (never placeholder-as-label); clear focus ring; inline error below field; `inputmode`/`autocomplete` attributes for mobile keyboards. |
| **Selects & Comboboxes** | Native `<select>` where simple; custom comboboxes must support Arrow keys, Enter, Esc, typeahead, `aria-expanded`, and clear selected checkmark. |
| **Dropdown Menus** | Crisp surface elevation + `1px` border; smart viewport collision flipping; keyboard arrow nav; Esc returns focus to trigger. |
| **Modals / Dialogs** | Native `<dialog>` or accessible ARIA dialog; focus trap; return focus on close; Esc & backdrop close (unless unsaved-changes guard); smooth scale+opacity entry (`200ms`), faster exit (`150ms`). |
| **Drawers / Sheets** | Slide from logical edge (bottom sheet on mobile, right panel on desktop); backdrop scrim; scroll-locked body; generous close button. |
| **Tooltips** | Short supplementary text only (never put interactive buttons or critical errors inside tooltips); open on hover AND focus; dismiss on Esc; subtle `250ms` hover intent delay. |
| **Tabs** | Clear active indicator (sliding underline or crisp segmented thumb); `role="tablist"`, arrow-key navigation; never wrap 8 tabs awkwardly—allow horizontal scroll with fade on mobile. |
| **Accordions** | Full-row clickable `<button>` trigger inside heading; rotating chevron (`transform: rotate(180deg)`); smooth grid-row height transition (`grid-template-rows: 0fr → 1fr`) or instant swap under reduced motion. |
| **Navigation Menus** | Clear current-page indicator (`aria-current="page"`); skip-to-content link; accessible mobile drawer; keyboard Esc dismiss. |
| **Cards** | Avoid nested clickable buttons inside stretched card links; keep padding consistent; never wrap plain text in a card unless it forms a distinct scannable unit. |
| **Data Visualizations** | Tabular axis labels; colorblind-safe distinct hues + pattern/label backup; crisp interactive tooltips; accessible data summary or table toggle; clean zero-data/loading/error states. |
| **Toasts / Notifications** | Non-blocking corner stack; polite `aria-live="polite"` (or `assertive` for critical errors); pause auto-dismiss on hover/focus; manual dismiss button; never hide critical form errors only in an expiring toast. |
| **Loading Indicators** | Skeleton screens matched to actual content geometry for initial layout fetches; inline spinners for button actions; determinate progress bars for uploads/multi-step flows. |
