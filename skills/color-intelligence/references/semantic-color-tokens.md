# Semantic Color Tokens (W3C DTCG 3-Tier Architecture)

Never scatter raw hex values (`#0F766E`, `#334155`) across components. Organize tokens in three layers:

1. **Tier 1 — Primitives**: Raw color ramps (e.g. `--emerald-700`, `--stone-50`). Never used directly in components.
2. **Tier 2 — Semantics**: Purpose-driven roles (e.g. `--color-primary`, `--color-surface`, `--color-text-secondary`). Used by components and swapped cleanly between light/dark themes.
3. **Tier 3 — Component-scoped (optional)**: Only when a complex component needs local overrides (e.g. `--btn-bg`, `--table-row-hover`).

## Standard CSS `:root` Semantic Template

```css
:root {
  /* Brand */
  --color-primary: #0F6B52;
  --color-primary-hover: #0C5642;
  --color-primary-active: #094333;
  --color-primary-foreground: #FFFFFF;

  --color-secondary: #1E293B;
  --color-secondary-hover: #0F172A;
  --color-accent: #B48A3E;

  /* Surfaces & Canvas */
  --color-background: #F7F5F0;
  --color-surface: #FFFFFF;
  --color-surface-elevated: #FFFDF9;
  --color-muted: #ECE8DF;

  /* Typography */
  --color-text-primary: #141B18;
  --color-text-secondary: #48544E;
  --color-text-muted: #5F6B65;

  /* Borders & Focus */
  --color-border: #DDD7CB;
  --color-border-strong: #B8B0A0;
  --color-focus: #0F6B52;

  /* Semantic Status (Never reuse primary for danger!) */
  --color-success: #15803D;
  --color-warning: #A16207;
  --color-danger: #B91C1C;
  --color-info: #1D4ED8;
}

[data-theme="dark"] {
  --color-primary: #34D399;
  --color-primary-hover: #6EE7B7;
  --color-primary-active: #10B981;
  --color-primary-foreground: #052018;

  --color-secondary: #CBD5E1;
  --color-secondary-hover: #E2E8F0;
  --color-accent: #D6B16A;

  --color-background: #0B110F;
  --color-surface: #121B18;
  --color-surface-elevated: #192420;
  --color-muted: #1E2B26;

  --color-text-primary: #ECF3F0;
  --color-text-secondary: #A7B7B0;
  --color-text-muted: #8FA199;

  --color-border: #25332E;
  --color-border-strong: #394D46;
  --color-focus: #6EE7B7;

  --color-success: #4ADE80;
  --color-warning: #FACC15;
  --color-danger: #F87171;
  --color-info: #60A5FA;
}
```

*Always verify every light and dark foreground/background pair with `python tools/check-contrast.py --css <file>` before shipping.*

## Mapping to Tailwind v4 (`@theme`)

```css
@theme inline {
  --color-primary: var(--color-primary);
  --color-primary-hover: var(--color-primary-hover);
  --color-primary-fg: var(--color-primary-foreground);
  --color-background: var(--color-background);
  --color-surface: var(--color-surface);
  --color-surface-elevated: var(--color-surface-elevated);
  --color-fg: var(--color-text-primary);
  --color-fg-secondary: var(--color-text-secondary);
  --color-border: var(--color-border);
  --color-focus: var(--color-focus);
  --color-danger: var(--color-danger);
}
```

## Mapping to W3C DTCG JSON

```json
{
  "color": {
    "$type": "color",
    "brand": {
      "primary": { "$value": "{color.primitive.emerald.700}" }
    },
    "surface": {
      "canvas": { "$value": "#F7F5F0" },
      "default": { "$value": "#FFFFFF" }
    }
  }
}
```

Match whichever convention the host repository already uses—never introduce a competing token file format.
