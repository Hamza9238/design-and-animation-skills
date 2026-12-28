# Pattern: Forms, Validation & Multi-Step Flows

Forms are where user trust is won or lost. Prioritize clarity, keyboard flow, zero surprise layout shifts, and accessible error recovery.

## Single-Column Clarity & Field Grouping
- **Default to single-column layouts** (`max-width: 560px–640px`) for sign-in, checkout, settings, and onboarding forms. Group only tightly coupled short fields side-by-side on desktop (e.g., `City / Postal Code` or `First Name / Last Name`), collapsing cleanly to 1 column at `< 640px`.
- **Visible Labels Always**: Put explicit `<label for="...">` directly above every input (`6px–8px` gap). Never rely on placeholder text as a label—it disappears the instant the user types.
- **Mark Optional vs Required Clearly**: Prefer marking the rarer category (e.g., `(Optional)` beside optional fields when most are required) rather than scattering red asterisks everywhere.

## Complete 8-State Input & Submission Behavior
- **Rest / Hover / Focus**: Clear `1px` border (`>= 3:1` contrast per WCAG 1.4.11), distinct `2px` `--color-focus` outline on `:focus-visible`, `font-size >= 16px` on mobile to prevent iOS Safari zoom.
- **Validation Timing ("Reward Early, Punish Late")**: Validate a field on `blur` (or submit) rather than shouting red errors after the user types the first character of an email; once a field is in error, clear/re-validate live on `input` so fixing it gives instant relief.
- **Accessible Error Wiring**: Set `aria-invalid="true"` and `aria-describedby="field-error-id"` with a `--color-danger` icon + concise fix instruction (`"Enter an email like name@company.com"`). For submit-level failures, show a top summary alert (`role="alert"`) linking directly to invalid fields and **never wipe the user's typed entries**.
- **Loading / Disabled Submit**: Keep submit button width locked while showing inline spinner + `"Saving..."` (`aria-busy="true"`), preventing double submissions.
- **Mobile Keyboards & Autofill**: Always set appropriate `type` (`email`, `tel`, `url`), `inputmode` (`numeric`, `decimal`), and `autocomplete` (`given-name`, `email`, `current-password`, `one-time-code`, `cc-number`).

## Multi-Step Wizards
- Show a crisp progress indicator (`Step 2 of 4 — Billing`) allowing navigation back to completed steps without losing state.
- Put `Back` (secondary/ghost) on the left and `Continue` (primary) on the right (full-width stacked on `360px` mobile with primary on top or clear thumb reach).
- Preserve all existing form field `name` attributes, CSRF tokens, validation schemas, and submit/server-action handlers (`frontend-preservation`).
