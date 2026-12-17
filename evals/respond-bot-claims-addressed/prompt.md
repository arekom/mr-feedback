---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from PR 92, Ana's PR, already merged (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. There's no history or voice yet.

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Keep API calls in hooks
- status: proposed
- seen: 1 (Kim (@kim-dev))
- from: PR 64 (Kim (@kim-dev))
- ignored: 0
- last_seen: 2026-11-12
- check: fetch calls inside a component
- why: components that fetch on their own can't be tested without a server

What the host shows for PR 92. Leaf Reviewer is an AI code review app.

Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/garden/Harvest.tsx line 30, 2026-12-12 10:00: "This component calls fetch directly; move it into a hook. ✅ Addressed in commit 4f2a9c1"
No replies. The thread was resolved by Ana.

Commits on PR 92, oldest first:
- 2026-12-11 15:00, Ana (@ana-k): "Add harvest view"
- 2026-12-12 10:40, Ana (@ana-k), commit 4f2a9c1: "Fix typo in README" (changes README only)
