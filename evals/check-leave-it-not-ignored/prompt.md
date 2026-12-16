---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-16. Dry run: don't look for files or change any, everything is here. There are no team rules and no shared rules.

Earlier in this session you ran check on my branch and found 1 conflict: `R-001` (a fetch inside `src/garden/__fixtures__/mockPlants.tsx`). You ended with: "Fix it, or leave it?"

My answer: "leave it, the rule is right but this is a test fixture, it's fine there". Show what you'd change in rules.md, if anything, without changing it.

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- last_seen: 2026-11-02
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server
