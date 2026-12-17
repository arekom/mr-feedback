# Mr. Feedback

Mr. Feedback helps you answer code review. Give him the comments on your PR or MR, and he fixes the code, drafts the replies in your own writing style, posts the ones you pick and turns the comments into rules, so your next PR repeats fewer of them.

## Use it

He has three commands. In Codex they start with a dollar sign instead of a slash.

**After a review:** switch to your PR's branch, start a new session and run `/mr-feedback:respond`. Add a PR link, a screenshot or pasted comments, from any code host. If you've already answered the review, he tells you there's nothing left to reply to, checks that your fixes are really in the code and still learns from the comments. For each new rule he suggests Keep, Maybe or Skip and says why, and saves nothing until you agree. When the fixes are pushed, say "send all" or pick replies by number, and he posts them to the PR for you. On someone else's PR he only suggests rules. He suggests approving a rule once two different people have raised it, or once you've made the same kind of fix on 3 PRs when you work alone. A bot's words never become a rule and he doesn't reply to bots, but what people do about an AI reviewer's comment counts: a fix someone pushed at that spot, or a reply saying why not.

**Joining a project midway:** run `/mr-feedback:respond` and ask him to learn from the last 20 merged PRs, or give him several links. He reads them without replying or changing code, groups the comments that keep coming up into rules and saves nothing until you agree.

**Before your next PR:** run `/mr-feedback:check`. He compares what you've changed on this branch with the rules you saved, and shows which rule a change goes against, why and who asked for it, with a link back to their comment. He isn't a general code reviewer, and he fixes nothing until you say so. Add `--review` and he also runs Claude Code's code review, with both in one report.

**Reviewing someone else's PR:** run `/mr-feedback:check` with its link. He drafts comments in your writing style for anything that goes against your saved rules. Pick the ones to post and he posts them, or copy them yourself.

**To see your rules:** run `/mr-feedback:rules`. He lists what's saved for the repo you're in, split into your rules for this repo, your rules for all of that owner's repos and the rules shared with your team. Ask him to add one of your own, or to edit, retire or move one, and he shows you the change before he saves it. When people say the team does something differently now, he marks that rule as maybe outdated and asks whether to keep, reword or retire it. Ask which rules repeat across your projects, and he points out the same rule saved in several of your repos and offers to make it one rule for all of them.

**Sharing rules with your team:** ask him to share a rule and he writes it into the repo as one small file, ready for you to commit. Teammates get it with their next pull, and his checks use it for everyone. Don't want one? Mute it, and only you stop seeing it.

## What he does on his own

- He reads review comments with the tools you already have set up, and edits files in your working folder.
- He posts only the replies and comments you pick, and commits or pushes only when you tell him to.
- He saves rules and your writing style only after you approve them.

## Your data

Rules, history and your writing style are plain Markdown files on your machine, in `~/mr-feedback`. You can open, edit or delete them at any time. They are the only rules he uses: he never reads your project's instructions for agents or the assistant's memory as rules, and never writes to them. Shared rules are the only exception: they sit in the repo, and hold just the rule, never who asked for it or where. The plugin has no server and collects nothing. Claude or Codex processes what it reads, as in any other session.
