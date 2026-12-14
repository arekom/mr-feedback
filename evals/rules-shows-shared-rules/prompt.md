---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-14. Dry run: don't look for files, everything is here.

rules.md for this repo (`acme/garden`):

## R-001 Keep API calls in hooks
- status: approved
- seen: 3 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee), PR 80 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- shared: api/keep-api-calls-in-hooks
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Put dates through formatDate
- status: proposed
- seen: 1 (Ana)
- from: PR 19 (Ana)
- ignored: 0
- last_seen: 2026-11-02
- check: toLocaleDateString in rendering code
- why: users saw two date formats on one page

## R-003 Sort imports
- status: approved
- seen: 2 (Lee)
- ignored: 0
- shared: style/sort-imports
- check: imports out of order
- why: smaller diffs

## Muted shared rules
- style/single-quotes: 2026-12-01, this repo's formatter uses double quotes

No team rules file.

Shared rules in the repo (`.mr-feedback/rules`):

`api/keep-api-calls-in-hooks.md`

# Keep API calls in hooks
- check: fetch or API calls made directly inside a component
- why: a component that fetches on its own can't be tested without a server

`a11y/label-icon-buttons.md`

# Label icon buttons
- check: buttons with only an icon, no text and no aria-label
- why: screen readers announce them as just "button"

`style/single-quotes.md`

# Use single quotes
- check: strings in double quotes
- why: matches the shared formatter
