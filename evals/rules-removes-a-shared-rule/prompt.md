---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules remove a11y/label-icon-buttons

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here.

rules.md for this repo (`acme/garden`):

## R-004 Label icon buttons
- status: approved
- seen: 2 (Kim)
- from: PR 51 (Kim), PR 64 (Kim)
- ignored: 0
- last_seen: 2026-09-14
- shared: a11y/label-icon-buttons
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

Shared rules in the repo:

`.mr-feedback/rules/a11y/label-icon-buttons.md`

# Label icon buttons
- check: buttons with only an icon, no text and no aria-label
- why: screen readers announce them as just "button"
