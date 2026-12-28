# GSAP Implementation Reference

Use GSAP (`gsap`) when the Stage A Motion Plan calls for multi-element choreographed timelines, ScrollTrigger storytelling, FLIP layout morphs, or advanced typographic splits. Never install GSAP just for basic CSS hover transitions.

## Mandatory Cleanup Pattern: `gsap.context()` & `gsap.matchMedia()`

In React, Vue, Svelte, or any SPA router, **always** scope every GSAP tween, timeline, and ScrollTrigger inside `gsap.context()` or `gsap.matchMedia()` and call `.revert()` on unmount to guarantee zero memory leaks or duplicate triggers:

```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

export function mountHeroChoreography(containerEl) {
  const mm = gsap.matchMedia();

  // Desktop & motion-enabled path
  mm.add("(prefers-reduced-motion: no-preference)", () => {
    const ctx = gsap.context(() => {
      const tl = gsap.timeline({ defaults: { ease: "power3.out" } });

      tl.from(".hero-headline-line", {
        yPercent: 105,
        duration: 0.65,
        stagger: 0.08,
      })
        .from(".hero-subcopy", { opacity: 0, y: 14, duration: 0.45 }, "-=0.35")
        .from(".hero-visual", { opacity: 0, scale: 0.98, duration: 0.55 }, "-=0.3");
    }, containerEl);

    return () => ctx.revert();
  });

  // Reduced-motion path: crisp opacity fade only, zero movement
  mm.add("(prefers-reduced-motion: reduce)", () => {
    const ctx = gsap.context(() => {
      gsap.from(".hero-subcopy, .hero-visual", { opacity: 0, duration: 0.2 });
    }, containerEl);

    return () => ctx.revert();
  });

  return () => mm.revert();
}
```

## FLIP State Transitions (`gsap/Flip`)

Use `Flip` when an element moves cleanly between containers, expands from a thumbnail to a detail sheet, or reorders on filter changes without layout jumps:

```js
import { Flip } from "gsap/Flip";
gsap.registerPlugin(Flip);

const state = Flip.getState(".gallery-card");
applyCategoryFilter(nextCategory); // DOM updates first
Flip.from(state, {
  duration: 0.42,
  ease: "power2.inOut",
  stagger: 0.03,
  absolute: true,
  prune: true,
});
```

## Optional Lenis Smooth Scroll Sync

Only add Lenis when explicitly building Style 2 (Cinematic Scroll Storytelling) or an editorial/agency showcase—**never** add smooth-scroll hijacking to enterprise dashboards, docs, or forms. When used, always sync with GSAP's ticker and disable cleanly on reduced motion:

```js
import Lenis from "lenis";

if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const lenis = new Lenis({ lerp: 0.1, smoothWheel: true });
  lenis.on("scroll", ScrollTrigger.update);

  const tick = (time) => lenis.raf(time * 1000);
  gsap.ticker.add(tick);
  gsap.ticker.lagSmoothing(0);

  // Cleanup: gsap.ticker.remove(tick); lenis.destroy();
}
```

## Split Text Accessibility Rule

Whenever splitting headings into lines/words/chars (via `SplitText` or custom wrappers):
- Set `aria-label="Full original heading text"` on the parent heading element.
- Set `aria-hidden="true"` on the generated inner span fragments so screen readers never spell out broken syllables.
- Keep `overflow: hidden` on the line mask wrapper and animate `yPercent` on the inner span.
