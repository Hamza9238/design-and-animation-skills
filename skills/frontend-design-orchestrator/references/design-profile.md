# Project Design Profile System (`.design/`)

Preserve approved visual decisions inside a lightweight `.design/` directory at the target project's root so every future page, modal, or component stays visually consistent without re-asking the same discovery questions.

## Directory Layout (Inside the User's Project)

```text
your-project/
└── .design/
    ├── profile.json   # Structured preferences (palette, typography, motion, style, approval metadata)
    ├── tokens.css     # Optional synced semantic CSS custom properties (:root + dark mode)
    └── notes.md       # Optional plain-English brand guardrails and do/don't notes
```

## Non-Negotiable Safety Rules

1. **Check Before Asking**: At the start of any task on an existing project, check for `.design/profile.json` (also reported automatically by `python tools/inspect-frontend.py --path .`).
2. **Reuse Automatically**: When `.design/profile.json` exists, inherit its approved visual direction, color tokens, typography pairing, animation style/intensity, and responsive strategy automatically—tell the user in one line: *"Using your saved `.design/profile.json` (Emerald + Warm Ivory, Apple-inspired Fluid Motion · subtle). Say 'change style' anytime to update it."*
3. **NEVER Overwrite Without Explicit Approval**:
   - If `.design/profile.json` (or an existing design system / token file) already exists, **NEVER** overwrite or replace it silently.
   - Ask explicitly before updating saved preferences or switching palettes/themes.
   - `python tools/design-profile.py save` enforces this safeguard mechanically—it refuses to overwrite an existing profile unless `--approve-overwrite` is explicitly passed after user approval.
4. **Strictly Frontend Config**: `.design/` stores frontend design preferences only—never store secrets, API keys, database URLs, or backend configuration inside `.design/`.

## Profile Schema (`profile.json`)

```json
{
  "schemaVersion": "1.0",
  "projectName": "Botanical Roasters",
  "projectType": "Ecommerce store",
  "audience": "Specialty coffee buyers on mobile and desktop",
  "visualDirection": "editorial",
  "palette": {
    "name": "Emerald + Warm Ivory",
    "mode": "light-with-dark-option",
    "tokens": {
      "--color-primary": "#0F6B52",
      "--color-primary-hover": "#0C5642",
      "--color-primary-foreground": "#FFFFFF",
      "--color-secondary": "#2E3833",
      "--color-accent": "#B48A3E",
      "--color-background": "#F7F5F0",
      "--color-surface": "#FFFFFF",
      "--color-surface-elevated": "#FFFDF9",
      "--color-text-primary": "#141B18",
      "--color-text-secondary": "#48544E",
      "--color-border": "#DDD7CB",
      "--color-focus": "#0F6B52",
      "--color-danger": "#B91C1C"
    }
  },
  "typography": {
    "display": "Instrument Serif",
    "body": "Plus Jakarta Sans",
    "mono": "IBM Plex Mono"
  },
  "animation": {
    "primaryStyle": "Apple-inspired Fluid Motion",
    "secondaryStyle": "Functional Micro-interactions",
    "intensity": "subtle",
    "respectReducedMotion": true
  },
  "responsive": {
    "priority": "mobile-first",
    "viewports": [360, 390, 768, 1024, 1440]
  },
  "frontendPreservation": {
    "enabled": true,
    "protectedPaths": ["src/app/api", "prisma", "middleware.ts", ".env"]
  },
  "approvedByUser": true
}
```

## Managing Profiles via `tools/design-profile.py`

```bash
# Inspect an existing .design/profile.json (safe read-only)
python tools/design-profile.py show --path .

# Initialize a new .design/profile.json and tokens.css (fails if one already exists!)
python tools/design-profile.py init --path . --name "My App" --direction minimal --primary "#0F6B52" --animation "Minimal & Subtle" --intensity subtle

# Update an existing profile ONLY after explicit user approval
python tools/design-profile.py init --path . --name "My App" --direction editorial --approve-overwrite

# Export synced .design/tokens.css from profile.json
python tools/design-profile.py export-css --path .
```

See a complete example profile in [examples/design-profiles/sample-profile.json](../../../examples/design-profiles/sample-profile.json).
