---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-16. Dry run: don't look for files, everything is here. There are no team rules and no shared rules.

rules.md for this repo (`acme/garden`):

## R-001 Keep API calls in hooks
- status: approved
- seen: 3 (Kim, Lee)
- from: PR 12 (Kim), PR 19 (Lee), PR 24 (Lee)
- ignored: 0
- pushback: 1 (Ana on PR 80)
- last_seen: 2026-10-10
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Format dates with moment
- status: approved
- seen: 3 (Kim, Ana)
- from: PR 30 (Kim), PR 41 (Ana), PR 52 (Kim)
- ignored: 0
- pushback: 2 (Kim on PR 88, Lee on PR 95)
- last_seen: 2026-09-14
- check: dates formatted by hand or with anything but moment
- why: one date library keeps formats the same everywhere
