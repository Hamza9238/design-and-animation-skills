---
name: frontend-design-orchestrator
description: Single intelligent entry point for all frontend design, redesign, UI/UX, color palettes, screenshot-to-design, animations, style exploration, and visual polish tasks. Accepts ordinary natural language ("Build me a beautiful website", "Make my dashboard look premium", "Add Apple-style animations", "Surprise me") or quick commands, manages .design/ profiles, enforces frontend-only safety by default, and routes automatically to specialized skills.
license: MIT
compatibility: Framework-independent Agent Skill for Claude Code, Cursor, Windsurf, OpenAI Codex, VS Code agents, and other Agent Skills-compatible tools. Optional Python 3.10+ for helper scripts in tools/.
metadata:
  author: premium-frontend-design-skills
  version: "1.1.0"
  category: orchestration
---

# Frontend Design Orchestrator

The **one entry point** users interact with. Beginners never need to know skill names, CSS breakpoints, color harmony algorithms, or animation libraries—they simply describe what they want in plain language (or say `"Surprise me"`). Experienced developers can still specify exact design systems, `.design/` profiles, libraries, or individual skills anytime.

## Natural-Language Entry Examples (Zero Jargon Required)

- *"Build me a beautiful website for my coffee brand."* → Mode 1 (*Create new website*)
- *"Make my dashboard look premium."* → Mode 2 (*Redesign existing website*)
- *"Add Apple-style animations."* → Mode 3 (*Add or improve animations*)
- *"Use these colors"* / *"Make this page look like my reference image."* → Mode 4 (*Screenshot to design* / `color-intelligence`)
- *"Show me a few different looks before we build."* → Mode 5 (*Explore visual styles*)
- *"Improve the mobile version"* / *"Review and polish my entire frontend."* → Mode 6 (*Audit and polish*)

Optional quick shortcuts (`/design`, `/redesign`, `/animate`, `/palette`, `/from-screenshot`, `/explore-styles`, `/critique`, `/polish`, `/responsive`, `/profile`) are documented in [references/quick-commands.md](references/quick-commands.md) and always coexist with natural language.

## The 6 Natural Working Modes

Auto-detect the active mode and follow its matching playbook in [references/workflow.md](references/workflow.md):

1. **Create new website** — Greenfield websites and web applications (all 21 types).
2. **Redesign existing website** — Frontend-only redesign of an existing app/page with preservation active by default.
3. **Add or improve animations** — Feel-first motion design, library auto-selection, performance, and reduced-motion polish.
4. **Screenshot to design** — Local visual/offline color extraction with explicit **A / B / C** scope control.
5. **Explore visual styles** — Present 3–4 contrasting visual directions & palette previews side-by-side before committing to code.
6. **Audit and polish** — Anti-AI-slop critique, responsive mobile upgrades, contrast/a11y audit, and browser visual QA.

## The Orchestration Protocol

Load **only** the skills and references required for the current step (progressive disclosure). See [references/skill-routing.md](references/skill-routing.md) for the full 21-type routing matrix.

1. **Detect Mode & Scope**: Classify into one of the 6 modes and assess change size (*small explicit tweak* vs *major/irreversible transformation*).
2. **Enforce Frontend Preservation (Default ON)** on any existing repository:
   - Run `python tools/inspect-frontend.py --path .` (or inspect manually) and record `git status`.
   - Activate [frontend-preservation](../frontend-preservation/SKILL.md): lock backend/DB/API/auth/env/infra files out of bounds and map live frontend integrations.
3. **Check `.design/` Project Profile** ([references/design-profile.md](references/design-profile.md)):
   - If `.design/profile.json` exists, load and reuse approved colors, typography, visual style, and animation choices across new pages automatically.
   - **Never overwrite** an existing `.design/` profile or design system without explicit user approval.
4. **Run Progressive, Visual-First Discovery** ([design-discovery](../design-discovery/SKILL.md)):
   - Infer framework, styling, existing libraries, and breakpoints from the repo—never quiz users on technical details.
   - Ask only essential unanswered preferences, offer sensible defaults + `"Surprise me"`, show **actual palette previews** (via [color-intelligence](../color-intelligence/SKILL.md)) instead of color-theory jargon, and ask for **animation feel** (via [animation-director](../animation-director/SKILL.md)) instead of GSAP/Motion library names.
5. **Design Proposal & Smart Approval** ([references/proposal-and-approval.md](references/proposal-and-approval.md)):
   - For **major builds or redesigns**: Present a concise Design Proposal (visual direction, palette preview, typography, layout approach, animation feel, expected frontend file changes) and ask for approval before large edits. Offer to save approved choices to `.design/`.
   - For **small, explicitly requested changes** (e.g., *"Fix mobile spacing on the navbar"*): Skip heavy proposal confirmation and execute cleanly.
6. **Translate Preferences → Technical Implementation**:
   - Route silently to the matched subset of skills (`creative-direction`, `website-design` or `application-ui-design`, `premium-ui-design`, `animation-director` + `advanced-web-animation`, `animation-performance`, `accessible-motion`, `anti-ai-slop`).
   - Reuse existing dependencies; never stack overlapping animation libraries; keep `styles/hand-drawn` and `styles/immersive` strictly opt-in.
7. **Intelligent Review, Refinement & Honest Reporting**:
   - Run [frontend-visual-qa](../frontend-visual-qa/SKILL.md) in a real browser (`360px`, `390px`, `768px`, `1024px`, `1440px`) whenever browser tooling is available; show meaningful problems found and how they were fixed.
   - Run `python tools/check-contrast.py` on final color tokens.
   - Never claim visual, browser, WCAG, or 60fps verification that was not actually run.
   - On existing projects, emit the **Frontend-Only Verification Report** listing all modified files and confirming **0 backend files** changed.

## Conflict Resolution Precedence

1. **Frontend Preservation** (never touch backend/API/DB/auth/env/infra; explain blockers instead)
2. **Accessibility & Reduced Motion** (WCAG contrast, keyboard, focus, `prefers-reduced-motion`)
3. **Existing Approved `.design/` Profile & Explicit User Preferences** (never overwrite without approval)
4. **Domain Usability & Performance** (clarity, mobile ergonomics, minimal dependencies)
5. **Creative Direction & Visual Ambition** (distinctiveness, typography, choreography)

## Orchestrator References (Load On Demand)

- [references/workflow.md](references/workflow.md) — Step-by-step playbooks for all 6 working modes
- [references/skill-routing.md](references/skill-routing.md) — 21-project-type routing table & opt-in gates
- [references/design-profile.md](references/design-profile.md) — `.design/` project profile schema, reuse, and overwrite safety
- [references/proposal-and-approval.md](references/proposal-and-approval.md) — Concise Design Proposal template & small-vs-large approval rules
- [references/quick-commands.md](references/quick-commands.md) — Discoverable shortcut commands mapped to natural language
