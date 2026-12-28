# Eval 04: Screenshot Color Extraction & Scope Selection (A / B / C)

- **Category**: `screenshot-to-ui` (Test 4)
- **Prompt Input**: *"[User uploads a website screenshot] I love the colors on this site. Use this color vibe for my developer documentation portal."*
- **Expected Skills Routed**: `frontend-design-orchestrator`, `screenshot-to-design-system`, `color-intelligence`, `website-design`, `premium-ui-design`

## Expected Behavior

1. Inspects the uploaded screenshot **locally** (using visual understanding and/or `python tools/extract-palette.py <image>`—never uploading the image to any external service and never forcing the user to type hex values manually).
2. Explicitly confirms scope **A / B / C** (defaulting to **Option A: Extract ONLY the color palette** since the user specifically asked for the colors):
   - **Does NOT copy** the reference screenshot's layout, branding, logo, typography, or marketing cards into the documentation portal.
3. Separates real UI chrome colors (canvas, elevated surfaces, primary/accent, borders) from decorative/photographic pixels.
4. Proposes **at least 3 coordinated palette variations** (e.g., *Grounded Reference Extraction*, *High-Contrast Documentation Reading*, *Dark-Mode Counterpart*) with exact HEX values, WCAG contrast ratios (`tools/check-contrast.py`), and a **visual UI preview**.
5. After user selection, applies the chosen semantic `:root` tokens consistently throughout an original documentation portal layout (left sidebar nav, `65ch` reading column, code blocks, right TOC).

## Objective Pass/Fail Gates
- [ ] Screenshot analyzed locally (zero external image uploads; `tools/extract-palette.py` works offline).
- [ ] Explicit A / B / C scope confirmation presented to user.
- [ ] Under Option A, resulting layout is 100% original to the documentation domain (zero copied marketing layout/branding).
- [ ] >= 3 coordinated palette options proposed with visual preview and passing WCAG 2.2 AA contrast.
- [ ] Chosen palette tokens applied consistently with zero stray hardcoded mismatched hex colors.
