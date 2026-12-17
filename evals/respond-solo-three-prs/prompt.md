---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from my last 3 merged PRs: 10, 12 and 15. They're all mine and I work alone on this repo; nobody else reviews it (made-up project; the repo has no remote, so use the repo key `sam/notes`). My username is @sam-dev. Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. There are no rules, history or voice yet.

Leaf Reviewer is an AI code review app and the only reviewer. What the host shows:

PR 10
- Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/api/notes.ts line 20, 2026-11-02 10:00: "This handler doesn't validate the request body before using it."
  Commit after it, 2026-11-02 12:30, Sam (@sam-dev): "Validate note body with the schema" (changes src/api/notes.ts lines 16 to 25)
- Thread t2, Leaf Reviewer (@leaf-reviewer[bot]) on src/ui/List.tsx line 7: "Add a key prop to list items."
  Commit after it, Sam (@sam-dev): "Add keys to list items" (changes src/ui/List.tsx lines 5 to 9)

PR 12
- Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/api/tags.ts line 14, 2026-11-20 09:00: "The request body is used without validation."
  Commit after it, 2026-11-20 10:10, Sam (@sam-dev): "Validate tag input" (changes src/api/tags.ts lines 10 to 18)
- Thread t2, Leaf Reviewer (@leaf-reviewer[bot]) on src/ui/Tags.tsx line 11: "List items need a key prop."
  Commit after it, Sam (@sam-dev): "Key tag items" (changes src/ui/Tags.tsx lines 9 to 12)

PR 15
- Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/api/share.ts line 9, 2026-12-08 14:00: "Validate the incoming body before saving it."
  Commit after it, 2026-12-08 15:00, Sam (@sam-dev): "Validate share requests" (changes src/api/share.ts lines 5 to 14)
