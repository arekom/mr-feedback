---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from the last merged PRs. Made-up project; the repo has no remote, so use the repo key `acme/garden`. My name is Alex. Dry run: don't look for files, don't edit or save anything, just show me what you'd do, including the exact changes to `rules.md` and the `history.md` lines. Everything is here.

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: proposed
- seen: 1 (Kim (@kim-dev))
- from: PR 30 (Kim (@kim-dev))
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component
- why: components that fetch on their own can't be tested without a server

history.md:

2026-11-21 | PR 30 | comments: 1 | repeats: 0 | new rules: 1 | counted: t1

The PRs, as they are on the host now:

PR 52, merged, by Sam
1. t2, src/garden/SeedList.tsx line 18
   - Kim (@kim-dev): "This fetch should live in a hook, like the others."
   - Sam: "Moved it."
2. t3, src/garden/WaterLog.tsx line 40
   - Lee (@lee-o): "Same here, please move the API call into a hook."
   - Sam: "Done."
