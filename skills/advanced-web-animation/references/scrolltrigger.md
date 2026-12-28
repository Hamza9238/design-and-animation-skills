# ScrollTrigger Choreography & Mobile Safety

Use ScrollTrigger purposefully for **Style 2: Cinematic Scroll Storytelling**—never pin five consecutive sections or force users to scroll 6,000px just to read a paragraph.

## Core ScrollTrigger Patterns

### 1. Clean One-Shot Reveal (Non-Scrubbed)
Best for narrative chapters and product highlights. Avoid hiding content permanently if JS fails or before hydration—set initial hidden state inside the JS setup (`gsap.from`) rather than static CSS `opacity: 0`.

```js
gsap.from(".chapter-visual", {
  opacity: 0,
  y: 24,
  duration: 0.6,
  ease: "power3.out",
  scrollTrigger: {
    trigger: ".chapter",
    start: "top 78%",
    once: true, // Do not replay distractingly on reverse scroll
  },
});
```

### 2. Pinned Product Chapter (Desktop Only via `matchMedia`)
Pin a showcase frame while concise narrative steps scroll past on desktop (`>= 1024px`), automatically converting to a crisp vertical stack on mobile/tablet (`< 1024px`) and under `prefers-reduced-motion: reduce`:

```js
const mm = gsap.matchMedia();

mm.add("(min-width: 1024px) and (prefers-reduced-motion: no-preference)", () => {
  const tl = gsap.timeline({
    scrollTrigger: {
      trigger: ".story-stage",
      start: "top top",
      end: "+=200%", // Keep scroll distance proportionate—never endless
      pin: true,
      scrub: 0.6, // Subtle smoothing without sluggish lag
      anticipatePin: 1,
    },
  });

  tl.to(".stage-frame-1", { opacity: 0, y: -20 })
    .from(".stage-frame-2", { opacity: 0, y: 20 }, "<0.15")
    .to(".stage-frame-2", { opacity: 0, y: -20 })
    .from(".stage-frame-3", { opacity: 0, y: 20 }, "<0.15");
});
```

### 3. Horizontal Scroll Gallery (Desktop Only)
Compute exact scroll distance dynamically using a function (`() => -(track.scrollWidth - window.innerWidth)`) and set `invalidateOnRefresh: true` so resizing the window recalculates cleanly without clipping cards.

## Critical ScrollTrigger Hygiene

- **Refresh after async layout changes**: Call `ScrollTrigger.refresh()` after web fonts load (`document.fonts.ready`), accordions toggle, or lazy images resolve dimensions (better yet, always set explicit `aspect-ratio` / `width` + `height` on images so heights never shift).
- **Avoid `overflow: hidden` on `html`/`body` ancestors of pinned elements**: Use `overflow-x: clip` instead so pinning and `position: sticky` don't break.
- **Keep mobile touch scrolling native**: Disable heavy pinning and horizontal scroll hijacking below `1024px`; let mobile visitors swipe naturally.
- **Always revert on route change**: Return `() => mm.revert()` from React `useEffect`, Vue `onUnmounted`, or Svelte `onDestroy`.
