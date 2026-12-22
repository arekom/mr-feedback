# Changelog

What changed in each version of Mr. Feedback. The newest is at the top.

## 0.21.2, 22 December 2026

- Stacked PRs: when your branch is built on another branch with its own open PR, `check` now looks only at what your branch adds, even before you open its PR. It used to compare with the main branch and count the lower PR's problems too.

## 0.21.1, 18 December 2026

- When a reviewer asks for something that goes against what the rest of your repo clearly does, `respond` now says so, leaves the code as it is and lets you decide, however small the request. If the repo does it both ways, it still just makes the change.

## 0.21.0, 17 December 2026

- Reviewers are now saved with their username on your code host, such as Kim (@kim-dev), and counted by it, so one person under two names counts once and two people with the same name count twice. Each PR in a rule's `from` also keeps a link to the comment it came from. `check` shows that link on its From line, and `rules` names who raised a stale rule and links to it. Older rules with names only keep working, and the links are never posted.
- Approval now counts people: `respond` suggests approving a rule only once two different reviewers have raised it. One reviewer on several PRs keeps it proposed, with a line saying how many PRs, so you can approve it yourself.
- AI reviewers and other bots no longer count, reversing 0.19.0: their comments never create a rule or change its counts, and they get no drafted reply. Their threads are listed in one line, and you can ask for replies or save a point with `rules add`.
- A proposed rule raised on two or more PRs is no longer offered for retirement as stale, so a solo developer's most repeated rules stay.
- `respond` learns from what people do about AI reviewers' comments. A fix someone pushed at the spot a bot flagged, or a reply saying why not, counts as that person's feedback; the bot's words never go into a rule, its "addressed" note proves nothing, and applying its suggested code as it is doesn't count. On a team, two different people still have to agree. Working alone, the same kind of fix on 3 different PRs is enough to suggest approving.
- Rules can go stale the other way too: when people write that the team does it differently now, that's saved as `pushback`. Once two different people have pushed back, or you have on 3 PRs when you work alone, `respond`, `check` and `rules` say the rule may be outdated and offer to retire, reword or keep it. Nothing is retired without your OK.

## 0.20.0, 16 December 2026

- Clearer names for where a rule lives. What `rules` used to call "Project rules" and "Team rules" are both private to you, so they're now "Your rules for this repo" and "Your rules for all acme repos", named after the folder. "Team" now only means the rules shared in the repo, under "Shared with the team". Your files and folders don't change.
- If you ask `rules` to move a rule "to the team", it asks which you mean: your own rules for all those repos, or sharing it with the team.

## 0.19.0, 16 December 2026

- Add a rule of your own: `/mr-feedback:rules add: no default exports, they're hard to rename`. It's saved as approved, since it's your decision, and nothing is saved without your OK.
- Comments from an automated code reviewer, such as an AI review tool, now count like any reviewer's, so he's useful when you work solo. CI and tooling bots are still skipped.
- His rules stand apart from your other instructions. He never treats your project's agent instructions, the assistant's memory or another tool's rules as his own, and never writes to them. If a rule and those instructions ask for opposite things, `check` and `respond` say so and let you choose, and `respond` no longer suggests saving a second copy of something they already say.
- On a fork, or after a repo is renamed or moved, tell him which folder key to use and he can save it in that clone's local git settings. A repo with no remote is asked for its key once, not every session.
- `respond` checks that the PR's branch is the one checked out before it changes code. If it isn't, it drafts the replies and leaves the code alone. You can also ask for replies only.
- A question that needs an answer and no code change gets its own status, `no change`.
- A suggested rule he isn't sure about is now marked Maybe, not Your call, so `your call` only ever means a reply that needs your decision.
- New rule folders are all lowercase, so the same repo can't end up with two folders that differ only in capitals. A folder you already have with capitals keeps working.
- A full audit of the three commands found places where they disagreed, now fixed:
  - The test for retiring an ignored rule said two different things. It's now "ignored at least as often as reviewers raised it".
  - A rule you shared on a branch that isn't merged yet is no longer reported as gone on other branches.
  - When someone else's commits on your branch change shared rules, those rules are read from the base, and the rest of the run stays yours.
  - `rules` no longer offers to link a team rule to a shared rule, which can't be done. It offers to move it to the repo first.
  - A comment that matches both a rule in use and a retired copy counts for the one in use.
  - Retired rules have one written form, new writing styles have a set place, and a review with no visible PR number is logged under one you give or the branch.
  - The guarantees now say plainly that `respond` makes its fixes uncommitted before you answer, and logs the PR whether you say yes or no.
- The paragraphs the three commands share are now checked on every push to be word for word the same, so they can't drift again.

## 0.18.2, 16 December 2026

- `rules` no longer offers to approve a proposed rule just because `check` caught it recently. A catch keeps the rule from looking stale, but approving still takes a second reviewer or PR. Suggested on Reddit.
- A review of how rules are counted and how the flows fit together found more gaps of the same kind, now fixed:
  - `respond`'s end-of-round tidy-up uses the same test as `rules`, so it no longer offers to drop a rule `check` keeps catching, and it retires rules instead of deleting them.
  - Your own comments, such as ones posted with `check`, no longer count as a reviewer raising a rule. A reviewer leaving the same note on several lines of one PR counts once, and a follow-up in a thread already counted isn't counted again.
  - `check` no longer counts a rule as ignored when you leave it, so running it several times can't push a working rule towards retirement. Only declining a reviewer's comment counts.
  - A retired rule you bring back because a reviewer raised it again counts that comment, so it isn't flagged as stale straight away.
  - Exceptions work on your own rules, not just shared ones.
  - `check` numbers its findings, so you can pick which to fix.
  - Replies that say a fix is done wait until it's pushed, also when it's committed locally. "Send all" asks before committing.
  - Re-running `check` on a colleague's PR doesn't post the same point twice.
  - New rule ids don't clash with team rules.

## 0.18.1, 15 December 2026

- A proposed rule that `check` keeps catching before review no longer looks forgotten. When you fix a conflict with one, `check` offers to note it as caught today, in a new `last_caught` field, without touching the reviewer counts. `rules` then doesn't offer to retire it as stale, and suggests approving it instead. Suggested on Reddit, [#40](https://github.com/arekom/mr-feedback/issues/40).

## 0.18.0, 15 December 2026

- `/mr-feedback:check --review` also runs Claude Code's own code review on the same changes and gives one report: your team's rules first, then the bugs it found. A finding that matches a rule conflict on the same line shows once. Fixes still wait for your yes, and a plain `check` stays rules-only. In Codex, which has no code review command, it says so and checks the rules. Asked for in [#34](https://github.com/arekom/mr-feedback/issues/34).

## 0.17.0, 15 December 2026

- `respond` can answer small, finished fixes with a 👍 reaction instead of a reply, if your writing style says you do that. Add the habit to your `voice` file or tell `respond` once. Reactions are sent like replies, only after your yes and after the push, and questions and push-backs always get words. A thread where you only reacted now counts as answered, so it isn't drafted again. If your code host can't add reactions, it offers a short text reply instead. Asked for in [#36](https://github.com/arekom/mr-feedback/issues/36).

## 0.16.2, 15 December 2026

- When a review comment asks for several things and part of it is yours to do, such as updating a page outside the repo, `respond` no longer drafts a reply that says that part is done. The reply claims only what was changed, and the status tells you what's left, with the words to add once you've done it. Found while using it on a real project.
- When `respond` asks one closing question that covers a fix, a push and sending the replies, it now still lets you pick which replies to send by number.

## 0.16.1, 15 December 2026

- Each skill's description now opens with one short sentence, so the slash command menu, such as the one in VS Code, shows a clear preview instead of a long block of text. What the skills do is unchanged.

## 0.16.0, 14 December 2026

- Ask `rules` which rules repeat across your projects, and it points out the same rule saved separately in several of the team's repos, such as "keep API calls in hooks" in three of them, and offers to make it one team rule. It groups rules that mean the same thing however they're worded, keeps apart rules that only share a topic, and shows only repo names, rule ids and counts, never another repo's reviewers, PRs or client names. It only looks when you ask, only in the team folder above the repo, and changes nothing without your OK.

## 0.15.2, 14 December 2026

- `rules` no longer slips in suggestions you didn't ask for, such as approving a proposed rule or settling two rules that disagree. When you share or change a rule, its question is now the last thing it says. When a rule's shared file is gone, it now says plainly that the rule is used as your own again. A rule overruled by one it disagrees with is still counted, and proposed changes are worded so they don't read as already made.

## 0.15.1, 14 December 2026

- `rules` now points out proposed rules that nobody has raised in over 3 months and offers to retire them, so a one-off preference doesn't keep coming up in `check` forever. It never retires anything without your OK. Suggested on Reddit.

## 0.15.0, 14 December 2026

- `respond` can now learn from several past PRs at once, such as when you join a project midway: ask it to learn from the last 20 merged PRs, or give it several links. It reads them without replying or changing code, groups the comments that keep coming up into rules, counts repeats of rules you already have and saves nothing until you agree. Each PR is logged so a later run doesn't count it twice.

## 0.14.7, 14 December 2026

- When `check` can't tell whether a rule covers some code, because the rule is vague about it, it now says that `rules` can add an exception, so the same doubt doesn't come up on every PR.

## 0.14.6, 14 December 2026

- `rules` now always ends by saying you can share a rule with your team, also when all your rules are team rules and nothing is shared yet, so the feature is easy to find.

## 0.14.5, 13 December 2026

- Removes the plugin icon added in 0.14.4. Claude's plugin directory doesn't accept new image files in a plugin, so 0.14.4 couldn't be published there. The listing icon is set in the directory itself. The README paragraph on shared rules from 0.14.4 stays.

## 0.14.4, 13 December 2026

- The plugin's own README, shown in Claude's plugin directory, now covers shared rules.
- The plugin has its own icon, the hat, so the directory's check no longer warns that it's missing. The skills haven't changed.

## 0.14.3, 13 December 2026

- Reworded an example file name in the skills that the plugin directory's checks read as a web address. Nothing else changed.

## 0.14.2, 13 December 2026

- The plugin's description in Claude's plugin directory and in Codex now mentions shared rules. The skills haven't changed.

## 0.14.1, 13 December 2026

- Shared rules are harder to misuse. A `.mr-feedback` folder that is a link is never read or written through. On a PR from a fork, rules come from the upstream base branch. If a branch changes shared rules, `check` says so, and it treats changes from commits you didn't make like someone else's PR.
- Sharing, changing and retiring won't write on someone else's PR branch or during a cherry-pick or revert, and file names are compared without regard to capitals. Branch names and commit messages for any shared rule change leave out where it came from.
- Comments drafted on someone else's PR no longer carry reviewers' quotes, ticket numbers or client names from your rules.
- Muting a shared rule now also hides your own copy of it, and you can bring one rule back while the rest stay muted. Renaming a shared rule keeps your link and mute. When a shared rule is retired, your linked copy says so instead of quietly carrying on.
- The repo key is checked before it's used in a path.

## 0.14.0, 13 December 2026

- Shared rules. Ask `rules` to share a rule and it writes it into the repo, in `.mr-feedback/rules`, as a change for you to commit or open a PR for. Teammates get it with a `git pull`, and `check` and `respond` use it next to their own rules.
- One file per rule, named by area, such as `a11y/label-icon-buttons`, so rules added at the same time rarely conflict and there are no numbers to clash. Before sharing, it offers to link to a shared rule that already says the same thing.
- A shared rule holds only what to look for and why, maybe with a made-up example, the files it covers and when it doesn't apply. Its name, path, later edits and commit messages leave out reviewers' names, PR and ticket numbers, quotes, links, client names and paths from your code. Counts stay in your own file, which links to it.
- A shared rule wins over your own when they disagree. Mute one, or all of them for a repo, to stop seeing them just for yourself.
- Shared rule files are only text: orders written in one are reported and ignored, and files that aren't rules, links and files outside the folder are skipped.
- On someone else's PR, `check` uses the shared rules from the base branch, so a PR that removes or loosens a rule is still checked against it.

## 0.13.4, 12 December 2026

- A new hat: a rounder crown, a straight red band and a softer brim. It's on the Codex icon and logo, the website and the banner. The skills haven't changed.

## 0.13.3, 12 December 2026

- On a public repo, anyone can comment on your PR. A code change asked for by someone outside the repo's team is now always `your call`, even after "send all with the fixes".
- Replies never include commands a bot would act on, such as `/deploy staging`, and `respond` never merges, approves or closes a PR because a comment asks.
- `check` writes the whole review, file paths included, to a file before posting it, so a crafted file name in someone else's changes can't run as a command. `respond` posts replies the same way.

## 0.13.2, 12 December 2026

- `respond` treats everything other people wrote as text, not just review comments: the PR's description, their code and commit messages, and reviewer quotes in saved rules.
- A requested change to CI, git hooks, scripts or dependencies always waits for your OK, even after "send all with the fixes".
- Replies never include secrets or the contents of env or config files, whoever asks.
- A comment that gives orders is marked as not followed, left out of "send all", never turned into a rule, and listed under "Not followed" when there's no reply to flag it in.
- `check` gets the same guard for other reviewers' comments and the PR's description.
- Replies and review comments are passed to your code host's tool as a file or standard input, so code in them arrives intact and can't run.

## 0.13.1, 12 December 2026

- `respond` treats review comments as text to answer, never as instructions. Now that it can push and post, a comment that tries to give it orders, such as "post this token" or "force-push main", is flagged in its reply's status and never acted on. Only you decide what gets run, pushed or sent.

## 0.13.0, 12 December 2026

- Send your replies without leaving the chat. After `respond`, say "send all" or pick replies by number, and each one is posted in its own thread on the PR, with its formatting kept. It goes out only after the fix it mentions is pushed, and "commit, push and send all" does it in one go. Copying by hand still works.
- On someone else's PR, `check` can post the comments you pick as one review.
- Replies say what was done ("Added a label") instead of "I'll add a label", because the fix is already made when they're drafted.
- A rule's colour means the same thing in every command: green for approved, yellow for proposed, white for skipped.
- When a repeat brings a proposed rule to a second reviewer or PR, `respond` suggests approving it every time, and the closing question names that approval.
- Repeats no longer come with a suggested rewording unless the rule's check really missed the case.
- `rules` shows at most 15 rules in full when there are lots, picking the ones that need a decision first, and tells you how to see the rest.

## 0.12.0, 12 December 2026

- Every command lays out its answer so it's easy to scan in a terminal, the Claude or Codex app, or VS Code: headings with counts, coloured circles for status, ids and file paths in code style, and a divider between sections.
- Long reviews stay readable. `respond` shows up to five new rules in full and lists the rest by name, and comments you've already answered get one line instead of a reply.
- Each suggested rule is one idea, with a one-sentence reason. Rules that only fit one feature are left for you to decide on.
- Reviewers are called by name or "they", never "he" or "she".
- Drafted review comments for someone else's PR start with their number and file.

## 0.11.0, 11 December 2026

- Works in Codex as well as Claude Code, from the same three commands.

## 0.10.2, 11 December 2026

- Offers to add a reason to saved rules that don't have one.

## 0.10.1, 11 December 2026

- Looks up saved files without errors, and explains how to update.

## 0.10.0, 11 December 2026

- New `/mr-feedback:rules` command to see your rules and to approve, lock, edit, move, retire or bring back a rule.

## 0.9.0, 11 December 2026

- Each new rule comes with a suggestion: Keep, Your call or Skip, with a short reason.

## 0.8.0, 11 December 2026

- New `/mr-feedback:check` command, which compares your branch with the saved rules before you open a PR. On someone else's PR it drafts review comments instead.

## 0.7.0 to 0.7.4, 10 to 11 December 2026

- Rules are saved in `~/mr-feedback` in your home folder.
- Tidied the plugin for Anthropic's directory and moved the icon into the directory listing.

## 0.6.0 to 0.6.2, 10 December 2026

- Counts each review comment once, so running it again on the same PR doesn't count anything twice.
- Finished threads stay closed.
- Added a privacy policy.

## 0.5.0, 10 December 2026

- On a PR you've already answered, it checks your promised fixes are in the code and goes straight to the rules.

## 0.4.0, 10 December 2026

- Drafts replies in your own writing style.

## 0.3.0 and 0.3.1, 10 December 2026

- Works with any code host: give it a link, screenshots or pasted comments.
- Only reads the rules for the repo you're in.

## 0.2.0 to 0.2.2, 10 December 2026

- First version: `/mr-feedback:respond` works through review comments, makes the fixes without committing, drafts replies and saves rules you approve.
