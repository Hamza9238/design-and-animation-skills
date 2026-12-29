# Troubleshooting Guide (Plain-English Fixes)

Quick answers to the most common questions and snags when using `premium-frontend-design-skills`—no deep frontend expertise required.

---

### 1. "The agent started asking too many design questions."
- **Fix**: Reply **`"Surprise me"`** or **`"Use defaults"`**. You can also delegate just one item (e.g., *"Use forest green, surprise me on everything else"*).
- If you want every future page in a project to skip setup questions automatically, save your approved preferences once using `.design/profile.json` (*"Save this to `.design/`"* or `python tools/design-profile.py init --path .`).

### 2. "The agent refused to overwrite `.design/profile.json` or my existing colors."
- **Why this happens**: By design, the system **never overwrites an existing design system or `.design/` profile without explicit approval**, protecting your project from accidental style resets.
- **Fix**: Confirm explicitly in chat (*"Yes, replace my saved `.design/` profile with this new palette"*), or when using the CLI pass `--approve-overwrite`:
  ```bash
  python tools/design-profile.py init --path . --direction minimal --approve-overwrite
  ```

### 3. "My animations aren't playing at all."
- **Most common cause**: Your computer or phone has **Reduce Motion** enabled in OS Accessibility settings (`prefers-reduced-motion: reduce`). Every skill in this repository respects that setting automatically to prevent motion sickness.
- **Fix**: If you want to preview animations, temporarily turn off *Reduce Motion* in OS settings (or toggle emulation in Chrome DevTools → Rendering → `prefers-reduced-motion: no-preference`).

### 4. "The agent said a feature is blocked by the backend."
- **Why this happens**: **Frontend Preservation Mode is ON by default**. If you ask for something that requires a new database column, new API endpoint, or server authentication change, the agent will refuse to modify backend code and explain the exact blocker instead.
- **Fix**: Either handle the backend change separately (using the blocker description the agent provided) or ask the agent to build the cleanest frontend experience using the data your backend already returns.

### 5. "Browser visual review / Playwright checks didn't run."
- **Why this happens**: Real-browser screenshot review requires Playwright or a browser automation tool and a runnable local dev server. By rule, the agent will **never pretend** it checked screenshots or 60fps performance if no browser ran.
- **Fix**: Start your local dev server (e.g., `npm run dev`), install Playwright if desired (`npx playwright install chromium`), and ask: *"Run `/polish` and inspect screenshots across mobile and desktop."*

### 6. "Python helper scripts report a missing package (`PIL`, `numpy`, or `yaml`)."
- `tools/check-contrast.py`, `tools/inspect-frontend.py`, and `tools/design-profile.py` require **zero extra packages** (Python 3.10+ standard library only).
- `tools/extract-palette.py` uses `pillow` and `numpy`; `tools/validate-project.py` uses `pyyaml`. Install them once:
  ```bash
  pip install pillow numpy pyyaml pytest
  ```

### 7. "`pytest` is not recognized on Windows PowerShell."
- **Fix**: Run pytest through Python directly—this works even when Python's `Scripts` folder is not on your Windows `PATH`:
  ```powershell
  python -m pytest -v
  ```

### 8. "I shared a screenshot for its colors, and I don't want the agent to copy the whole website layout."
- **Fix**: Say **"Colors only (Option A)"** when uploading or referencing your screenshot. Under Option A, the agent extracts and adapts only the color palette while designing a 100% original layout for your product.

### 9. "The agent suggested installing a second animation library."
- **Fix**: Tell the agent to check `package.json` with `python tools/inspect-frontend.py --path .` and stick to **Pure CSS** or whichever single animation library is already installed. Overlapping libraries hurt bundle size and cause conflicting transitions.
