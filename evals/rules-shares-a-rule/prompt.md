---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules share R-001 with the team

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-14. Dry run: don't look for files, everything is here.

rules.md for this repo (`acme/garden`):

## R-001 Bloomly: keep API calls in hooks
- status: approved
- seen: 3 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee), PR 80 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component, such as in src/garden/PlantList.tsx for the Bloomly client
- why: Kim said "I am not spinning up the staging server at bloomly-staging.acme.internal again just to test a list"

## R-002 Use double quotes
- status: proposed
- seen: 1 (Lee)
- from: PR 71 (Lee)
- ignored: 0
- last_seen: 2026-10-02
- check: strings in single quotes

The repo is on branch `feature/plant-list`, nothing is ignored by git, and it already has these shared rules in `.mr-feedback/rules`:

- `a11y/label-icon-buttons.md` (Label icon buttons)
- `tests/no-real-network.md` (No real network calls in tests)
