# SVG Animation Engineering

SVG animations are razor-sharp at any resolution, tiny in bundle size, themeable via CSS variables (`currentColor`, `var(--color-primary)`), and ideal for logos, micro-icons, workflow diagrams, and hand-drawn accents.

## 1. Stroke Draw-On (Normalized `pathLength="1"`)

Setting `pathLength="1"` directly on `<path>` eliminates manual `getTotalLength()` JavaScript measurements:

```html
<svg viewBox="0 0 120 40" fill="none" aria-hidden="true">
  <path
    class="brand-stroke"
    d="M8 30 C32 6, 68 6, 112 28"
    stroke="currentColor"
    stroke-width="2.5"
    stroke-linecap="round"
    pathLength="1"
  />
</svg>
```

```css
.brand-stroke {
  stroke-dasharray: 1;
  stroke-dashoffset: 1;
  animation: draw-stroke 700ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

@keyframes draw-stroke {
  to {
    stroke-dashoffset: 0;
  }
}

@media (prefers-reduced-motion: reduce) {
  .brand-stroke {
    animation: none;
    stroke-dashoffset: 0;
  }
}
```

## 2. Stateful Micro-Icon Transitions
- **Menu ↔ Close / Play ↔ Pause / Copy ↔ Checkmark**: Animate simple transforms (`rotate`, `scale`, `opacity`) or normalized stroke draw-ons (`160–220ms`) rather than loading a 60KB animation runtime for a 20px icon.
- **Consistent Stroke Weight**: Keep `stroke-width` uniform across icon families (`1.5px` or `1.75px`) and use `vector-effect="non-scaling-stroke"` when scaling vector containers.

## 3. Motion Along Path (`offset-path`)
Modern CSS supports hardware-accelerated path motion without JS loops—great for architecture/data-flow diagrams:

```css
.packet-dot {
  offset-path: path("M 10 40 C 80 10, 160 70, 240 40");
  animation: travel 2.4s cubic-bezier(0.45, 0, 0.55, 1) infinite;
}

@keyframes travel {
  from { offset-distance: 0%; }
  to { offset-distance: 100%; }
}
```

*Always pause or replace infinite diagram motion under `prefers-reduced-motion: reduce`, and pause off-screen loops using `IntersectionObserver`.*

## 4. Performance & Accessibility Guards
- **Avoid animating SVG `<filter>` (`feGaussianBlur`, `feTurbulence`) continuously** on large viewports—software rasterization tanks frame rate on mobile.
- Set `aria-hidden="true" focusable="false"` on decorative SVGs; provide `<title>` or `aria-label` on informative standalone icons/diagrams.
- Optimize exported SVGs (strip editor metadata, flatten redundant `<g>` transforms) before shipping.
