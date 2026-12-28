# Style Preset: Immersive (Strictly Opt-In — WebGL, 3D & Interactive Fluid)

> **STRICT OPT-IN GATE**: **NEVER** use WebGL canvases, 3D scenes, or fluid simulations as a default. Activate **ONLY** when the user explicitly requests **Style 6 (3D & Immersive)**, interactive WebGL/fluid backgrounds, or a spatial hero experience—and always ship full mobile, low-power, and reduced-motion fallbacks.
>
> Incorporates architectural patterns inspired by [tkabalin/WebGL-Fluid-Background](https://github.com/tkabalin/WebGL-Fluid-Background) (MIT License; see `SOURCES.md`) and Three.js / React Three Fiber best practices.

## Visual & Interaction DNA
- **Core Philosophy**: Transform the hero or showcase viewport into a tactile, pointer-responsive atmospheric canvas where depth, lighting, and fluid/3D motion amplify the brand story without burying legibility or tanking frame rates.
- **Canvas Layering**:
  - Dedicated background layer (`position: absolute` or pinned `100svh` hero stage, `z-index: 0`) paired with a calibrated directional contrast scrim (`z-index: 1`) and razor-sharp foreground typography + interactive controls (`z-index: 2`).
  - Document scrolling, link clicking, and text selection must remain 100% native and unobstructed.
- **Color Harmony**: Pass the user's selected palette (`color-intelligence`) directly into shader uniforms / fluid splat colors / Three.js scene lighting so the 3D/fluid atmosphere belongs unmistakably to the brand.
- **Motion Pairing**: Style 6 (*3D & Immersive*) for the flagship stage + Style 1 (*Apple-inspired*) or Style 5 (*Minimal & Subtle*) for surrounding UI chrome so secondary pages and forms stay calm and fast.

## Mandatory Performance & Fallback Contract (Non-Negotiable)
Follow every rule in [skills/advanced-web-animation/references/webgl.md](../../skills/advanced-web-animation/references/webgl.md) and [skills/animation-performance/SKILL.md](../../skills/animation-performance/SKILL.md):

1. **Dynamic import only** (zero impact on initial HTML/CSS text paint).
2. **Cap DPR** (`Math.min(devicePixelRatio, 1.75)`) and scale shader simulation buffers conservatively on mobile.
3. **Pause automatically** via `IntersectionObserver` (when off-screen) and `visibilitychange` (when tab hidden).
4. **`prefers-reduced-motion: reduce`**: Skip WebGL initialization entirely and display a cohesive static CSS gradient or curated high-res still image.
5. **Graceful fallback** for unsupported WebGL, `webglcontextlost`, `saveData: true`, or low-end mobile devices.
6. **Complete GPU resource disposal** on component unmount.

## Best For
Creative agencies, interactive portfolios, music/art festivals, flagship hardware/gaming launches, and spatial product demos (when explicitly requested).
