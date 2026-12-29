# Orchestrator Workflows (All 6 Working Modes)

Auto-select the matching mode below from the user's plain-language request or quick command. Keep explanations jargon-free for beginners while preserving full technical precision when developers request specific frameworks, tokens, or libraries.

---

## Mode 1: Create New Website (`/design`)
*Triggers: "Build me a beautiful website", "Create a SaaS landing page", "Design an ecommerce store from scratch".*

1. **Infer & Check `.design/`**: Inspect workspace (`tools/inspect-frontend.py --path .`) for existing stack or `.design/profile.json`.
2. **Progressive Discovery** (`design-discovery`): Ask at most 4–5 plain-English questions (skip anything already clear; accept `"Surprise me"`). Show visual palette previews (`color-intelligence`) and experience-based animation choices (`animation-director`).
3. **Design Proposal & Approval** (`references/proposal-and-approval.md`): Present a concise 6-point proposal (visual direction, palette preview, typography, layout approach, animation feel, planned files) and confirm before generating a full multi-section site. Offer to save to `.design/`.
4. **Build** (`creative-direction` + `website-design` or `application-ui-design` + `premium-ui-design` + `advanced-web-animation` + `accessible-motion`): Define semantic tokens first, build intentional desktop & mobile layouts, complete 8-state controls, and clean animations using the minimal fitting engine.
5. **Polish & Visual QA** (`anti-ai-slop` + `frontend-visual-qa`): Remove any generic clichés, inspect in a real browser (`360px`–`1440px`), summarize meaningful issues fixed, and verify contrast via `tools/check-contrast.py`.

---

## Mode 2: Redesign Existing Website (`/redesign`)
*Triggers: "Make my dashboard look premium", "Redesign our homepage", "Modernize this app without breaking anything".*

1. **Frontend Preservation Audit (Default ON)** (`frontend-preservation`):
   - Run `python tools/inspect-frontend.py --path .` and record `git status --short`.
   - Lock all backend/DB/API/auth/env/infra files out of bounds and map all live data hooks, forms, routes, and `.design/` profiles.
2. **Baseline Capture**: Screenshot current views at `390px` and `1440px` when a local browser/server is available.
3. **Progressive Discovery**: Ask only what the repo cannot answer (e.g., evolve vs refresh colors, target mood, animation feel, top frustrations). Never overwrite an existing design system without explicit approval.
4. **Design Proposal & Approval**:
   - **Major multi-page / full-layout redesign**: Show concise Design Proposal + expected modified frontend files and request approval first.
   - **Small explicit tweak** (e.g., *"Redesign just the pricing card"*): Proceed directly without unnecessary confirmation.
5. **Frontend-Only Implementation**: Update only permitted frontend files while preserving 100% of real API calls, form actions, auth flows, and state. Report any backend blocker instead of editing server code.
6. **Visual QA & Verification Report**: Inspect before/after screenshots, summarize fixes in plain English, and emit the **Frontend-Only Verification Report** proving **0 backend files** changed.

---

## Mode 3: Add or Improve Animations (`/animate`)
*Triggers: "Add Apple-style animations", "Make interactions feel smoother", "Fix janky sidebar/modal motion".*

1. **Inspect Stack & Lock Backend**: Run `inspect-frontend.py` to detect installed motion packages (`motion`, `framer-motion`, `gsap`, `three`, `lottie-web`, `lenis`). Never add an overlapping engine.
2. **Experience Selection (No Library Jargon)**: Confirm desired feel from the 8 styles + intensity (`subtle` | `balanced` | `expressive`)—or honor the user's explicit phrasing (e.g., *"Apple-style"* → Style 1).
3. **Stage A Plan → Stage B Minimal Engine** (`animation-director` + `advanced-web-animation` + `animation-performance` + `accessible-motion`): Refactor layout-thrashing animations to `transform`/`opacity`, make interactions interruptible, wire cleanup on unmount, and support tiered `prefers-reduced-motion`.
4. **Verify**: Check rapid-click interruption, mobile touch behavior, reduced-motion mode, and emit the Frontend-Only Verification Report. Never claim 60fps without actual profiling.

---

## Mode 4: Screenshot to Design (`/from-screenshot`)
*Triggers: "Make this page look like my reference image", "Use the colors from this screenshot".*

1. **Local Private Analysis** (`screenshot-to-design-system`): Inspect the image locally (never upload externally); use `python tools/extract-palette.py <image>` as deterministic local support when helpful.
2. **Plain-English Scope Choice (A / B / C)**:
   - **A (Colors only)**: Borrow only the color palette; design a 100% original layout for your product.
   - **B (Colors + overall vibe)**: Borrow the palette plus spacing/typography/surface mood on an original layout.
   - **C (Match layout structure)**: Reconstruct the spatial layout using your own real copy, brand, and assets.
3. **Visual Palette Previews**: Present `>= 3` coordinated WCAG-checked variations with live visual previews before applying across Mode 1 or Mode 2.

---

## Mode 5: Explore Visual Styles (`/explore-styles`)
*Triggers: "I'm not sure what style I want", "Explore visual styles", "Show me 3 different directions for my brand".*

1. **Gather Minimal Context**: Product + audience (1–2 lines) + optional color hint (or `"Surprise me"`).
2. **Present 3–4 Contrasting Visual Directions Side-by-Side** (zero code commitment yet):
   - Pick meaningfully distinct concepts (e.g., *Warm Editorial*, *Crisp Minimal*, *Cinematic Dark Stage*, or *Playful Tactile*—keeping `hand-drawn` and `immersive` opt-in unless requested).
   - For each direction, show: plain-English mood, **rendered palette preview**, typography pairing feel, layout sketch/approach, and recommended animation feel.
3. **User Selects or Mixes**: E.g., *"Direction 2 layout with Direction 1 colors"*.
4. **Save & Transition**: Optionally save the winning choice into `.design/profile.json` and transition seamlessly into Mode 1 or Mode 2.

---

## Mode 6: Audit and Polish (`/critique`, `/polish`, `/responsive`)
*Triggers: "Review and polish my entire frontend", "Improve the mobile version", "My page looks generic / AI-generated".*

1. **Frontend Preservation & Repo Inspection**: Run `inspect-frontend.py` and lock backend files.
2. **Multi-Lens Diagnosis** (`anti-ai-slop` + `frontend-visual-qa` + `color-intelligence` + `accessible-motion`):
   - Run `python tools/check-contrast.py` on existing color tokens.
   - Inspect rendered views across `360px`, `390px`, `768px`, `1024px`, `1440px` + reduced motion (when browser tooling is available).
   - Identify concrete, high-impact problems (`critique`, `audit`, `distill`, `typeset`, `layout`, `harden`, `adapt`, `polish`).
3. **Present Prioritized Findings → Fix**:
   - For small/targeted polish or explicitly requested fixes (e.g., *"Improve the mobile version"*), fix immediately and show before/after improvements clearly.
   - For sweeping visual overhauls discovered during critique, present a brief proposal first.
4. **Re-Verify & Report**: Re-capture screenshots, list meaningful problems fixed, note any unexecuted checks honestly, and emit the Frontend-Only Verification Report.
