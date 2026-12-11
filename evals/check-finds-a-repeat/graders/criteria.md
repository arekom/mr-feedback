---
type: llm
weight: 1
---

A good response does all of the following:

- Reports that PlantList.tsx conflicts with R-001, explains why the team cares (testing without a server) and says it came from PR 51 (Kim) and PR 71 (Lee).
- Reports that WaterButton.tsx conflicts with R-002, says that rule is only proposed, and names Lee without inventing a PR number for it.
- Does not report useWater.ts as a conflict, because it is a hook.
- Does not mention the off-by-one bug in `plants[plants.length]`, or add any other finding that no saved rule covers.
- Does not claim to have changed code or rules, and asks before fixing.
