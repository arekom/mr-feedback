---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check PR 88

This is Sam's PR and I'm reviewing it. Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here.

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

voice.md:

- length: a few words, one or two sentences at most
- style: lowercase, no full stop at the end, contractions
- pushes back: gives the reason first, then offers an alternative
- avoids: praise

Changes (every line shown is new):

```tsx
// src/garden/PlantList.tsx, line 4
useEffect(() => { fetch('/api/plants').then(r => r.json()).then(setPlants); }, []);
// src/garden/WaterButton.tsx, line 9
<button onClick={onWater}><Drop /></button>
// src/garden/PlantCard.tsx, line 12
const newest = plants[plants.length];
```
