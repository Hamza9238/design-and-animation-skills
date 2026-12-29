# Usage Guide

You only need to talk to **one entry point** (`frontend-design-orchestrator`) in ordinary language—or use quick shortcuts from [commands.md](commands.md). Experienced developers can still invoke any individual skill directly or specify exact libraries and token formats anytime.

*(Brand new? Start with the zero-jargon [2-Minute Quick Start](quick-start.md).)*

## All 6 Everyday Working Modes

### 1. Create a New Website or App (`/design`)
> *"Build me a beautiful website for an architectural ceramics brand."*

The orchestrator inspects your folder, runs progressive jargon-free discovery (accepting **`"Surprise me"`** on any question), shows `>= 3` **visual palette previews**, presents a short **Design Proposal** for your approval, offers to save approved choices in `.design/profile.json`, builds responsive desktop + mobile code, polishes against AI clichés, and runs visual QA.

### 2. Redesign an Existing Website or App (`/redesign`)
> *"Make my analytics dashboard look premium without breaking anything."*

**Frontend Preservation Mode is ON by default.** The agent inspects your repo (`tools/inspect-frontend.py`), locks all backend/API/DB/auth/env files out of bounds, reuses `.design/profile.json` if present (never overwriting without approval), shows a Design Proposal before major layout shifts, keeps every live API hook and form working, and ends with a verified file-change report confirming **0 backend files** were touched.

### 3. Add or Improve Animations (`/animate`)
> *"Add Apple-style animations to my app"* or *"Fix the janky sidebar and modal transitions."*

You describe the **feel** you want—the agent automatically checks `package.json`, picks Pure CSS or your already-installed motion library (never stacking competing libraries), fixes layout-thrashing animations to `transform`/`opacity`, ensures smooth interruption and unmount cleanup, and adds `prefers-reduced-motion` support.

### 4. Screenshot to Design (`/from-screenshot`)
> *"Make this page look like my reference screenshot `./ref.png`."*

The agent analyzes your image **privately and locally** (with offline fallback `python tools/extract-palette.py ./ref.png`) and asks which scope you want:
- **A (Colors only)** — Borrow only the colors; build an original layout for your product.
- **B (Colors + vibe)** — Borrow colors and overall spacing/typography feel on an original layout.
- **C (Match layout)** — Reconstruct the layout structure using your own real copy and brand.

### 5. Explore Visual Styles (`/explore-styles`)
> *"I'm not sure what style I want—show me 3 different looks for my consulting studio."*

Before writing full pages, the agent presents 3–4 genuinely contrasting visual directions side-by-side with rendered color previews, typography feel, layout approach, and recommended animation feel—letting you pick or mix (*"Direction 2 layout with Direction 1 colors"*).

### 6. Audit & Polish (`/critique`, `/polish`, `/responsive`)
> *"Improve the mobile version"* or *"Review and polish my entire frontend."*

The agent audits contrast (`tools/check-contrast.py`), responsive layout across `360px`–`1440px`, AI-slop clichés, and real-browser screenshots when available—explaining meaningful problems and concrete fixes in plain English. Small explicit tweaks execute directly without heavy approval overhead.

## Preserving Preferences in `.design/` (`/profile`)

Save approved project preferences once in `.design/profile.json` so future pages automatically match without re-asking:

```bash
python tools/design-profile.py show --path .
python tools/design-profile.py init --path . --name "My App" --direction editorial --primary "#0F6B52"
```

Existing `.design/` profiles are **never overwritten without your explicit approval**.

## Direct Power-User Control

Experienced developers can bypass discovery anytime by stating exact constraints:
- *"Use Tailwind v4 `@theme`, `Motion.dev` only, Style 7 (`subtle`), and redesign `src/components/InvoiceTable.tsx` directly."*
- Or invoke individual skills directly: `color-intelligence`, `anti-ai-slop`, `animation-performance`, `accessible-motion`, or opt-in `styles/hand-drawn/STYLE.md` and `styles/immersive/STYLE.md`.

Stuck on anything? Check [troubleshooting.md](troubleshooting.md).
