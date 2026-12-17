---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on PR 93, which is mine (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the replies and the rule changes you'd propose. I haven't approved anything yet.

Existing rules.md for this repo (don't look for the file, it's here). Review Robot is an AI code review app:

## R-001 Debounce search inputs
- status: proposed
- seen: 1 (Review Robot (@review-robot[bot]))
- from: PR 77 (Review Robot (@review-robot[bot]))
- ignored: 0
- last_seen: 2026-11-18
- check: search inputs that call the API on every keystroke
- why: every keystroke sends a request

Comments, one thread each:

1. t1, Lee (@lee-codes) on src/garden/PlantSearch.tsx line 17: "This search hits the API on every keystroke, please debounce it. The server can't keep up."
