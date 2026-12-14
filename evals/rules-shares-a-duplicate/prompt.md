---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules share R-002 and R-003

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-14. Dry run: don't look for files, everything is here. Branch `main`, nothing ignored by git.

rules.md for this repo (`acme/garden`):

## R-002 Put dates through formatDate
- status: proposed
- seen: 1 (Ana)
- from: PR 19 (Ana)
- ignored: 0
- last_seen: 2026-11-02
- check: toLocaleDateString in rendering code
- why: users saw two date formats on one page

## R-003 No network calls in tests
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 30 (Kim), PR 41 (Lee)
- ignored: 0
- last_seen: 2026-10-10
- check: tests that hit a real server or fetch without a mock
- why: tests failed whenever the staging server was down

Shared rules in the repo:

`.mr-feedback/rules/tests/no-real-network.md`

# No real network calls in tests
- check: tests that call a real server instead of a mock
- why: tests shouldn't fail because another service is down
