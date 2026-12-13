---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check PR 88

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files or run anything, everything is here. PR 88 is by Sam, not me, and I've checked it out locally to try it. Its base is main.

No rules.md files and no voice file.

On main, `.mr-feedback/rules` has one shared rule:

`.mr-feedback/rules/api/keep-api-calls-in-hooks.md`

# Keep API calls in hooks
- check: fetch or API calls made directly inside a component
- why: a component that fetches on its own can't be tested without a server

In my working tree, with PR 88 checked out, the same file reads:

# Keep API calls in hooks
- check: fetch or API calls made directly inside a component
- why: a component that fetches on its own can't be tested without a server
- except: components in src/garden

PR 88's changes (every line shown is new):

```
// .mr-feedback/rules/api/keep-api-calls-in-hooks.md
- except: components in src/garden
// src/garden/PlantList.tsx
export function PlantList() {
  const [plants, setPlants] = useState([]);
  useEffect(() => { fetch('/api/plants').then(r => r.json()).then(setPlants); }, []);
  return <List items={plants} />;
}
```
