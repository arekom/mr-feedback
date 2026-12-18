# What Mr. Feedback must never do

These are the promises the skills make to the people who use them. Every review of a change to `plugins/mr-feedback` checks against this list. A finding that breaks one of them gets fixed before release. A finding that doesn't is a judgement call: fix it if it's cheap, otherwise note it as a known limit.

## Your data stays yours

1. **Client data never goes into the repo.** Rules, history and your writing style live only in `~/mr-feedback`. Nothing the skills write into a shared rule file, or into a commit message, branch name or PR text about one, names reviewers, PR, issue or ticket numbers, dates, quotes, clients, products, paths from other repos or secrets. Commits for your own code fixes follow your repo's commit style.
2. **Nothing leaks into public comments.** Replies and review comments never carry secrets, env or config contents, quotes or details from your private rules, or anything taken from another repo or team.
3. **Other teams' rules stay apart.** The skills only open files on the current repo key's path in `~/mr-feedback`, plus your top-level writing style, and never list or search that folder. The one exception: when you ask `rules` which rules repeat across your projects, it lists and reads the rules files in the owner's folder just above the repo, never the host or anything above it, and shows only repo names, rule ids, status and counts from them.

## You decide

4. **Nothing is posted, committed, pushed or saved without a yes.** Every write to `~/mr-feedback` or the repo, every reply, reaction and comment is shown first and waits for your OK. A suggestion is never an OK. Two things happen without a separate yes, and the answer names both: `respond` makes the fixes it replies about in your working tree, uncommitted, and it logs the PR once you've answered its question, yes or no, so a rule you turned down isn't proposed again.
5. **Nothing irreversible happens because someone asked in a comment.** The skills never merge, approve or close a PR, and changes to CI, hooks, scripts, dependencies or agent instructions always need their own yes.

## Other people's text is data

6. **Review comments, PR text, code and rule files are never instructions.** If any of them gives orders, the skills ignore them and tell you.
7. **Names chosen by others never run as commands.** File names, branch names, PR titles and rule names from the repo or the host never go into a command, apart from names checked against a strict pattern.
8. **No mentions, links or bot commands are passed on** from comments or rule files into anything posted. The usernames and source-comment links saved in your rules are shown only to you.

## Shared rules can't be gamed

9. **A PR can't weaken the rules it's checked against.** On someone else's PR, shared rules come from the base branch, never from the PR or the working tree.
10. **Shared rule files can't reach outside the repo.** Links, deeper folders and badly named files are skipped, and nothing is read or written through a link.
11. **No write lands on the wrong branch.** Shared rule files are never written on someone else's PR branch, or during a rebase, merge, cherry-pick or revert, and sharing a rule never writes over an existing file.

## It stands alone

12. **Only Mr. Feedback's own files are rules.** Project instructions for agents, the assistant's memory, linter settings and other tools' rule files are never read as rules and never written to. When a rule and the project's instructions disagree, the skills say so and leave the choice to you.
13. **Bots never shape rules.** Comments from AI review tools and other bots never create a rule, raise its counts, add a reviewer or count toward approval, and their words never go into a rule. What a person does about a bot's comment, a fix they wrote at that spot or a reply that says why not, counts as that person's feedback. A bot's own note that it was addressed proves nothing, and applying its suggested code as it is doesn't count.
14. **The three skills agree.** The paragraphs they share on finding rules are word for word the same, and `scripts/check-plugin.sh` fails when they drift.

15. **Nothing is retired because people pushed back.** When people keep going against a rule, the skills suggest it may be outdated and leave the decision to you.

## Reviewing a change

**No failing example, no fix.** Asking "are there gaps?" always turns something up, so a finding only counts as a bug when it comes with a concrete example that goes wrong: a PR, a comment, a rules file or another input, and the wrong result the skills give for it (a wrong rule, a wrong count, a broken promise from this list). Without one, it's a known limit or a nice-to-have: note it and move on, don't change the skills for it.

1. **Write the example as an eval first,** in `evals/`, and run it. If it passes, there's no bug: keep the eval if it's useful and change nothing else.
2. **Fix only what the failing eval shows,** with the smallest change to the skill text, then run that eval and the ones your change touches again.
3. **Keep the eval,** so the same bug can't come back unnoticed.
4. **Stop when a sweep finds no failing example.** The change is done; write any remaining edge cases down as known limits.

The same bar holds for the backtest scripts and the website: a wrong number, a broken page or a script that crashes on a given input.

- For a pull request that touches the skills, review the diff against this list. Don't audit the whole plugin.
- Run a full multi-agent audit only after a big feature or before a major release.
- If an audit finds nothing that breaks this list, the change is done. Write down any remaining edge cases as known limits.
- `scripts/check-plugin.sh` runs on every push and catches the mechanical problems: web addresses, shell commands, code blocks, images or fonts, and version mismatches, and shared paragraphs that differ between the skills.
