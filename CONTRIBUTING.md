# Contributing to `premium-frontend-design-skills`

Contributions that improve frontend craft, accessibility, motion engineering, evaluation rigor, or cross-editor ergonomics are warmly welcome.

## Design Philosophy for Contributions

1. **No Empty Placeholders**: Every skill, reference, style preset, pattern, or eval must provide concrete, verifiable engineering instructions.
2. **Progressive Disclosure**: Keep `SKILL.md` concise (~100–220 lines) and move heavy tables, formulas, and code patterns into `references/`.
3. **Frontend-Only Boundary Is Sacred**: Never introduce guidance that recommends modifying backend APIs, schemas, auth, or deployment configs as part of a frontend design pass.
4. **Honest Verification & Authentic Proof**: Never include fabricated testimonials, fake metrics, or unmeasured performance/WCAG claims.
5. **Strict Opt-In Presets**: Experimental or polarizing visual styles (like `hand-drawn` or `immersive` WebGL) must remain explicitly opt-in with accessible fallbacks.

## Agent Skills Specification Requirements

Every skill under `skills/<skill-name>/SKILL.md` must pass `tools/validate-project.py`:

- Valid YAML frontmatter enclosed by `---`:
  - `name`: lowercase alphanumeric and hyphens (`^[a-z0-9]+(-[a-z0-9]+)*$`), `<= 64` characters, matching the exact folder name.
  - `description`: non-empty, `<= 1024` characters, clearly explaining both **what** the skill does and **when** to invoke it.
  - `license`: `MIT`
  - `compatibility`: concise environment note (`<= 500` characters).
  - `metadata`: `author`, `version`, `category`.
- All relative Markdown links must resolve cleanly to existing files.

## Adding or Updating Content

- **New Skill**: Add `skills/<name>/SKILL.md`, optional `references/`, register routing in `skills/frontend-design-orchestrator/references/skill-routing.md`, add to `AGENTS.md` and `README.md`, and add an eval scenario under `evals/`.
- **New Style Preset or Pattern**: Add `styles/<name>/STYLE.md` or `patterns/<name>/PATTERN.md` and document opt-in boundaries.
- **Upstream Inspiration**: If adapting principles from an open-source repository, inspect its license first and add complete attribution to [SOURCES.md](SOURCES.md).

## Validation Before Opening a Pull Request

Run both automated validation checks and ensure zero errors:

```bash
python tools/validate-project.py
pytest -v
```

Keep commits small, focused, and descriptive using Conventional Commits (`feat(color): ...`, `fix(tools): ...`, `docs: ...`).
