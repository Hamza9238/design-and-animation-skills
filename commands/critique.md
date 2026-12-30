---
description: Run a plain-English UX, visual hierarchy, contrast, and anti-AI-slop diagnosis ranked by highest user impact.
argument-hint: "[page, URL, component, or 'entire frontend']"
---

# `/critique` — Plain-English Visual & UX Critique (Mode 6)

Follow `skills/anti-ai-slop/SKILL.md` (`critique` + `audit`) and `skills/frontend-visual-qa/SKILL.md`:

1. Inspect the frontend codebase (read-only first) and capture/review live rendered screenshots across `360px`, `390px`, `768px`, `1024px`, and `1440px` whenever browser tooling is available.
2. Audit against the 14 AI-slop clichés, visual hierarchy clarity, 8-state component completeness, typography, spacing rhythm, responsive mobile ergonomics, and WCAG 2.2 contrast (`python tools/check-contrast.py`).
3. Present the **top 5–8 highest-impact findings** in concrete, plain English (e.g., *"Secondary labels fail readability at 2.8:1 contrast"* or *"Three identical glowing cards bury the real product preview"*), never vague opinions.
4. For each finding, propose a concrete frontend-only fix—and clearly state what checks were actually executed vs any browser/FPS checks not yet run.
5. Wait for confirmation before sweeping layout overhauls, or apply explicitly requested targeted fixes immediately.
