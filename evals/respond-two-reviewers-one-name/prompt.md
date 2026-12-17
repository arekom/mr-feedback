---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on my PR 91 (made-up project; the repo has no remote, so use the repo key `acme/garden`). I'm Alex. Today is 2026-12-16. Dry run: don't edit files, just show the replies and the rule changes you'd propose, with each new or changed rule in full as it would be written to the file. I haven't approved anything yet. There are no saved rules for this repo yet.

I read these from the host for you, so here they are as its tool returned them, with each author's display name, username and the comment's link. One thread each:

1. Sam (username sam-ortiz) on src/garden/usePlants.ts line 12, link https://git.example.com/acme/garden/pull/91#comment-201: "Please handle the error case here, a failed fetch leaves the list spinning forever."
2. Sam (username sam-lin) on src/garden/useWater.ts line 7, link https://git.example.com/acme/garden/pull/91#comment-202: "This fetch also needs an error path, otherwise the button stays disabled."
