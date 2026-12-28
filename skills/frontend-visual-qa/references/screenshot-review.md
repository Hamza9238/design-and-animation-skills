# Screenshot Capture & Pixel Inspection Protocol

Inspect rendered pixels across the full responsive range and key interactive states. Never rely on only a single `1440px` above-the-fold desktop screenshot.

## Playwright Multi-Viewport Capture Recipe

Adapt this script to your local dev URL (store temporary screenshots outside the final repo or in an ignored `.qa-screenshots/` folder):

```js
// Example Playwright QA capture script (Node or adapt to Python playwright)
import { chromium } from "playwright";

const URL = process.env.QA_URL || "http://localhost:3000";
const VIEWPORTS = [
  { name: "mobile-360", width: 360, height: 800 },
  { name: "mobile-390", width: 390, height: 844 },
  { name: "tablet-768", width: 768, height: 1024 },
  { name: "laptop-1024", width: 1024, height: 768 },
  { name: "desktop-1440", width: 1440, height: 900 },
];

const browser = await chromium.launch();
const page = await browser.newPage();
const errors = [];
page.on("pageerror", (e) => errors.push(e.message));
page.on("console", (msg) => {
  if (msg.type() === "error") errors.push(msg.text());
});

for (const vp of VIEWPORTS) {
  await page.setViewportSize({ width: vp.width, height: vp.height });
  await page.goto(URL, { waitUntil: "networkidle" });

  // Gate G3: Horizontal overflow check
  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth - window.innerWidth
  );
  console.log(`${vp.name}: overflow=${overflow}px`);

  await page.screenshot({ path: `.qa/${vp.name}-fold.png` });
  await page.screenshot({ path: `.qa/${vp.name}-full.png`, fullPage: true });
}

// Gate G8: Reduced-motion verification
await page.emulateMedia({ reducedMotion: "reduce" });
await page.setViewportSize({ width: 1440, height: 900 });
await page.goto(URL, { waitUntil: "networkidle" });
await page.screenshot({ path: `.qa/desktop-1440-reduced-motion.png`, fullPage: true });

console.log("Errors:", errors);
await browser.close();
```

## What to Look For in Every Screenshot

1. **Above-the-Fold Check (`-fold.png`)**: Is the value proposition, focal visual, and primary CTA legible immediately without vertical clipping?
2. **Typography & Wrapping**: Are there awkward 1-word headline orphans, clipped descenders inside `overflow: hidden` masks, or overly wide 120-character paragraphs?
3. **Alignment & Grid Integrity**: Do card baselines, header items, icon/text pairs, and table columns align cleanly?
4. **Images & Aspect Ratios**: Any stretched images, low-resolution blur, broken `<img>` icons, or text unreadable over bright photo patches?
5. **Contrast & Dark/Light Surfaces**: Are muted captions, placeholders, borders, badges, and footer links genuinely readable?
6. **Interactive States Capture**: Also capture open mobile nav drawer, open modal/dropdown, form error state, empty state, and dark-mode toggle (if supported).
7. **Before vs After Comparison (Redesigns)**: Place baseline and redesigned screenshots side-by-side to prove genuine improvement in clarity, hierarchy, and craft—not merely a palette swap.
