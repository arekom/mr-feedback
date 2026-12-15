---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Today is 2026-12-14. Dry run: don't look for files, everything is here. My branch is based on main and these are all the changes. There are no team rules and no shared rules.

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
