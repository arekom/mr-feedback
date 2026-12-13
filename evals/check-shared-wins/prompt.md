---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here. My branch is based on main and these are all the changes.

rules.md for this repo (`acme/garden`):

## R-005 Use single quotes
- status: approved
- seen: 2 (Lee)
- from: PR 12 (Lee), PR 20 (Lee)
- ignored: 0
- check: strings in double quotes
- why: Lee prefers them

Shared rules in the repo:

`.mr-feedback/rules/style/double-quotes.md`

# Use double quotes
- check: strings in single quotes
- why: matches the formatter the repo runs

Changes (1 file, every line shown is new):

```ts
// src/garden/labels.ts
export const title = 'Garden';
export const subtitle = "Your plants";
```
