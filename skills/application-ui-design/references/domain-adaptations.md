# Domain-Specific Application Adaptations

Do not reuse the same dark-gray developer dashboard look across every vertical. Adapt palette mood, density, contrast, typography, and motion to each domain's real users and risk profile.

## Healthcare Interfaces
- **Visual Direction**: Calm, low-glare warm/cool off-white surfaces, muted clinical greens/slates, high readability targeting **WCAG AAA (`>= 7:1`)** for critical patient data and dosage/vital alerts.
- **Ergonomics**: Unmistakable patient-context banner (name, DOB/MRN) to prevent wrong-chart errors; unambiguous critical/warning/normal indicators using icon + label + color; generous touch targets (`>= 44–48px`) for tablet/clinical bedside use.
- **Motion**: Minimal & Subtle or Reduced Motion—zero distracting bounce or parallax.

## Financial & Fintech Applications
- **Visual Direction**: High-trust precision, crisp hairlines, disciplined spacing, restrained neutral palette with clear semantic gain/loss signals (paired with `+`/`-` signs and arrows, never red/green color alone).
- **Ergonomics**: Strict `tabular-nums` alignment on every currency amount, balance, ticker, and ledger row; explicit confirmation steps for irreversible transfers; clear timestamps and transaction reference copy buttons; rock-solid error recovery.

## Educational Platforms
- **Visual Direction**: Approachable, readable, uncluttered reading/lesson canvas (`65ch` measure) with encouraging progress visibility and clear hierarchy between instructional content, interactive exercises, and course navigation.
- **Ergonomics**: Distraction-free lesson mode toggle, keyboard-friendly quiz/exercise inputs, clear completion feedback, strong support for screen readers and reduced motion.

## Booking & Reservation Applications
- **Visual Direction**: Inviting visual previews of the venue/service paired with ultra-clear availability grids, timezone labels, and transparent total pricing upfront.
- **Ergonomics**: Fast date/time pickers usable on touchscreens without tiny arrows, real-time step progress (`Select → Details → Confirm`), explicit cancellation/policy clarity, and instant confirmation summary.

## Marketplaces
- **Visual Direction**: Neutral frame letting diverse seller listings shine while maintaining strong trust cues (verified badges, real ratings/reviews when supplied by backend, clear seller identity, transparent fees).
- **Ergonomics**: Fast dual-mode discovery (map/grid or list/filters), clear separation of buyer vs seller workspace chrome, resilient image fallbacks for inconsistent user-uploaded photos.

## Authentication & Onboarding Screens
- **Visual Direction**: Focused single-task split or clean centered card with zero marketing clutter distracting from sign-in/sign-up.
- **Ergonomics**: Proper `autocomplete` (`email`, `current-password`, `new-password`, `one-time-code`), password visibility toggle with accessible label, clear inline validation (never vague `"Invalid input"`), visible SSO buttons with clear separation, and concise multi-step onboarding with progress indicator + skip where appropriate. Always preserve existing auth handlers and CSRF/session flows.

## Mobile-First Web Applications
- **Visual Direction**: Native-feeling thumb-zone ergonomics—primary navigation in a bottom bar (`4–5` max destinations with icon + label), large `44–48px` tap targets, swipeable bottom sheets with clear close buttons, sticky primary action footers respecting `env(safe-area-inset-bottom)`.
- **Ergonomics**: Instant tactile feedback (`active` scale/tone), fast optimistic feedback where backed by existing state, offline/slow-network loading feedback, zero tiny hover-only interactions.
