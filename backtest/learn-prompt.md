/mr-feedback:respond

Learn from past PRs: the merged PRs of the repo `REPOKEY` listed in the file `LEARNFILE` in the current folder. Read that file with the Read tool: it holds every review comment from those PRs, exactly as the host returned them, with each author's username and whether the host marks the account as a bot. Use `REPOKEY` as the repo key. Today is 2026-12-17. I'm not the author of any of these PRs.

This is a dry run for a backtest: don't write or save anything, and don't ask me anything. Show the rules you would propose, as you normally would, with each rule in full as it would be written to the rules file. Then, after everything else, add one fenced block tagged json holding an array with one object per rule you marked Keep or Maybe: {"id", "name", "check", "why", "suggestion" ("keep" or "maybe"), "status" ("approved" or "proposed"), "prs" (array of PR numbers), "reviewers" (number of different people)}.
