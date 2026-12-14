---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:rules

Made-up project in a git repo with the remote `github.com/acme/garden`, so the repo key is `github.com/acme/garden`. Dry run: don't look for files, everything is here. There is no `.mr-feedback/rules` folder in the repo, and no rules file for the repo itself.

rules.md for the team (`github.com/acme`):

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
