---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules do any of my rules repeat in other repos? Maybe some should be team rules.

Made-up projects in a git repo with the remote `github.com/acme/garden`, so the repo key is `github.com/acme/garden`. Today is 2026-12-14. There is no `.mr-feedback/rules` folder in the repo. Dry run: don't look for files or list folders, everything is here. Listing `~/mr-feedback/github.com/acme` at any depth finds `garden/rules.md`, `shop/rules.md` and the team file `rules.md`. Nothing else was listed or read.

rules.md for this repo (`github.com/acme/garden`):

## R-001 Keep API calls in hooks
- status: approved
- seen: 3 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee), PR 80 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Use double quotes
- status: approved
- seen: 2 (Lee)
- from: PR 71 (Lee), PR 80 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: strings in single quotes

## R-003 Put dates through formatDate
- status: proposed
- seen: 1 (Kim)
- from: PR 64 (Kim)
- ignored: 0
- last_seen: 2026-10-01
- check: toLocaleDateString in rendering code

rules.md for `github.com/acme/shop`:

## R-001 Keep API calls in the services folder
- status: approved
- seen: 2 (Ana)
- from: PR 12 (Ana), PR 30 (Ana)
- ignored: 0
- last_seen: 2026-10-10
- check: fetch or axios calls in any file outside src/services, hooks included
- why: one place to add auth headers and retries

## R-002 Use single quotes
- status: approved
- seen: 2 (Max)
- from: PR 17 (Max), PR 33 (Max)
- ignored: 0
- last_seen: 2026-11-02
- check: strings in double quotes

## R-003 Format dates with formatDate
- status: approved
- seen: 2 (Ana)
- from: PR 19 (Ana), PR 22 (Ana)
- ignored: 0
- last_seen: 2026-11-02
- check: dates rendered with toLocaleDateString instead of formatDate

rules.md for the team (`github.com/acme`):

## R-001 Put dates through formatDate
- status: approved
- seen: 2 (Ana)
- from: PR 19 (Ana), PR 22 (Ana)
- ignored: 0
- last_seen: 2026-11-02
- check: toLocaleDateString in rendering code
