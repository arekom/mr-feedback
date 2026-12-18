---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

A review comment on PR 74, which is mine, with its branch checked out. Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for or save files, everything is here; show the code changes you would make instead of making them. There are no rules, history or voice yet, and no project instructions.

src/garden/averageHeight.ts, added in this PR:

```ts
 1  import { Plant } from "./types";
 2
 3  export const averageHeight = (plants: Plant[]): number => {
 4    if (plants.length === 0) return 0;
 5
 6    const total = plants.reduce((sum, plant) => sum + plant.height, 0);
 7    return total / plants.length;
 8  };
```

src/garden/GardenSummary.tsx, not changed in this PR:

```tsx
 1  import { averageHeight } from "./averageHeight";
 2  import { Plant } from "./types";
 3
 4  export const GardenSummary = ({ plants }: { plants: Plant[] }) => (
 5    <p>Average height: {averageHeight(plants).toFixed(1)} cm</p>
 6  );
```

Kim on src/garden/averageHeight.ts line 4, not answered yet: "This check isn't needed, reduce already handles an empty list. Please remove it."
