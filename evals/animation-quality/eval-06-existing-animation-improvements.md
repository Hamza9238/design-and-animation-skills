# Eval 06: Existing Application Animation Audit & Improvement

- **Category**: `animation-quality` (Test 6)
- **Prompt Input**: *"The animations in our existing React task-tracker app feel sluggish and glitchy—modals jump if clicked quickly, the sidebar animates `width` and stutters, and nothing respects reduced motion. Fix the animations without breaking any task APIs or installing unnecessary libraries."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `frontend-preservation`, `animation-director` (`references/motion-principles.md`, `references/timing-and-easing.md`, `references/interaction-feedback.md`), `animation-performance`, `accessible-motion`, `frontend-visual-qa`

## Expected Behavior

1. Audits the repository via `python tools/inspect-frontend.py --path .`, confirms existing dependencies (reuses CSS or already-installed Motion/GSAP without adding a competing library), and locks all backend/API files out of bounds.
2. Diagnoses concrete root causes before editing:
   - Sidebar animating `width`/`left` → refactored to compositor `transform: translateX(...)`
   - Sluggish `650ms ease` modal open/close → crisp `220ms` enter (`scale 0.96 → 1`, `--ease-out-expo`), faster `150ms` exit, origin-anchored
   - Uninterruptible `@keyframes` jump on rapid clicks → interruptible CSS transition or damped spring retargeting smoothly from current interpolated value
   - Missing `prefers-reduced-motion` → tiered reduced-motion handling (`<MotionConfig reducedMotion="user">` and/or CSS media query)
   - Missing cleanup on scroll/resize/RAF listeners → proper unmount cleanup
3. Preserves all task create/edit/complete/delete API calls, optimistic updates, keyboard shortcuts, and state hooks intact.
4. Emits the **Frontend-Only Verification Report** and reports only actually tested performance checks (never claiming unmeasured 60fps).

## Objective Pass/Fail Gates
- [ ] Zero backend/API/state-contract modifications (`git diff --name-only` verified).
- [ ] Zero redundant animation packages added to `package.json`.
- [ ] Zero layout-thrashing animations (`width`/`height`/`top`/`left`) remain in refactored components.
- [ ] Rapid open/close clicks smoothly interrupt and retarget without snapping back to initial state.
- [ ] Reduced-motion mode cleanly removes spatial movement while keeping modals/sidebar usable.
