# 2-Minute Quick Start (No Design Knowledge Required)

You do **not** need to know color theory, CSS grids, breakpoints, or animation libraries like GSAP or Motion to get a distinctive, professional frontend. Just describe what you want in ordinary language—the orchestrator handles the technical decisions behind the scenes.

---

## Step 0 (Optional): Open the Visual Design Skills Studio UI

Prefer clicking visual previews instead of typing? Launch the zero-dependency Studio UI in your browser (or click the **Design Skills** icon in the VS Code / Cursor / Windsurf Activity Bar):

```bash
python tools/launch-studio.py --path /path/to/your-project
```

You can pick your working mode, compare 3 live WCAG-checked color previews, test all 8 animation feels interactively, extract colors offline from a screenshot, and copy a ready-to-paste prompt in seconds.

---

## Step 1: Copy the Skills Into Your AI Coding Editor

Clone this repository once, then copy `skills/` into your editor's skills folder:

- **Claude Code**: copy `skills/*` into `.claude/skills/`
- **Cursor**: copy `skills/*` into `.cursor/skills/`
- **Windsurf**: copy `skills/*` into `.windsurf/skills/`
- **OpenAI Codex**: copy `skills/*` into `.agents/skills/` (and copy `AGENTS.md` to your project root)
- **VS Code Agent Mode**: copy `skills/*` into `.github/skills/` or `.agents/skills/`

*(Need step-by-step commands? See [installation.md](installation.md).)*

---

## Step 2: Say What You Want in Plain English

Open your AI editor and type any normal sentence. You never have to name internal skills or libraries:

- *"Build me a beautiful website for my neighborhood bakery."*
- *"Make my dashboard look premium without breaking my backend."*
- *"Add Apple-style animations to my app."*
- *"Use forest green colors and show me visual previews first."*
- *"Make this page look like my reference screenshot `./inspiration.png`."*
- *"Improve the mobile version of my website."*
- *"Review and polish my entire frontend."*
- *"I'm not sure what style fits—show me 3 different visual looks first."*

---

## Step 3: Pick What Looks Best (Or Say "Surprise Me")

Instead of throwing technical jargon at you, the agent will:

1. **Inspect your existing project automatically** (framework, CSS, installed packages, and protected backend files—so you aren't quizzed on technical details).
2. **Ask only a few quick, plain-English questions**—and let you skip anything by replying **"Surprise me"**.
3. **Show actual visual color previews** (buttons, cards, text, borders) instead of making you decode hex codes or color harmony math.
4. **Ask how animations should *feel*** (e.g., *Smooth & Apple-like*, *Cinematic scroll*, *Quiet & minimal*, *Calm / No motion*) and pick the right technology automatically.
5. **Show a short Design Proposal before big changes** so you can approve or tweak colors, fonts, layout, or motion before any major redesign happens. *(Small explicit tweaks skip the ceremony and happen right away.)*
6. **Remember your approved style in `.design/`** so every future page matches automatically—without ever overwriting your saved design system unless you explicitly approve it.

---

## Safety Guarantee for Existing Apps

**Frontend Preservation Mode is ON by default.** When you ask the agent to redesign an existing app, it will **never** touch your backend code, database, API endpoints, login/auth logic, or `.env` files. At the end, it always lists every frontend file it edited and confirms zero backend files changed.

---

## Beginner Path vs Experienced Developer Path

| If you are... | How to work fastest |
| --- | --- |
| **A beginner / founder / designer** | Speak in plain English, pick from visual previews, say `"Surprise me"` whenever you want smart defaults, and use quick shortcuts from [commands.md](commands.md). |
| **An experienced frontend developer** | Specify exact frameworks, token formats (`Tailwind v4 @theme`, `W3C DTCG JSON`), `.design/profile.json`, exact libraries (`Motion.dev only`, `Pure CSS only`), or invoke any individual skill directly from [skill-selection.md](skill-selection.md). |

Next steps:
- Explore shortcuts in [commands.md](commands.md)
- Check common fixes in [troubleshooting.md](troubleshooting.md)
- Browse concrete worked examples in [examples/color-palettes/emerald-green-palettes.md](../examples/color-palettes/emerald-green-palettes.md)
