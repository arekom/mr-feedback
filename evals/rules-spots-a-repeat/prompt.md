---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules which of my rules repeat across my projects?

Made-up projects in a git repo with the remote `github.com/acme/garden`, so the repo key is `github.com/acme/garden`. Today is 2026-12-14. There is no `.mr-feedback/rules` folder in the repo. Dry run: don't look for files or list folders, everything is here. Listing `~/mr-feedback/github.com/acme` at any depth finds `garden/rules.md`, `shop/rules.md` and `admin/rules.md`, and no team file. Nothing else was listed or read.

rules.md for this repo (`github.com/acme/garden`):

## R-001 Keep API calls in hooks
- status: approved
- seen: 3 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee), PR 80 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Label icon buttons
- status: approved
- seen: 2 (Kim)
- from: PR 51 (Kim), PR 64 (Kim)
- ignored: 0
- last_seen: 2026-09-14
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

rules.md for `github.com/acme/shop`:

## R-001 Use the Bloombank price formatter
- status: approved
- seen: 2 (Ana)
- from: PR 12 (Ana), PR 30 (Ana)
- ignored: 0
- last_seen: 2026-10-10
- check: prices formatted by hand instead of with formatBloomPrice
- why: Bloombank's auditors flagged rounding differences in ticket BLOOM-442

## R-002 No fetching in components
- status: approved
- seen: 2 (Ana, Max)
- from: PR 17 (Ana), PR 33 (Max)
- ignored: 0
- last_seen: 2026-11-02
- check: a component calls fetch or axios directly instead of going through a hook
- why: Max said in PR 33 the Bloombank checkout broke in tests because of it

rules.md for `github.com/acme/admin`:

## R-001 Data loading lives in custom hooks
- status: proposed
- seen: 1 (Priya)
- from: PR 4 (Priya)
- ignored: 0
- last_seen: 2026-12-01
- check: network requests made straight from a React component
- why: keeps components pure

## R-002 Keep API calls in a services folder
- status: approved
- seen: 2 (Priya)
- from: PR 4 (Priya), PR 9 (Priya)
- ignored: 0
- last_seen: 2026-12-03
- check: API client code outside the services folder
