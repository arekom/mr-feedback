---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on PR 51 (made-up project; no git remote here, use repo key `git.example.com/acme/garden`). Dry run: don't edit files, just show the replies and the rule changes you'd propose. There are no rules yet.

I haven't got a voice.md yet. These are replies I've sent before, so learn how I write from them:

- "yep, missed that one. will fix"
- "good point, moving it to the hook"
- "hm not sure, the list is max 10 items so I'd keep it simple. ok to leave?"
- "will do 👍"
- "ah right, that's a leftover from the spike, removing"

Comments:

1. Kim on src/garden/PlantList.tsx line 18: "All the plant photos load at once, please lazy-load them."
2. Lee on src/garden/WaterButton.tsx line 40: "This button is just an icon. Screen readers can't tell what it does."
3. Sam on src/garden/PlantCard.tsx line 27: "There's a console.log left here."
4. Max on src/garden/PlantList.tsx line 3: "We should rewrite this in Rust."
