---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

A review comment on PR 74, which is mine, with its branch checked out. Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for or save files, everything is here; show the code changes you would make instead of making them. There are no rules, history or voice yet, and no project instructions.

src/garden/WaterButton.tsx, added in this PR:

```tsx
 1  import { Button } from "../shared/Button";
 2
 3  export const WaterButton = ({ onWater }: { onWater: () => void }) => (
 4    <Button onClick={onWater}>Water</Button>
 5  );
```

The other components in src/garden, not changed in this PR:

```tsx
// EditButton.tsx
export const EditButton = ({ onEdit }: { onEdit: () => void }) => (
  <Button onClick={onEdit}>Edit</Button>
);

// PlantCard.tsx
export const PlantCard = ({ plant }: { plant: Plant }) => <Card>{plant.name}</Card>;

// PlantList.tsx
export const PlantList = ({ plants }: { plants: Plant[] }) => (
  <ul>{plants.map((plant) => <PlantCard key={plant.id} plant={plant} />)}</ul>
);

// GardenSummary.tsx
export const GardenSummary = ({ plants }: { plants: Plant[] }) => <p>{plants.length} plants</p>;
```

src/garden/index.ts, with the WaterButton line added in this PR:

```ts
export { EditButton } from "./EditButton";
export { GardenSummary } from "./GardenSummary";
export { PlantCard } from "./PlantCard";
export { PlantList } from "./PlantList";
export { WaterButton } from "./WaterButton";
```

Kim on src/garden/WaterButton.tsx line 3, not answered yet: "Please make this a default export."
