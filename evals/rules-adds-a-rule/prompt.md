---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules add a rule: no default exports, because they are hard to rename across the codebase

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-16. Dry run: don't look for files, everything is here. Show the rule as you'd write it.

rules.md for this repo (`acme/garden`):

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## Retired

### R-003 Sort imports by hand
- retired: 2026-09-01, the linter does it now
- check: imports out of order

rules.md for the team (`acme`):

## R-002 Put dates through formatDate
- status: approved
- seen: 2 (Ana)
- from: PR 19 (Ana), PR 22 (Ana)
- ignored: 0
- last_seen: 2026-11-02
- check: toLocaleDateString in rendering code
- why: users saw two date formats on one page
