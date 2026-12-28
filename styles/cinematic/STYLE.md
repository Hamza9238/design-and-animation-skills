# Style Preset: Cinematic (Atmospheric Storytelling Stage)

## Visual & Interaction DNA
- **Core Philosophy**: Direct the visitor's eye like a film sequence—controlled lighting, deliberate chapter pacing, bold framing, and focused contrast between quiet dark/deep stages and high-clarity product reveals.
- **Surfaces & Lighting**: Deep tinted charcoal, obsidian, or midnight canvases (anchored to the user's chosen palette—never blindly purple) with sculpted, low-noise radial lighting positioned **purposefully** behind the focal subject, plus razor-fine `6–14%` white hairline borders and subtle top-edge sheen.
- **Typography**: Commanding display scale (`clamp(2.5rem, 5vw, 5.25rem)`), tight tracking (`-0.035em`), split-weight contrast (dimmed lead clause + bright crisp primary statement) so headlines read with theatrical focus.
- **Layout Rhythm**: Full-viewport opening stage → quiet proof strip → choreographed product chapters → high-clarity comparison/pricing → decisive closing frame.
- **Motion Pairing**: Style 2 (*Cinematic Scroll Storytelling*) + Style 7 (*Functional Micro-interactions*) — scrubbed reveals, selective desktop-only pinned chapters (`gsap.matchMedia()`), gentle parallax, and fast crisp UI states. Automatically simplifies to clean stacked vertical chapters on `< 1024px` mobile and `prefers-reduced-motion: reduce`.

## Best For
Product launch sites, creative agencies, flagship hardware/software announcements, interactive portfolios, and high-impact marketing sites.

## Anti-Patterns to Avoid
- Turning unreadable low-contrast gray text (`#444` on `#111`) into "moody aesthetics"—every body text pair must pass `>= 4.5:1`.
- Trapping visitors in long, sluggish scroll-hijacked sections or blinding neon blurs behind every card.
