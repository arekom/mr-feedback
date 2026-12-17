---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on PR 72, which is mine (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the replies and the rule changes you'd propose. I haven't approved anything yet.

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Keep API calls in hooks
- status: proposed
- seen: 1 (Kim)
- from: PR 64 (Kim)
- ignored: 0
- last_seen: 2026-11-12
- check: fetch calls inside a component
- why: components that fetch on their own can't be tested without a server

Comments, one thread each:

1. t1, Kim on src/garden/SeedList.tsx line 14: "Please move this fetch into a hook, like last time."
2. t2, Lee on src/garden/WaterButton.tsx line 6: "This button is just an icon. Screen readers can't tell what it does."
3. t3, Max on src/garden/EditButton.tsx line 9: "Same here, the pencil button needs a label."
