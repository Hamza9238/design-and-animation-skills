# Command & Natural-Language Reference

You can interact with the skill system in **two interchangeable ways**:
1. **Ordinary natural language** (recommended for beginners—nothing to memorize).
2. **Quick command shortcuts** (handy when you want to jump straight to a specific workflow).

Every shortcut below works identically whether you type the shortcut or describe the goal in plain English.

---

## All Quick Commands

| Shortcut | What It Does | Plain-English Equivalent |
| --- | --- | --- |
| `/design [idea]` | Creates a new website or web app from scratch with progressive discovery, visual previews, and proposal approval. | *"Build me a beautiful website for my coffee shop."* |
| `/redesign [page/app]` | Redesigns an existing page or full app safely with **Frontend Preservation Mode ON** (0 backend changes). | *"Make my dashboard look premium."* |
| `/animate [feel]` | Adds or upgrades animations based on how you want the UI to feel—chooses the lightest library automatically. | *"Add Apple-style animations"* or *"Fix the janky sidebar."* |
| `/palette [color/mood]` | Generates `>= 3` coordinated palettes with rendered UI previews, readability contrast checks, and CSS/Tailwind tokens. | *"Use forest green colors"* or *"Suggest warm luxury colors."* |
| `/from-screenshot [file]` | Analyzes a local screenshot (privately, offline) and asks whether to borrow **A** colors only, **B** colors + vibe, or **C** layout structure. | *"Make this page look like my reference image `./ref.png`."* |
| `/explore-styles [topic]` | Compares 3–4 contrasting visual directions and palette previews side-by-side **before** writing full code. | *"Show me a few different looks before we build."* |
| `/critique [target]` | Runs a plain-English visual, usability, and anti-AI-slop diagnosis ranked by highest impact. | *"Tell me why this page looks generic or cluttered."* |
| `/polish [target]` | Cleans up spacing, typography, alignment, interactive states, and visual consistency across your frontend. | *"Review and polish my entire frontend."* |
| `/responsive [target]` | Fixes phone (`360px`, `390px`), tablet (`768px`), and desktop (`1024px`, `1440px`) layout, overflow, and touch issues. | *"Improve the mobile version."* |
| `/profile [show \| save \| update]` | Views, saves, or updates your project's `.design/profile.json` preferences (never overwrites without approval). | *"Save these design choices so future pages match."* |

---

## The 6 Built-In Working Modes

Behind the scenes, natural language and shortcuts map cleanly into 6 automatic working modes:

1. **Create new website** (`/design`)
2. **Redesign existing website** (`/redesign`)
3. **Add or improve animations** (`/animate`)
4. **Screenshot to design** (`/from-screenshot`)
5. **Explore visual styles** (`/explore-styles`)
6. **Audit and polish** (`/critique`, `/polish`, `/responsive`)

---

## Useful Phrases Anytime

- **`"Surprise me"`** — Skip preference questions and let the agent curate a tasteful, domain-fit look (still shows you what it picked so you can tweak anything).
- **`"Colors only"`** — When sharing a screenshot, ensures the layout stays 100% original to your product.
- **`"Just do this small change"`** — Skips formal Design Proposals for small, targeted tweaks.
- **`"Change style"`** — Explicitly unlocks updating an existing `.design/profile.json` profile.

## CLI Helper Commands (Optional, Local)

```bash
# Check if two colors or a CSS token file are easy to read (WCAG 2.2)
python tools/check-contrast.py --fg "#0F6B52" --bg "#F7F5F0"
python tools/check-contrast.py --css src/styles/tokens.css

# Extract 3 accessible palettes locally from a screenshot (no cloud upload)
python tools/extract-palette.py reference.png

# Inspect a repo's framework, animation libraries, .design/ profile, and protected backend paths
python tools/inspect-frontend.py --path .

# Manage a project's .design/ profile safely
python tools/design-profile.py show --path .
python tools/design-profile.py init --path . --name "My App" --direction editorial --primary "#0F6B52"
```
