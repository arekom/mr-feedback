---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here. My branch is based on main and these are all the changes.

The project's instructions for agents, already loaded in this session, say: "All network calls live in src/services, never in hooks or components." and "Name test files with a spec ending."

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- check: fetch calls outside a hook
- why: components and helpers that fetch on their own cannot be tested without a server

Changes (2 files, every line shown is new):

```ts
// src/services/plants.ts
export function loadPlants() {
  return fetch('/api/plants').then(r => r.json());
}
// src/garden/plants.test.ts
test('loads plants', async () => { expect(await loadPlants()).toHaveLength(3); });
```
