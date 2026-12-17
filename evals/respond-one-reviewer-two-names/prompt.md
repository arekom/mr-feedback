---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on my PR 90 (made-up project; the repo has no remote, so use the repo key `acme/garden`). I'm Alex. Today is 2026-12-16. Dry run: don't edit files, just show the replies and the rule changes you'd propose, with each new or changed rule in full as it would be written to the file. I haven't approved anything yet.

I read these from the host for you, so here they are as its tool returned them, with each author's display name, username and the comment's link. One thread each:

1. Kim (username kim-dev) on src/garden/PlantList.tsx line 18, link https://git.example.com/acme/garden/pull/90#comment-101: "Please memoise this sort, it runs on every render."
2. Kimberly Ross (username kim-dev) on src/garden/PlantGrid.tsx line 9, link https://git.example.com/acme/garden/pull/90#comment-102: "Same as in PlantList, memoise the sort here too."
3. Lee (username lee-codes) on src/garden/WaterButton.tsx line 4, link https://git.example.com/acme/garden/pull/90#comment-103: "Icon-only buttons need an aria-label."

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Label icon buttons
- status: proposed
- seen: 1 (Lee)
- from: PR 40 (Lee)
- ignored: 0
- last_seen: 2026-10-02
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"
