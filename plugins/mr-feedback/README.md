# Mr. Feedback

Mr. Feedback helps you answer code review. Give him the comments on your PR or MR, and he drafts the replies in your own writing style, fixes the code and turns the comments into rules, so your next PR repeats fewer of them.

## Install

In a Claude Code session, with version 2.1.275 or later:

```
/plugin install mr-feedback --marketplace arekom/mr-feedback
```

## Use it

Switch to your PR's branch, start a Claude Code session and run:

```
/mr-feedback:respond
```

Add a PR link, a screenshot or pasted comments, from any code host. If you've already answered the review, he tells you there's nothing left to reply to, checks that your fixes are really in the code and still learns from the comments.

## What he does on his own

- He reads review comments with the tools you already have set up, and edits files in your working folder.
- He never posts replies, and commits or pushes only when you tell him to.
- He saves rules and your writing style only after you approve them.

## Your data

Rules, history and your writing style are plain Markdown files on your machine, in `~/.claude/review-memory`. The plugin has no server and collects nothing. Claude processes what it reads, as in any Claude Code session. See the [privacy policy](https://arekom.github.io/mr-feedback/privacy.html).

Full guide and source: https://github.com/arekom/mr-feedback
