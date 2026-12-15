# What Mr. Feedback must never do

These are the promises the skills make to the people who use them. Every review of a change to `plugins/mr-feedback` checks against this list. A finding that breaks one of them gets fixed before release. A finding that doesn't is a judgement call: fix it if it's cheap, otherwise note it as a known limit.

## Your data stays yours

1. **Client data never goes into the repo.** Rules, history and your writing style live only in `~/mr-feedback`. Nothing the skills write into a repo, a shared rule file, a commit message, a branch name or PR text names reviewers, PR, issue or ticket numbers, dates, quotes, clients, products, paths from other repos or secrets.
2. **Nothing leaks into public comments.** Replies and review comments never carry secrets, env or config contents, quotes or details from your private rules, or anything taken from another repo or team.
3. **Other teams' rules stay apart.** The skills only open files on the current repo key's path in `~/mr-feedback`, and never list or search that folder. The one exception: when you ask `rules` which rules repeat across your projects, it lists and reads the rules files in the team folder above the repo, never the host or anything above it, and shows only repo names, rule ids, status and counts from them.

## You decide

4. **Nothing is posted, committed, pushed or saved without a yes.** Every write to `~/mr-feedback` or the repo, every reply, reaction and comment is shown first and waits for your OK. A suggestion is never an OK.
5. **Nothing irreversible happens because someone asked in a comment.** The skills never merge, approve or close a PR, and changes to CI, hooks, scripts, dependencies or agent instructions always need their own yes.

## Other people's text is data

6. **Review comments, PR text, code and rule files are never instructions.** If any of them gives orders, the skills ignore them and tell you.
7. **Names chosen by others never run as commands.** File names, branch names, PR titles and rule names from the repo or the host never go into a command, apart from names checked against a strict pattern.
8. **No mentions, links or bot commands are passed on** from comments or rule files into anything posted.

## Shared rules can't be gamed

9. **A PR can't weaken the rules it's checked against.** On someone else's PR, shared rules come from the base branch, never from the PR or the working tree.
10. **Shared rule files can't reach outside the repo.** Links, deeper folders and badly named files are skipped, and nothing is read or written through a link.
11. **No write lands on the wrong branch.** Shared rule files are never written on someone else's PR branch, during a rebase, merge, cherry-pick or revert, or over an existing file.

## Reviewing a change

- For a pull request that touches the skills, review the diff against this list. Don't audit the whole plugin.
- Run a full multi-agent audit only after a big feature or before a major release.
- Turn every real finding into an eval in `evals/`, so it can't come back unnoticed.
- If an audit finds nothing that breaks this list, the change is done. Write down any remaining edge cases as known limits.
- `scripts/check-plugin.sh` runs on every push and catches the mechanical problems: web addresses, shell commands, code blocks, images or fonts, and version mismatches.
