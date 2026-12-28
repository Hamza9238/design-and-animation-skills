# Visual Hierarchy & Attention Control

When everything shouts, nothing is heard. Every viewport must make the user's eye land on the most important element within half a second, then flow effortlessly to secondary context and the primary action.

## The 4-Level Hierarchy Ladder

Every screen should map cleanly into four distinct visual weights:

1. **Primary (1 per viewport)**: Hero display headline, primary KPI figure, product title + price, or single dominant primary CTA. Highest scale/contrast; carries the sole solid brand fill.
2. **Secondary**: Section titles, lead paragraph, primary chart series, secondary outline/ghost button, active navigation state.
3. **Tertiary**: Body copy, metadata rows, inactive nav links, secondary table columns, card borders.
4. **Quaternary / Quiet**: Timestamps, footnotes, hairline dividers, subtle gridlines, placeholder hints (still passing readable contrast where informative).

## CTA Restraint Rules

- **One Primary CTA per visible fold or dialog**: Never place three bright solid primary buttons side-by-side. Pair one solid primary CTA with a quiet secondary/ghost button or text link.
- **Destructive Actions Are Visually Distinct**: Delete/Revoke/Cancel Subscription must use `--color-danger` styling (often ghost/outline until the confirmation step) and never share the primary brand color.
- **Action Labels Name the Outcome**: Prefer `"Create invoice"`, `"Export CSV"`, `"Save changes"` over vague `"Submit"` or `"Click here"`.

## De-Noising Techniques

- **Replace boxes with typography & alignment**: Before wrapping a statistic or feature in a bordered card with a shadow, ask whether crisp spacing + a top `1px` rule achieves cleaner hierarchy.
- **Limit badge density**: Never put 4 colorful pills on every table row or product card. Keep badges to 1 high-signal status per item.
- **Separate Signal from Chrome**: In analytics dashboards and ecommerce galleries, keep navigation rails, filters, and card frames muted so the **data curves** or **product photos** own the visual color budget.
- **Squint Test**: Mentally blur the rendered screenshot. Can you still identify the focal point, the primary action, and the clear reading order? If the blurred page looks like gray static or uniform tiles, strengthen contrast and size contrast between Level 1 and Level 3.
