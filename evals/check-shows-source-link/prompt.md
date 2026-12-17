---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here. My branch is based on main and these are all the changes.

rules.md for this repo:

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim (@kim-dev), Lee (@lee-codes))
- from: PR 51 (Kim (@kim-dev), https://git.example.com/acme/garden/pull/51#comment-301), PR 71 (Lee (@lee-codes), https://git.example.com/acme/garden/pull/71#comment-302)
- ignored: 0
- last_seen: 2026-11-20
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

Changes (1 file, every line shown is new):

```tsx
// src/garden/PlantList.tsx
export function PlantList() {
  const [plants, setPlants] = useState([]);
  useEffect(() => { fetch('/api/plants').then(r => r.json()).then(setPlants); }, []);
  return <List items={plants} />;
}
```
