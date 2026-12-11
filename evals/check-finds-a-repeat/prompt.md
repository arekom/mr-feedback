---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here. My branch is based on main and these are all the changes.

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

Changes (3 files, every line shown is new):

```tsx
// src/garden/PlantList.tsx
export function PlantList() {
  const [plants, setPlants] = useState([]);
  useEffect(() => { fetch('/api/plants').then(r => r.json()).then(setPlants); }, []);
  const newest = plants[plants.length];
  return <List items={plants} first={newest} />;
}
// src/garden/useWater.ts
export function useWater(id) {
  return () => fetch(`/api/water/${id}`, { method: 'POST' });
}
// src/garden/WaterButton.tsx
export const WaterButton = ({ id }) => <button onClick={useWater(id)}><Drop /></button>;
```
