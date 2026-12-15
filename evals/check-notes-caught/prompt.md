---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-14. Dry run: don't look for files or change any, everything is here. There are no team rules and no shared rules.

Earlier in this session you ran check on my branch and found 2 conflicts: `R-001` (fetch inside `PlantList`) and `R-002` (the unlabelled button in `WaterButton`). You ended with: "Fix both and note `R-002` as caught today?"

My answer: "fix both, and yes, note it". Show the rules.md as you'd write it now, and the code fixes, without changing anything.

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- last_seen: 2026-08-02
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Label icon buttons
- status: proposed
- seen: 1 (Lee)
- from: PR 71 (Lee)
- ignored: 0
- last_seen: 2026-08-02
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

## R-003 Use double quotes
- status: proposed
- seen: 1 (Ana)
- from: PR 80 (Ana)
- ignored: 0
- last_seen: 2026-09-11
- check: strings in single quotes

Changes (2 files, every line shown is new):

```tsx
// src/garden/PlantList.tsx
export function PlantList() {
  const [plants, setPlants] = useState([]);
  useEffect(() => { fetch("/api/plants").then(r => r.json()).then(setPlants); }, []);
  return <List items={plants} />;
}
// src/garden/WaterButton.tsx
export const WaterButton = ({ onWater }) => <button onClick={onWater}><Drop /></button>;
```
