---
name: design-discovery
description: Progressive, jargon-free conversational preference discovery with sensible defaults and "Surprise me" delegation. Infers technical details from the codebase automatically, asks only essential questions, and presents visual and experience choices instead of technical jargon. Use when starting a new interface, redesign, or style exploration.
license: MIT
compatibility: Framework-independent Agent Skill. Uses tools/inspect-frontend.py and tools/design-profile.py when available to infer repo facts and reuse .design/ preferences automatically.
metadata:
  author: premium-frontend-design-skills
  version: "1.1.0"
  category: discovery
---

# Design Discovery (Progressive & Visual-First)

Make setting up a distinctive design effortless—even for users with zero background in frontend design, color theory, or animation libraries.

## Core UX Principles

1. **Infer Technical Details Automatically**: Run `python tools/inspect-frontend.py --path .` (or inspect project files) **before** asking anything. Never ask users about their framework, CSS setup, breakpoints, or installed animation libraries when the repo already reveals them.
2. **Reuse `.design/profile.json` Automatically**: If the project already has an approved `.design/profile.json`, reuse those preferences immediately and let the user know they can say *"change style"* anytime—never repeat discovery unnecessarily and never overwrite an existing profile without approval.
3. **Speak in Visuals & Feelings, Not Jargon**:
   - **NEVER** ask a beginner *"Which color harmony algorithm (split-complementary vs tetradic)?"* → Instead show **rendered visual palette previews** and ask which one looks right.
   - **NEVER** ask a beginner *"Should we use GSAP ScrollTrigger or Motion.dev?"* → Instead ask **what feel/experience** they want, then pick the minimal library behind the scenes.
   - **NEVER** ask a beginner *"What CSS media-query breakpoints do you want?"* → Automatically inspect the project and design cleanly for phones, tablets, laptops, and desktops.
4. **Always Allow Skipping or `"Surprise me"`**: Every question has a sensible default, and users can reply **"Surprise me"** (for everything or for any individual item) to let the agent curate domain-appropriate choices.

## Concise Progressive Questions (Ask Only What's Missing)

Keep discovery to **at most 4–5 compact items** in one message—skip anything already answered in the prompt or `.design/profile.json`:

1. **What are we building & who is it for?** *(skip if already stated)* — e.g., online shop, personal portfolio, business dashboard, booking app.
2. **Visual Direction** *(offer 3–4 plain-English fits + `"Surprise me"`)*:
   - Clean & minimal · Warm editorial · Sleek modern product · Bold cinematic · Friendly & playful · Refined luxury *(mention hand-drawn or 3D immersive only if requested)*
3. **Colors — MANDATORY** *(accept plain descriptions, colors, a screenshot, or `"Surprise me"`)*:
   > **What color vibe fits best?**
   > - Dark and sophisticated · Light and minimal · Warm and natural · Cool and modern · Vibrant and energetic · Luxury and muted
   > - Use my brand color(s) *(e.g., `forest green`, `#0F766E`, or paste RGB/palette)*
   > - Match colors from a reference image / screenshot
   > - **Surprise me** *(suggest 3 visual options tailored to my product)*
4. **Animation Feel & Intensity — MANDATORY for interactive/full pages**:
   > **How should the page feel when you scroll and click?** *(Pick 1 main feel, optional 2nd, or `"Surprise me"`)*
   > 1. **Smooth & Apple-like** — fluid, tactile, responsive feel
   > 2. **Cinematic scroll story** — dramatic reveals as you scroll
   > 3. **Playful & bouncy** — energetic, friendly motion
   > 4. **Editorial typography** — magazine-style headline reveals
   > 5. **Quiet & minimal** — calm, barely-there polish
   > 6. **3D & immersive** — interactive visual background *(includes automatic mobile/calm fallback)*
   > 7. **Crisp UI feedback** — snappy buttons, tabs, drawers, and forms
   > 8. **Calm / No motion** — instant, distraction-free transitions
   >
   > **Intensity**: `subtle` | `balanced` *(default)* | `expressive`
5. **Device Focus & Reference (optional)**: Mostly phones, mostly desktop, or both equally? Any screenshot/site you admire? *(Default: balanced phone + desktop.)*

## After Discovery: Visual Alternatives First

- Immediately route color input through [color-intelligence](../color-intelligence/SKILL.md) to show **>= 3 rendered visual palette previews** (not hex lists alone)—or [screenshot-to-design-system](../screenshot-to-design-system/SKILL.md) with plain A / B / C choices if an image was provided.
- For major builds or redesigns, bundle the confirmed choices into the concise **Design Proposal** ([proposal-and-approval.md](../frontend-design-orchestrator/references/proposal-and-approval.md)) before writing large code changes.
- For `"Surprise me"` / `"Just build it"` requests, pick domain-authentic defaults (never generic dark-purple-bento clichés), build cleanly, and still present a crisp 5-line summary of the palette, style, and motion chosen so anything can be adjusted in one reply.

## Compact Discovery Summary

Record before moving to `creative-direction` or implementation:
- **Mode & Project Type**: (e.g., Mode 2 Redesign · #7 Analytics Dashboard)
- **Inferred Stack**: (detected from repo automatically)
- **Visual Direction & Audience**: (1 line)
- **Color Choice**: (selected visual option or screenshot + scope)
- **Animation Experience**: (chosen style + optional secondary + intensity)
- **Responsive Focus & `.design/` Profile**: (phone/desktop priority; saved/reused status)
