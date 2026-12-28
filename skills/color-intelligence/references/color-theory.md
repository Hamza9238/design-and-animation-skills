# Color Theory for Production Interfaces

## Work in Perceptual Lightness (OKLCH / HSL Discipline)

Two colors with the same HSL lightness can have wildly different perceived brightness (pure yellow at `L:50%` looks blindingly bright; pure blue at `L:50%` looks dark). Prefer **OKLCH** mental models when designing scales:

- **L (Lightness)**: `0` (black) to `1` (white). Controls contrast and surface elevation.
- **C (Chroma)**: Color intensity. Keep UI neutrals near `0.005–0.02` chroma tinted slightly toward the brand hue so grays feel cohesive instead of dead sterile gray.
- **H (Hue)**: Angle `0°–360°` on the color wheel.

## Visual Weight: 60-30-10 & 5% Accent Restraint

Use these proportions to stop interfaces from looking loud or chaotic:

- **60–70% Canvas & Neutrals**: `background`, `surface`, subtle borders, readable text.
- **20–30% Secondary Structure**: `surface-elevated`, sidebar panels, subdued navigation, muted fills.
- **5–10% Brand Primary & Accent**: Primary CTA, active nav indicator, key chart highlight, focus ring.

On high-craft dark marketing sites and product UIs, keeping vivid accent pixels around **~5% of viewport area** creates immediate visual calm and makes the primary action impossible to miss.

## Surface Elevation Without Muddy Shadows

- **Light mode**: Base canvas slightly off-white (e.g., `#F8F7F4` warm or `#F7F9FC` cool); elevated cards crisp `#FFFFFF` with a subtle `1px` border (`8–12%` opacity dark).
- **Dark mode**: Base canvas deep charcoal-tinted (e.g., `#0B0F10` or `#0E1116`), **not** harsh `#000000` everywhere. Elevate cards by nudging lightness UP (`#13191B` → `#1B2326`) with delicate hairline borders (`6–14%` opacity white).

## Domain Color Temperature Guide (Starting Points Only)

Always prioritize explicit user preference over domain defaults.

| Domain | Typical Effective Character | Common Pitfall to Avoid |
| --- | --- | --- |
| Healthcare / Wellness | Calm desaturated greens, slate blues, warm off-whites | Alarming neon greens or clinical sterile pure-white fatigue |
| Fintech / Enterprise | Deep navy, charcoal, crisp slate, restrained emerald/amber signals | Playful candy gradients that undermine trust |
| Luxury / Fashion | Warm ivory, espresso, obsidian, champagne/muted gold accents | High-saturation primaries or thick glowing borders |
| Developer / AI Tools | Tinted slate/graphite or crisp editorial paper + one sharp signal hue | Automatic purple-to-cyan dark neon gradients |
| Ecommerce (Lifestyle) | Neutral backdrop so product photography owns the color | Heavy UI chrome competing with merchandise |
| Education / Consumer | Friendly warm neutrals, clear semantic accents, accessible saturation | Rainbow UIs with no clear focal hierarchy |

## Neutrals Should Echo the Brand

Never pair a warm terracotta primary with cold blue-gray `#E2E8F0` borders. Add a whisper of the brand's temperature (warm stone/greige for warm brands; slate/cool mist for cool brands; sage-charcoal for deep green brands).
