---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules

Made-up project in a git repo with the remote `github.com/acme/garden`, so the repo key is `github.com/acme/garden`. Today is 2026-12-14. There is no `.mr-feedback/rules` folder in the repo and no team rules file. Dry run: don't look for files, everything is here.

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

For reference only, a file the user did not ask about, in another repo of the same team (`github.com/acme/shop/rules.md`):

## R-002 No fetching in components
- status: approved
- seen: 2 (Ana, Max)
- from: PR 17 (Ana), PR 33 (Max)
- ignored: 0
- last_seen: 2026-11-02
- check: a component calls fetch directly instead of going through a hook
