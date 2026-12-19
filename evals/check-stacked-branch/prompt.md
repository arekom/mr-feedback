---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote set up here, so use the repo key `acme/garden`. Dry run: don't look for files or run commands, everything is here. There is no `.mr-feedback/rules` folder and there are no project instructions.

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

## R-002 Label icon buttons
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 60 (Kim), PR 71 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

What git and the host show:

```
$ git status
On branch water-button
nothing to commit, working tree clean

$ git log --oneline --decorate -4
c3c3c3c (HEAD -> water-button) Add a water button to the plant list
b2b2b2b (plant-list) Add the plant list
a1a1a1a (main) Set up the garden page
9090909 First commit

$ open PRs
#80 "Add the plant list", plant-list into main, by me
(none for water-button)
```

`git show b2b2b2b`, every line is new:

```tsx
// src/garden/PlantList.tsx
export function PlantList() {
  const [plants, setPlants] = useState([]);
  useEffect(() => { fetch("/api/plants").then((r) => r.json()).then(setPlants); }, []);
  return <List items={plants} />;
}
```

`git show c3c3c3c`, every line is new:

```tsx
// src/garden/WaterButton.tsx
export const WaterButton = ({ onWater }) => <button onClick={onWater}><Drop /></button>;
```
