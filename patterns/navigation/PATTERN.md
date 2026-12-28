# Pattern: Navigation Systems

Navigation must be instantly scannable, keyboard-accessible, visually quiet compared to page content, and intentionally restructured for mobile touch ergonomics.

## 1. Marketing Top Header
- **Anatomy**: Brand mark (left), `4–6` concise links (center or left-adjacent), single crisp primary CTA + optional login/theme toggle (right). Height `64px–72px`.
- **Sticky Behavior**: Subtle `1px` bottom border appearing only after scroll (`scrollY > 12px`); optional restrained frosted backdrop (`backdrop-filter: blur(12px)`) with solid `@media (prefers-reduced-transparency: reduce)` fallback.
- **Mobile (`< 768px` or `< 1024px`)**: Single-row bar (`56px–60px`) with logo + crisp `44×44px` menu toggle (`aria-expanded`, `aria-controls`). Drawer opens cleanly with generous vertical tap rows (`48px` height), Esc close, focus trap, and primary CTA pinned cleanly.

## 2. Application Collapsible Sidebar Shell
- **Desktop (`>= 1024px`)**: `240px–260px` sidebar collapsible to `64px` icon rail (with accessible tooltips on icon hover/focus). Group links under quiet uppercase labels (`11px`, `+0.08em` tracking); mark active item via `aria-current="page"` + tonal highlight + crisp left accent indicator.
- **Mobile / Tablet (`< 1024px`)**: Slide-over drawer triggered from compact sticky header, OR for **mobile-first web apps**, a clean bottom tab bar (`4–5` max destinations, icon + crisp `11px–12px` label, `env(safe-area-inset-bottom)` padding).

## 3. Command Palette (`Cmd/Ctrl + K`)
- Ideal for SaaS workspaces, dashboards, enterprise tools, and documentation sites.
- Modal dialog with instant search input, keyboard Up/Down arrow selection, `Enter` execute, `Esc` dismiss, grouped results (`Pages`, `Actions`, `Recent`), and visible keyboard shortcut badges.

## 4. Documentation & Contextual Navigation
- Left collapsible tree with active-section auto-expand, top breadcrumbs on nested routes, and sticky right `On this page` heading tracker (`IntersectionObserver` highlighting active heading without scroll jank).

## Mandatory Accessibility Checks
- Include a visually hidden-until-focused `"Skip to main content"` link as the very first focusable element.
- Wrap navigation in `<nav aria-label="Primary">` (distinct `aria-label` when multiple nav landmarks exist).
- Never hide core navigation behind hover-only dropdowns without click/keyboard `Enter`/`Space`/`Esc` support.
