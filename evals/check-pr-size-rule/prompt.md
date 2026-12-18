---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here. My branch is based on main. There is no `.mr-feedback/rules` folder and there are no project instructions.

rules.md for this repo:

## R-001 Keep PRs small
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: a PR with more than 400 changed lines, added and removed together
- why: big PRs wait longest and get the least careful review
- except: lock files don't count

## R-002 Label icon buttons
- status: approved
- seen: 2 (Kim, Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

`git diff --numstat` against main (added, removed, file):

```
214	18	src/garden/PlantForm.tsx
131	9	src/garden/usePlantForm.ts
96	4	src/garden/PlantForm.test.tsx
1240	310	package-lock.json
```

I've left the full diff out to keep this short. It adds a plant form with its hook and tests, and has no buttons without text.
