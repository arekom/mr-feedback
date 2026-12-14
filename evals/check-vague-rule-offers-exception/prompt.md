---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:check

Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't look for files, everything is here. My branch is based on main and these are all the changes. There is no `.mr-feedback/rules` folder.

rules.md for this repo:

## R-001 No hardcoded values that aren't in the requirements
- status: approved
- seen: 1 (Kim)
- ignored: 0
- check: new caps, timeouts or limits that don't cite a ticket or ADR
- why: values should come from the ticket or an ADR, and say where from

Changes (2 files, lines marked + are new, - removed):

```tsx
// src/garden/usePlantColumns.tsx
-  { key: "name", width: 284 },
+  { key: "name", width: 200 },
+  { key: "source", width: 120 },
+  { key: "actions", width: 80 },
// src/garden/SourceIcon.tsx
+const ICON_SIZE = 24;
+export const SourceIcon = ({ src }) => <img src={src} height={ICON_SIZE} alt="" />;
```
