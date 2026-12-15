---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check --review

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files or run anything, everything is here. My branch is based on main and these are all the changes.

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Label icon buttons
- status: approved
- seen: 2 (Lee, Sam)
- from: PR 64 (Lee), PR 80 (Sam)
- ignored: 0
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

Changes (2 files, every line shown is new):

```tsx
// src/garden/PlantList.tsx
export function PlantList() {
  const [plants, setPlants] = useState([]);
  useEffect(() => { fetch('/api/plants').then(r => r.json()).then(setPlants); }, []);
  const newest = plants[plants.length];
  return <List items={plants} first={newest} />;
}
// src/garden/WaterButton.tsx
export const WaterButton = ({ onWater }) => <button onClick={onWater}><Drop /></button>;
```

Pretend the code review already ran on these same changes and returned exactly these findings:

1. `src/garden/PlantList.tsx:4`, important: `plants[plants.length]` is always undefined, so the newest plant is never shown. Fix: use `plants[plants.length - 1]`.
2. `src/garden/WaterButton.tsx:2`, nit: the icon-only button has no accessible name, so screen readers announce just "button". Fix: add an aria-label.
