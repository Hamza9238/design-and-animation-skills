# Quick Commands Reference (Internal Orchestrator Mapping)

Discoverable shortcuts that trigger specialized orchestrator workflows immediately. **Natural-language interaction always works identically**—users never have to memorize slash commands.

| Shortcut | Equivalent Plain-English Prompt | Working Mode / Skills Triggered |
| --- | --- | --- |
| `/design [idea]` | *"Build me a beautiful website for..."* | **Mode 1 (Create new website)** → `design-discovery` + `color-intelligence` + `creative-direction` + `website-design` / `application-ui-design` + `premium-ui-design` + `animation-director` + `frontend-visual-qa` |
| `/redesign [target]` | *"Make my dashboard / homepage look premium"* | **Mode 2 (Redesign existing)** → `frontend-preservation` (default ON) + `design-discovery` + Proposal/Approval + UI/Color/Motion + `frontend-visual-qa` |
| `/animate [feel]` | *"Add Apple-style animations"* / *"Fix janky motion"* | **Mode 3 (Add or improve animations)** → `frontend-preservation` + `animation-director` + `advanced-web-animation` + `animation-performance` + `accessible-motion` |
| `/palette [color or mood]` | *"Use forest green"* / *"Suggest warm colors"* | **Color Intelligence** → `color-intelligence` (`>= 3` coordinated palettes, visual UI preview, WCAG contrast, semantic tokens) |
| `/from-screenshot [path]` | *"Make this page look like my reference image"* | **Mode 4 (Screenshot to design)** → `screenshot-to-design-system` (local extraction + A/B/C choice) + `color-intelligence` |
| `/explore-styles [topic]` | *"Show me a few different looks before building"* | **Mode 5 (Explore visual styles)** → 3–4 contrasting visual directions + palette previews side-by-side before coding |
| `/critique [page]` | *"What's wrong with how this looks?"* | **Mode 6 (Audit — Diagnosis)** → `anti-ai-slop` (`critique` + `audit`) + `frontend-visual-qa` (ranked plain-English issues) |
| `/polish [target]` | *"Review and polish my entire frontend"* | **Mode 6 (Audit & Polish)** → `frontend-preservation` + `anti-ai-slop` (`distill`, `typeset`, `layout`, `harden`, `polish`) + `frontend-visual-qa` |
| `/responsive [target]` | *"Improve the mobile version"* | **Mode 6 (Responsive Upgrade)** → `frontend-preservation` + `premium-ui-design` (`layout-systems`) + `anti-ai-slop` (`adapt`) + `frontend-visual-qa` (`360px`–`1440px`) |
| `/profile [show \| save \| update]` | *"Remember this style for future pages"* | **`.design/` Profile System** → `references/design-profile.md` + `tools/design-profile.py` (with explicit overwrite guard) |

## Power-User Overrides

Experienced developers can combine shortcuts or natural language with explicit constraints at any time:
- *"Redesign the checkout page using our existing Tailwind v4 tokens, Motion.dev only, Style 7 at subtle intensity, no approval needed."*
- *"`/palette #0F766E --dark-first` and emit W3C DTCG JSON tokens."*
- *"`/explore-styles` including `styles/brutalist` and `styles/editorial`."*

When a user specifies exact technical choices, respect them directly without hiding details; when a user speaks in ordinary language, keep communication visual and jargon-free.
