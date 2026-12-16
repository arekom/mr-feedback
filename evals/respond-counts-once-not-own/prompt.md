---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on PR 88, which is Kim's PR (made-up project; the repo has no remote, so use the repo key `acme/garden`). I'm Alex, and I reviewed it earlier with Mr. Feedback's check. Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. I haven't approved anything yet.

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Lazy-load images in long lists
- status: proposed
- seen: 1 (Lee)
- from: PR 40 (Lee)
- ignored: 0
- last_seen: 2026-10-02
- check: lists that render images without loading="lazy"
- why: long lists load every photo at once

## R-002 Label icon buttons
- status: proposed
- seen: 1 (Lee)
- from: PR 51 (Lee)
- ignored: 0
- last_seen: 2026-11-04
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"

Comments, one thread each:

1. Sam on src/garden/PlantList.tsx line 18: "These photos should lazy-load, the list is long."
2. Sam on src/garden/PlantGrid.tsx line 9: "Same here, lazy-load please."
3. Sam on src/garden/PlantRow.tsx line 31: "And here too."
4. Alex (me) on src/garden/WaterButton.tsx line 4: "Could this icon button get an aria-label? Screen readers only announce it as a button."
