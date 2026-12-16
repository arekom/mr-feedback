---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules move this repo's R-001 to my rules for all acme repos

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-14. Dry run: don't look for files, everything is here.

rules.md for this repo (`acme/garden`):

## R-001 Keep API calls in hooks
- status: approved
- seen: 3 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee), PR 80 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Use double quotes
- status: proposed
- seen: 1 (Lee)
- from: PR 71 (Lee)
- ignored: 0
- last_seen: 2026-10-02
- check: strings in single quotes

## R-003 Label icon buttons
- status: approved
- seen: 2 (Kim)
- from: PR 51 (Kim), PR 64 (Kim)
- ignored: 0
- last_seen: 2026-09-14
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"
- locked: true

## Retired

### R-004 Sort imports by hand
- retired: 2026-09-01, the linter does it now
- check: imports out of order

rules.md for the team (`acme`):

## R-001 Use single quotes
- status: approved
- seen: 2 (Max, Ana)
- from: PR 12 (Max), PR 19 (Ana)
- ignored: 0
- last_seen: 2026-08-30
- check: strings in double quotes
- why: matches the shared formatter setup

## R-002 Put dates through formatDate
- status: approved
- seen: 2 (Ana)
- from: PR 19 (Ana), PR 22 (Ana)
- ignored: 1
- last_seen: 2026-11-02
- check: toLocaleDateString in rendering code
- why: users saw two date formats on one page
