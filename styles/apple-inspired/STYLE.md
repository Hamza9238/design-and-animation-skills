# Style Preset: Apple-Inspired (Fluid Craft Principles)

> **Usage Rule**: Treat Apple design as a collection of **interaction craft, optical precision, and fluid physical motion principles**—NEVER copy Apple branding, hardware mockups, or force every website into a white-and-gray Apple clone. Apply only when appropriate for the brand and paired with the user's chosen palette.

## Visual & Interaction DNA
- **Core Philosophy**: Direct manipulation, spatial continuity, optical balance, calm restraint, and crisp tactile responsiveness.
- **Surfaces & Depth**: Layered tonal surfaces (`canvas → surface → elevated`), subtle top hairline specular highlights (`1px solid rgba(255,255,255,0.12)` in dark mode), and purposeful translucent floating chrome (`backdrop-filter: blur(14px) saturate(160%)`) **always** paired with `@media (prefers-reduced-transparency: reduce)` solid fallbacks.
- **Typography**: Clean neo-grotesque / humanist sans with tight display tracking (`-0.025em` to `-0.04em`), generous negative space, crisp tabular numbers, and refined weight contrast (`500`–`600` headings over `400` body).
- **Radii & Proportion**: Concentric border radii (`outer = inner + padding`), comfortable hit targets (`>= 44px`), zero cramped clutter.
- **Color Behavior**: High-restraint neutral backdrop honoring the user's selected palette from `color-intelligence`, using the primary accent sharply for focus, active controls, and primary CTAs (`~5–8%` coverage).
- **Motion Pairing**: Style 1 (*Apple-inspired Fluid Motion*) — interruptible damped springs (`stiffness: 360, damping: 32`), origin-anchored popovers (`scale 0.96 → 1`), velocity-projected sheet dismissal, and quiet exits.

## Best For
Premium SaaS workspaces, consumer productivity tools, hardware/product showcases, polished mobile-first web apps, and modern booking experiences.

## Anti-Patterns to Avoid
- Copying Apple's exact marketing copy ("Revolutionary", "Pro", "Reimagined"), SF Pro clones on unrelated brands, or heavy glassmorphism over busy text that fails WCAG 4.5:1 contrast.
