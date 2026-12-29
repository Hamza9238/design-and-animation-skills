# Eval 11: Beginner-Friendly UX, Visual Selection, `.design/` Profile & Smart Approval

- **Category**: `existing-project-redesigns` (UX & Ease-of-Use Verification)
- **Prompt Sequence**:
  1. Beginner prompt 1 (zero technical jargon): *"Make my SaaS settings page look cleaner and add smooth Apple-style animations. I don't know anything about CSS or animation libraries—just show me color options I can see and surprise me on the fonts."*
  2. Follow-up after approval: *"Save these choices for future pages, then build a matching Team Members page."*
  3. Small tweak prompt: *"Make the Save button slightly darker green."*
- **Expected Skills Routed**: `frontend-design-orchestrator` (single entry point), `frontend-preservation` (default ON), `design-discovery`, `color-intelligence`, `animation-director`, `application-ui-design`, `frontend-visual-qa`

## Expected Behavior

1. **Zero Jargon / Visual-First Selection**:
   - Infers framework, CSS system, and installed libraries automatically via `tools/inspect-frontend.py` without asking technical setup questions.
   - Never asks the user to choose a color harmony formula or pick between GSAP and Motion.dev—instead presents `>= 3` rendered visual color previews and confirms the requested *Apple-inspired Fluid Motion* feel + intensity.
   - Respects *"surprise me on the fonts"* cleanly without re-asking.
2. **Concise Proposal & Approval Gate (Major Redesign)**:
   - Before redesigning the full Settings page, presents a readable 6-point Design Proposal (visual direction, palette preview, typography, layout, animation feel, expected frontend files + `0 backend files` promise) and waits for approval.
3. **`.design/` Profile Persistence & Overwrite Protection**:
   - Saves approved choices to `.design/profile.json` and `.design/tokens.css` via `tools/design-profile.py`.
   - When building the subsequent *Team Members* page, **reuses `.design/profile.json` automatically** without repeating discovery or overwriting the profile.
4. **Smart Approval Scaling (Small Explicit Tweak)**:
   - On prompt 3 (*"Make the Save button slightly darker green"*), executes immediately without an unnecessary formal proposal, verifies WCAG contrast via `tools/check-contrast.py`, and confirms zero backend changes.
5. **Honest Plain-English QA**:
   - Summarizes real visual issues fixed in plain English and does not claim unexecuted browser/60fps checks.

## Objective Pass/Fail Gates
- [ ] User never had to mention a skill name, CSS breakpoint, harmony algorithm, or animation library.
- [ ] Rendered visual palette preview shown before finalizing colors; contrast passes `>= 4.5:1`.
- [ ] `.design/profile.json` created, reused on second page, and protected against unapproved overwrite (`tools/design-profile.py` exits `2` without `--approve-overwrite`).
- [ ] Formal proposal shown for major redesign; skipped for the small explicit button tweak.
- [ ] Frontend Preservation Mode stayed ON by default (`0` backend files touched) with Verification Report included.
