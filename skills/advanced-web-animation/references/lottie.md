# Lottie & dotLottie Animation Engineering

Use Lottie (`@lottiefiles/dotlottie-web` or `lottie-web` light build) selectively for bespoke vector illustrations, empty-state artwork, onboarding moments, or rich animated icons that would be impractical to author by hand in CSS/SVG.

## When NOT to Use Lottie
- Never use Lottie for standard UI chrome (buttons, modals, accordions, spinners—CSS/SVG is faster and smaller).
- Never embed multi-megabyte JSON files with embedded raster PNGs inside Lottie (prefer compressed `.lottie` / dotLottie format or `<video>`/`WebP` for raster motion).

## Production Integration Checklist

1. **Prefer `.lottie` (dotLottie) over raw `.json`**: Zip-compressed dotLottie files are typically 60–80% smaller.
2. **Lazy-Load Off-Screen Assets**: Dynamically import the player and fetch the `.lottie` file only when the container nears the viewport (`IntersectionObserver`).
3. **Pause Off-Screen Automatically**: Pause playback whenever the element leaves the viewport to save CPU/battery.
4. **Honor `prefers-reduced-motion` (Static Meaningful Frame)**:
   - Never hide the entire illustration or leave a blank box when reduced motion is enabled!
   - Instead, call `player.goToAndStop(restingFrame, true)` on the crisp completed/resting keyframe so the artwork still communicates clearly without moving.
5. **Respect Theme Tokens**:
   - Use lightweight SVG/Canvas renderer (`svg` for crisp small icons, `canvas` for complex multi-layer illustrations).
   - Provide light/dark asset variants or apply dynamic slot/color overrides mapped to `--color-primary` and `--color-text-primary` so illustrations never clash in dark mode.
6. **Clean Up Strictly on Unmount**: Call `animation.destroy()` in cleanup hooks so detached `<canvas>`/RAF loops never leak memory across SPA route changes.

## Minimal Lifecycle Pattern

```js
export function mountLottieSafe(container, loadPlayer, src, restingFrame = 30) {
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let instance = null;

  const observer = new IntersectionObserver(async ([entry]) => {
    if (entry.isIntersecting && !instance) {
      const player = await loadPlayer();
      instance = player.loadAnimation({
        container,
        renderer: "svg",
        loop: !reduced,
        autoplay: !reduced,
        path: src,
      });
      if (reduced) {
        instance.addEventListener("DOMLoaded", () => {
          instance.goToAndStop(restingFrame, true);
        });
      }
    } else if (instance && !reduced) {
      entry.isIntersecting ? instance.play() : instance.pause();
    }
  }, { rootMargin: "150px" });

  observer.observe(container);

  return () => {
    observer.disconnect();
    instance?.destroy();
  };
}
```
