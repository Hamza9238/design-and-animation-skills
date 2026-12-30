---
description: View, save, or safely update your project's .design/ design profile so future pages reuse approved colors, typography, and motion automatically.
argument-hint: "[show | save | update]"
---

# `/profile` — Manage Project `.design/` Profile

Follow `skills/frontend-design-orchestrator/references/design-profile.md` and use `tools/design-profile.py`:

1. **Show existing profile** (`python tools/design-profile.py show --path .`): Summarize saved visual direction, palette tokens, typography pairing, animation style/intensity, and responsive priority in plain English.
2. **Save new profile** (when no `.design/profile.json` exists yet): Write approved frontend design preferences to `.design/profile.json` and synced `.design/tokens.css` so all future pages and components stay consistent automatically.
3. **Update existing profile — STRICT OVERWRITE GUARD**:
   - **NEVER** overwrite an existing `.design/profile.json` or existing design system silently.
   - Show the exact changes proposed and wait for explicit user approval before running with `--approve-overwrite`.
4. Never store secrets, API keys, database URLs, or backend configuration inside `.design/`.
