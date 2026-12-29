# Example Project Design Profiles (`.design/`)

A `.design/` folder inside your project remembers your approved visual decisions (colors, fonts, visual direction, animation feel, and responsive priority) so every future page or component automatically matches without repeating discovery questions.

## Sample Profile

Inspect [sample-profile.json](sample-profile.json) for a complete, ready-to-adapt `.design/profile.json` example.

## Safe CLI Usage (`tools/design-profile.py`)

```bash
# View an existing project's design profile
python tools/design-profile.py show --path .

# Save a new profile + synced .design/tokens.css
python tools/design-profile.py init --path . \
  --name "Botanical Roasters" \
  --direction editorial \
  --primary "#0F6B52" \
  --animation "Apple-inspired Fluid Motion" \
  --intensity subtle

# Overwrite protection: running init again WITHOUT --approve-overwrite safely refuses (exit code 2)
# Only pass --approve-overwrite after explicit user confirmation:
python tools/design-profile.py init --path . --name "Botanical Roasters" --direction minimal --approve-overwrite
```

See the full specification in [skills/frontend-design-orchestrator/references/design-profile.md](../../skills/frontend-design-orchestrator/references/design-profile.md).
