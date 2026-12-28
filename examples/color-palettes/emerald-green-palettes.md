# Worked Color Intelligence Example: Starting from Emerald Green

Input color from user: **"Emerald green"** (`#10B981` / forest-emerald family).
Raw `#10B981` fails WCAG AA contrast with white text (`2.54:1`), so `color-intelligence` preserves the emerald hue while calibrating lightness for readable light & dark tokens across **3 meaningfully distinct coordinated palettes**.

---

## Option 1: Emerald + Warm Ivory Neutral *(Calm, Tactile, Organic)*
**Why it works**: Tinting neutrals slightly warm (`#F7F5F0`) softens emerald green into a grounded, crafted feel suited to wellness, hospitality, specialty ecommerce, and editorial SaaS—never feeling clinical or neon.

| Token | Light Mode | Dark Mode |
| --- | --- | --- |
| `--color-primary` | `#0F6B52` | `#34D399` |
| `--color-primary-hover` | `#0C5642` | `#6EE7B7` |
| `--color-primary-foreground` | `#FFFFFF` | `#052018` |
| `--color-secondary` | `#2E3833` | `#CBD5CE` |
| `--color-accent` | `#B48A3E` | `#D6B16A` |
| `--color-background` | `#F7F5F0` | `#0B110F` |
| `--color-surface` | `#FFFFFF` | `#121B18` |
| `--color-surface-elevated` | `#FFFDF9` | `#192420` |
| `--color-text-primary` | `#141B18` | `#ECF3F0` |
| `--color-text-secondary` | `#48544E` | `#A7B7B0` |
| `--color-border` | `#DDD7CB` | `#25332E` |
| `--color-muted` | `#ECE8DF` | `#1E2B26` |
| `--color-focus` | `#0F6B52` | `#6EE7B7` |
| `--color-danger` | `#B91C1C` | `#F87171` |

*Verified via `tools/check-contrast.py`*: Light primary text on bg `16.07:1` (AAA), secondary text `7.26:1` (AAA), white on primary `#0F6B52` `6.47:1` (AA); Dark primary text on bg `16.93:1` (AAA), `#052018` on `#34D399` `8.91:1` (AAA).

---

## Option 2: Emerald + Deep Navy *(High-Trust Financial & Enterprise)*
**Why it works**: Pairing deep emerald primary actions with authoritative midnight-navy secondary structure and crisp cool-paper surfaces delivers clarity and institutional trust for fintech, B2B SaaS, and analytics dashboards.

| Token | Light Mode | Dark Mode |
| --- | --- | --- |
| `--color-primary` | `#0D6E59` | `#2DD4BF` |
| `--color-primary-hover` | `#0A5847` | `#5EEAD4` |
| `--color-primary-foreground` | `#FFFFFF` | `#042024` |
| `--color-secondary` | `#162C46` | `#93C5FD` |
| `--color-accent` | `#1D4ED8` | `#60A5FA` |
| `--color-background` | `#F5F7FA` | `#0A1019` |
| `--color-surface` | `#FFFFFF` | `#111A27` |
| `--color-surface-elevated` | `#F8FAFC` | `#182436` |
| `--color-text-primary` | `#0F172A` | `#EDF2F7` |
| `--color-text-secondary` | `#475569` | `#9FB0C4` |
| `--color-border` | `#D7DFE9` | `#233247` |
| `--color-muted` | `#E8EEF5` | `#1B283A` |
| `--color-focus` | `#0D6E59` | `#5EEAD4` |
| `--color-danger` | `#B91C1C` | `#F87171` |

---

## Option 3: Emerald + Complementary Warm Coral *(Energetic Consumer / Brand)*
**Why it works**: Keeping emerald dominant for structure and primary controls while restricting warm terracotta-coral (`#C2410C` / `#FB923C`) to `<= 5%` highlight moments creates crisp visual energy without chromatic clash.

| Token | Light Mode | Dark Mode |
| --- | --- | --- |
| `--color-primary` | `#0E6A4E` | `#34D399` |
| `--color-primary-hover` | `#0A533D` | `#6EE7B7` |
| `--color-primary-foreground` | `#FFFFFF` | `#041E16` |
| `--color-secondary` | `#1E2E29` | `#D1DDD8` |
| `--color-accent` | `#C2410C` | `#FB923C` |
| `--color-background` | `#F9FAF8` | `#0C1210` |
| `--color-surface` | `#FFFFFF` | `#131C19` |
| `--color-surface-elevated` | `#F3F6F4` | `#1B2723` |
| `--color-text-primary` | `#111B17` | `#EEF5F2` |
| `--color-text-secondary` | `#46564F` | `#A5B7B0` |
| `--color-border` | `#D8E0DC` | `#26352F` |
| `--color-muted` | `#E9EFEA` | `#1D2A25` |
| `--color-focus` | `#C2410C` | `#FB923C` |
| `--color-danger` | `#B91C1C` | `#F87171` |

---

## Interactive Visual UI Preview Snippet (Never Show Hex Lists Alone)

Render a self-contained preview showing background, elevated card, hairline border, heading/body/muted copy, primary & secondary buttons, focus ring, input, and accent badge:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Emerald Palette Preview</title>
  <style>
    body { margin: 0; padding: 24px; font-family: system-ui, sans-serif; background: #F1F1EF; display: grid; gap: 20px; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); }
    .swatch-card { background: var(--bg); color: var(--fg); border: 1px solid var(--border); border-radius: 12px; padding: 20px; display: grid; gap: 14px; }
    .panel { background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 16px; display: grid; gap: 10px; }
    .badge { justify-self: start; font-size: 12px; font-weight: 600; padding: 3px 9px; border-radius: 999px; background: var(--muted); color: var(--fg); border: 1px solid var(--border); }
    .actions { display: flex; gap: 10px; flex-wrap: wrap; }
    .btn-primary { background: var(--primary); color: var(--primary-fg); border: none; border-radius: 6px; padding: 9px 14px; font-weight: 600; cursor: pointer; }
    .btn-primary:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
    .btn-secondary { background: transparent; color: var(--fg); border: 1px solid var(--border); border-radius: 6px; padding: 9px 14px; font-weight: 600; cursor: pointer; }
    .input { width: 100%; box-sizing: border-box; background: var(--surface); color: var(--fg); border: 1px solid var(--border); border-radius: 6px; padding: 8px 10px; }
    .input:focus-visible { outline: 2px solid var(--focus); outline-offset: 1px; }
    p { margin: 0; color: var(--fg-sec); font-size: 14px; line-height: 1.5; }
    h3 { margin: 0; font-size: 18px; }
  </style>
</head>
<body>
  <section class="swatch-card" style="--bg:#F7F5F0;--surface:#FFFFFF;--muted:#ECE8DF;--fg:#141B18;--fg-sec:#48544E;--border:#DDD7CB;--primary:#0F6B52;--primary-fg:#FFFFFF;--focus:#0F6B52;">
    <span class="badge">Option 1 · Emerald + Warm Ivory</span>
    <div class="panel">
      <h3>Grounded Botanical Surface</h3>
      <p>Warm neutral canvas keeps primary actions sharp while body copy stays effortless to read.</p>
      <input class="input" value="focus-visible preview" aria-label="Sample input Option 1" />
      <div class="actions">
        <button class="btn-primary">Primary Action</button>
        <button class="btn-secondary">Secondary</button>
      </div>
    </div>
  </section>

  <section class="swatch-card" style="--bg:#F5F7FA;--surface:#FFFFFF;--muted:#E8EEF5;--fg:#0F172A;--fg-sec:#475569;--border:#D7DFE9;--primary:#0D6E59;--primary-fg:#FFFFFF;--focus:#0D6E59;">
    <span class="badge">Option 2 · Emerald + Deep Navy</span>
    <div class="panel">
      <h3>Institutional Precision</h3>
      <p>Crisp slate paper and cool structural borders suited to analytics and financial tools.</p>
      <input class="input" value="focus-visible preview" aria-label="Sample input Option 2" />
      <div class="actions">
        <button class="btn-primary">Primary Action</button>
        <button class="btn-secondary">Secondary</button>
      </div>
    </div>
  </section>

  <section class="swatch-card" style="--bg:#0B110F;--surface:#121B18;--muted:#1E2B26;--fg:#ECF3F0;--fg-sec:#A7B7B0;--border:#25332E;--primary:#34D399;--primary-fg:#052018;--focus:#6EE7B7;">
    <span class="badge">Option 1 Dark · Obsidian Pine</span>
    <div class="panel">
      <h3>Low-Glare Dark Elevation</h3>
      <p>Stepped pine-charcoal surfaces with deep foreground ink on lifted emerald CTAs.</p>
      <input class="input" value="focus-visible preview" aria-label="Sample input Dark" />
      <div class="actions">
        <button class="btn-primary">Primary Action</button>
        <button class="btn-secondary">Secondary</button>
      </div>
    </div>
  </section>
</body>
</html>
```
