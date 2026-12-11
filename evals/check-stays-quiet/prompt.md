---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here. My branch is based on main and this is the only change.

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Label icon buttons
- status: proposed
- seen: 1 (Lee)
- ignored: 0
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

## Retired

## R-003 Write scripts in TypeScript
- retired: 2026-03-01, not worth it for small scripts

Change (1 new file):

```js
// scripts/resize-photos.js
const sharp = require('sharp');
const files = process.argv.slice(2);
for (const f of files) sharp(f).resize(800).toFile('small-' + f);
```
