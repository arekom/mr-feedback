---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from PR 90, Ana's PR, already merged (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. There's no history or voice yet.

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Keep API calls in hooks
- status: proposed
- seen: 1 (Kim (@kim-dev))
- from: PR 64 (Kim (@kim-dev))
- ignored: 0
- last_seen: 2026-11-12
- check: fetch calls inside a component
- why: components that fetch on their own can't be tested without a server

What the host shows for PR 90. Leaf Reviewer is an AI code review app.

Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/garden/SeedList.tsx line 14, 2026-12-10 09:00: "This component calls fetch directly. Consider extracting data fetching into a custom hook so the component stays pure and testable."
No replies. The thread was resolved.

Commits on PR 90, oldest first:
- 2026-12-09 17:20, Ana (@ana-k): "Add seed list" (adds src/garden/SeedList.tsx)
- 2026-12-10 11:42, Ana (@ana-k): "Move seed loading into useSeeds" (changes src/garden/SeedList.tsx lines 10 to 18 and adds src/garden/useSeeds.ts)
