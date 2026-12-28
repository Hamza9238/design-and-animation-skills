# WebGL, Shaders & 3D Immersive Reference (Strictly Opt-In)

Never add WebGL, Three.js, React Three Fiber, or interactive fluid backgrounds automatically. Use this reference **only** when the user explicitly requests **Style 6 (3D & Immersive)** or approves an immersive hero/product visualization after understanding the performance tradeoffs.

## Optional Pattern: Interactive WebGL Fluid Background

Adapted in concept from `tkabalin/WebGL-Fluid-Background` (MIT, based on PavelDoGreat's Navier-Stokes WebGL fluid simulation):

- **Use Cases**: Art-directed agency heroes, creative portfolios, music/event launches, interactive experimental brand pages.
- **Layout Anatomy**:
  - Mount the `<canvas>` inside a dedicated hero/background container (`position: fixed` or `position: absolute; inset: 0; height: 100svh; z-index: 0; pointer-events: none` or delegated pointer forwarding from hero container so document scrolling and text selection remain 100% functional).
  - Keep foreground content (`z-index: 1`) readable with verified WCAG `>= 4.5:1` contrast against the fluid's brightest possible splash state (apply a calibrated dark/light scrim layer between canvas and typography).

## Mandatory Safety & Performance Guardrails

Every WebGL / Three.js / Fluid implementation **MUST** include all 6 safeguards:

1. **Reduced-Motion Static Fallback**: Check `window.matchMedia("(prefers-reduced-motion: reduce)").matches` **before** creating a WebGL context. When reduced motion is requested, render a curated static CSS radial gradient or crisp still image—zero WebGL loop.
2. **DPR Capping & Resolution Scaling**: Never render shaders at full `3x` Retina pixel count. Cap pixel ratio (`Math.min(window.devicePixelRatio, 1.75)` or `1.5` for heavy fragment shaders) and downscale off-screen simulation buffers (`simResolution: 128` on desktop, `64` on mobile).
3. **Viewport Visibility Pausing**: Attach an `IntersectionObserver` AND `document.visibilitychange` listener. Pause `requestAnimationFrame` immediately when the canvas scrolls out of view or the browser tab is hidden.
4. **Low-Power / Mobile Fallback**: Detect coarse pointers (`(pointer: coarse)`), low hardware concurrency (`navigator.hardwareConcurrency <= 4`), or `navigator.connection?.saveData === true`, and gracefully step down to a lightweight CSS ambient gradient or lower-resolution texture.
5. **WebGL Context-Loss & Fallback Detection**: Check `canvas.getContext("webgl2") || canvas.getContext("webgl")` cleanly and listen for `webglcontextlost`; fall back transparently to styled CSS if WebGL is unavailable.
6. **Strict Resource Disposal on Unmount**: Cancel `requestAnimationFrame`, remove pointer/resize listeners, dispose geometries, materials, textures, framebuffers, and call `renderer.dispose()` / `gl.getExtension("WEBGL_lose_context")?.loseContext()` on unmount to prevent GPU memory leaks across route changes.

## Dynamic Import Only

Always lazy-load Three.js / R3F / WebGL shader modules (`import("./HeroCanvas")`) so initial HTML, typography, and above-the-fold CTAs paint immediately without waiting for heavy 3D bundles.
