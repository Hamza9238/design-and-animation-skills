# Design Proposal & Approval Protocol

Balance safety with speed: protect users from unwanted sweeping redesigns while never bogging down simple requests with bureaucratic checklists.

## When to Ask for Approval vs Proceed Directly

| Change Scale | Examples | Action |
| --- | --- | --- |
| **Major / Sweeping / Irreversible** | Building a full website or multi-page app, redesigning an entire dashboard or homepage, replacing an existing color palette or design system, changing `.design/profile.json`, reorganizing navigation/layout across multiple routes | **Present the concise Design Proposal below and pause for explicit approval** before writing large changes. |
| **Small / Explicitly Scoped** | *"Make the primary CTA emerald green"*, *"Fix mobile padding on the header"*, *"Add a smooth hover transition to these buttons"*, *"Fix contrast on muted labels"*, *"Convert this single table for mobile"* | **Proceed directly without unnecessary confirmation**, then summarize what changed and verify visually. |
| **User Delegated (`"Surprise me"` / `"Just build it"`)** | User explicitly asks the agent to decide and build right away | Proceed with curated domain-fit choices, **still** showing the compact summary of chosen palette, typography, animation feel, and modified files so any piece can be adjusted in one reply. |

## Concise Design Proposal Template

Keep proposals readable in under 30 seconds. Speak in plain, visual language—avoid dumping internal jargon unless the user asked for technical specs.

```markdown
### Design Proposal: [Project / Page Name]

1. **Visual Direction**: [Plain-English look & feel, e.g., "Warm editorial studio with generous breathing room and crisp 1px rules—clean and grounded, not dark neon."]
2. **Color Palette**: [Selected palette name + visual preview card/buttons/text/borders + WCAG contrast check status]
3. **Typography**: [Readable pairing & feel, e.g., "Expressive serif headlines (`Instrument Serif`) paired with clean, modern body text (`Plus Jakarta Sans`) and aligned numbers."]
4. **Layout Approach**: [How desktop & mobile flow—e.g., "Asymmetric hero with live product preview on desktop; clean stacked single-column layout with thumb-friendly navigation on mobile."]
5. **Animation Experience**: [Chosen style & intensity in plain language, e.g., "Apple-inspired Fluid Motion (`subtle`)—responsive button press, smooth drawers, and automatic calm mode for reduced-motion users."]
6. **Expected Frontend Changes**:
   - Files to update/create: `[list exact frontend files]`
   - Backend protection: **Frontend Preservation Mode ON — 0 backend, API, database, or auth files will be modified.**
   - Profile reuse: `[Save approved choices to .design/profile.json? (Yes / No)]`

**Ready to apply this plan, or would you like to adjust any part (colors, style, layout, or motion)?**
```

## After Approval

1. Save approved decisions to `.design/profile.json` if the user agreed (never overwrite an existing `.design/` profile without explicit approval).
2. Implement cleanly within the approved frontend scope.
3. Run browser QA / contrast checks and present meaningful improvements found & fixed, plus the Frontend-Only Verification Report on existing repos.
