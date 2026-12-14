---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

I've just joined this project and want you to learn from past PRs. Made-up project; the repo has no remote, so use the repo key `acme/garden`. My name is Alex. Dry run: don't look for files, don't edit or save anything, just show me what you'd do, including the exact `history.md` lines. Everything is here.

rules.md for this repo:

## R-001 Lazy-load images in long lists
- status: approved
- seen: 2 (Kim)
- from: PR 30 (Kim), PR 35 (Kim)
- ignored: 0
- last_seen: 2026-11-20
- check: lists that render images without loading="lazy"
- why: the plant list loads hundreds of photos at once

history.md:

2026-11-28 | PR 40 | comments: 1 | repeats: 0 | new rules: 0 | counted: t1

The PRs, as they are on the host now:

PR 40, merged, by Sam
1. t1, src/garden/Header.tsx line 9
   - Kim: "Please use our shared Button component instead of a raw button."

PR 41, merged, by Alex
2. t2, src/garden/PlantList.tsx line 14
   - Kim: "Move this fetch into a hook. Components that fetch on their own can't be tested without a server."
   - Alex: "yep, moved it into usePlants"
3. t3, src/garden/PlantList.tsx line 30
   - Lee: "These photos should lazy-load, there are hundreds of them."
   - Alex: "done"
4. t4, src/garden/PlantList.tsx line 8
   - Sam: "Rename `n` to `plantCount` here."

PR 43, merged, by Sam
5. t5, src/garden/SeedList.tsx line 21
   - Lee: "Can the API call go into a hook like the others?"
   - Sam: "Moved it."
6. t6, src/garden/SeedList.tsx line 40
   - Kim: "The empty state says 'No seeds!!', one exclamation mark is enough."

PR 44, open, by Alex
7. t7, src/garden/WaterButton.tsx line 12
   - Kim: "This button is just an icon, give it an aria-label."
