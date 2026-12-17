---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from PR 97, Ana's PR, already merged (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. There are no rules, history or voice yet.

What the host shows for PR 97. Leaf Reviewer is an AI code review app.

1. Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/garden/Beds.tsx line 12, 2026-12-13 09:00: "This component calls fetch directly; consider a hook."
   No replies.
2. Thread t2, Kim (@kim-dev) on src/garden/Beds.tsx line 12, 2026-12-13 09:40: "Please move this fetch into a hook, components that fetch can't be tested without a server."
   Reply from Ana (@ana-k): "Done."

Commits on PR 97, oldest first:
- 2026-12-12 18:00, Ana (@ana-k): "Add beds view"
- 2026-12-13 10:30, Ana (@ana-k): "Load beds through useBeds" (changes src/garden/Beds.tsx lines 8 to 16 and adds src/garden/useBeds.ts)
