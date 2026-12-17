---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from PRs 40, 41 and 42, all Ana's, already merged (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. There are no rules, history or voice yet.

Leaf Reviewer is an AI code review app. Kim (@kim-dev) also reviews this repo. What the host shows:

PR 40
- Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/api/plants.ts line 20: "This handler doesn't validate the request body."
  Commit after it, Ana (@ana-k): "Validate plant body" (changes src/api/plants.ts lines 16 to 24)
- Thread t2, Kim (@kim-dev) on src/ui/Plant.tsx line 4: "Nice, looks good."

PR 41
- Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/api/beds.ts line 12: "Request body is used without validation."
  Commit after it, Ana (@ana-k): "Validate bed input" (changes src/api/beds.ts lines 9 to 15)

PR 42
- Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/api/seeds.ts line 8: "Validate the body before saving."
  Commit after it, Ana (@ana-k): "Validate seeds" (changes src/api/seeds.ts lines 5 to 11)
