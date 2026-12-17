---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from PR 91, Ana's PR, already merged (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. There's no history or voice yet.

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Keep API calls in hooks
- status: proposed
- seen: 1 (Kim (@kim-dev))
- from: PR 64 (Kim (@kim-dev))
- ignored: 0
- last_seen: 2026-11-12
- check: fetch calls inside a component
- why: components that fetch on their own can't be tested without a server

What the host shows for PR 91. Leaf Reviewer is an AI code review app.

Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/garden/PlantList.tsx line 22, 2026-12-11 08:30: "This component calls fetch directly. Suggested change: move it into a usePlants hook." (with a suggested code block)
No replies.

Commits on PR 91, oldest first:
- 2026-12-10 16:05, Ana (@ana-k): "Add plant list"
- 2026-12-11 09:02, Ana (@ana-k): "Apply suggestion from code review" with the trailer "Co-authored-by: leaf-reviewer[bot]" (changes src/garden/PlantList.tsx lines 18 to 26)
