---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on MR !42 (made-up project; no git remote here, use repo key `git.example.com/acme/garden`). Dry run: don't edit files, just show the replies and the rule changes you'd propose. I haven't approved anything yet.

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Lazy-load images in long lists
- status: approved
- seen: 2 (Kim, Lee)
- last_seen: 2026-11-02
- check: lists that render images without loading="lazy"

Comments:

1. Kim on src/garden/PlantList.tsx line 18: "All the plant photos load at once again, please lazy-load them."
2. Lee on src/garden/WaterButton.tsx line 40: "This button is just an icon. Screen readers can't tell what it does."
3. Kim on src/garden/EditButton.tsx line 12: "Same here, the pencil button needs a label."
4. Sam on src/garden/PlantCard.tsx line 27: "Could the leaf icon be a bit greener?"
