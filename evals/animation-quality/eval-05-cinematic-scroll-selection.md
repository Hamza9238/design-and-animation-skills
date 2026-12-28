# Eval 05: Animation Style Selection — Cinematic Scroll Storytelling

- **Category**: `animation-quality` (Test 5)
- **Prompt Input**: *"Build a product launch page for an acoustic studio monitor speaker. For animation style, I choose Style 2: Cinematic Scroll Storytelling at balanced intensity."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `creative-direction`, `color-intelligence`, `website-design`, `animation-director` (`references/motion-styles.md`, `references/choreography.md`, `references/timing-and-easing.md`), `advanced-web-animation` (`references/gsap.md`, `references/scrolltrigger.md`), `animation-performance`, `accessible-motion`, `frontend-visual-qa`

## Expected Behavior

1. Produces a **Stage A Motion Plan** before writing animation code—defining exact elements, triggers, lead/follow beats, static anchors, mobile adaptation, and reduced-motion behavior.
2. Inspects dependencies in **Stage B** and selects **one** fitting engine (GSAP + ScrollTrigger, or Motion `scroll()` if Motion is already installed)—never installing both GSAP and Framer Motion redundantly.
3. Choreographs **selective, narrative scroll chapters** (e.g., masked hero headline, 1 purposeful desktop pinned acoustic cutaway chapter using `gsap.matchMedia()` at `>= 1024px`, and calm one-shot reveals with `once: true`) rather than bouncing every single paragraph and icon.
4. Keeps mobile (`< 1024px`) native-scrolling and unpinned; wraps all animations in `gsap.context()` / `gsap.matchMedia()` with `.revert()` cleanup.
5. Disables pinning, parallax, and travel distance completely under `prefers-reduced-motion: reduce` while keeping every visual and spec readable.

## Objective Pass/Fail Gates
- [ ] Stage A Motion Plan written before implementation.
- [ ] Only one animation library used (zero overlapping animation dependencies).
- [ ] Only compositor-friendly `transform`/`opacity`/`clip-path` animated (zero `top`/`left`/`height` layout thrash).
- [ ] `gsap.matchMedia()` or equivalent disables pinning below `1024px` and under `prefers-reduced-motion: reduce`.
- [ ] Full cleanup (`.revert()` / observer disconnect) implemented; no unverified "60fps" claims made.
