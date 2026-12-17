---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-14. Dry run: don't look for files, everything is here. There are no team rules and no shared rules.

rules.md for this repo (`acme/garden`):

## R-001 Wrap dates in a time element
- status: proposed
- seen: 1 (Ana (@ana-k))
- from: PR 33 (Ana (@ana-k), https://git.example.com/acme/garden/pull/33#comment-401)
- ignored: 0
- last_seen: 2026-06-03
- check: dates rendered as plain text
- why: lets screen readers and search engines read the date

## R-002 Use double quotes
- status: proposed
- seen: 1 (Lee)
- from: PR 71 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: strings in single quotes

## R-003 Keep API calls in hooks
- status: approved
- seen: 3 (Kim, Lee)
- from: PR 12 (Kim), PR 19 (Lee), PR 24 (Lee)
- ignored: 0
- last_seen: 2026-04-10
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-004 Name test files after the component
- status: proposed
- seen: 1 (Kim)
- from: PR 15 (Kim)
- ignored: 0
- last_seen: 2026-05-08
- check: test files whose name doesn't match the component they test
- why: makes the test easy to find
- locked: true

## R-005 Prefer named exports
- status: proposed
- seen: 1 (Lee)
- from: PR 20 (Lee)
- ignored: 0
- last_seen: 2026-04-22
- last_caught: 2026-12-01
- check: default exports in src

## R-006 Sort plants by name
- status: proposed
- seen: 2 (Kim (@kim-dev))
- from: PR 9 (Kim (@kim-dev)), PR 14 (Kim (@kim-dev))
- ignored: 0
- last_seen: 2026-07-01
- check: plant lists rendered in the order the API returns
- why: people look plants up by name
