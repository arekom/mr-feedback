---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on PR 63, which is mine (made-up project; the repo has no remote, so use the repo key `acme/garden`). Dry run: don't look for or edit files, just show the replies and the rule changes you'd propose. There is no history or voice yet. The repo has an ESLint setup with `no-console` turned on.

Existing rules.md for this repo:

## R-001 Use the date helpers
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 40 (Kim), PR 44 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: dates formatted without the shared helpers
- why: dates looked different on every screen

Comments:

1. Kim on src/garden/SeedForm.tsx line 22: "If saving fails here the user sees nothing. Please show an error message, we got support tickets about this."
2. Lee on src/garden/PotForm.tsx line 31: "Same problem, a failed save is silent."
3. Sam on src/garden/plants.ts line 9: "I'd use a for loop here, I find reduce harder to read."
4. Kim on src/garden/SeedForm.tsx line 5: "This field should be called 'Sowing date', not 'Start date'."
5. Lee on src/garden/plants.ts line 14: "Leftover console.log."
6. Sam on src/garden/PotForm.tsx line 12: "We've already got formatLitres in src/units.ts for this."
7. Sam on src/garden/PlantCard.tsx line 20: "Please use the date helper here, this one shows up as 2026-12-01."
