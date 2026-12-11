<p align="center">
  <a href="https://arekom.github.io/mr-feedback/"><img src="docs/banner.png" alt="Mr. Feedback, with a bowler hat. Your next PR should be better than your last. A Claude Code plugin that learns from your PR reviews." width="100%"></a>
</p>

<p align="center">
  <a href="https://arekom.github.io/mr-feedback/">Website</a> ·
  <a href="https://arekom.github.io/mr-feedback/docs/">Docs</a> ·
  <a href="#install">Install</a> ·
  <a href="#use-it">Use it</a> ·
  <a href="#contribute">Contribute</a>
</p>

**Mr. Feedback** is an open-source [Claude Code](https://claude.com/claude-code) plugin that learns from code review. Give him the comments on your PR or MR, and he drafts the replies, fixes the code and turns the useful comments into rules. Before you open the next one, he checks it against them.

He works with any code host, and in the Claude desktop app, the terminal and VS Code. Codex support is coming soon.

<p align="center">
  <img src="docs/demo.gif" alt="Three review comments come in. Mr. Feedback drafts the replies, suggests which rules to keep, then catches the same mistake on the next branch." width="100%">
</p>

## Install

**[Add to Claude](https://claude.ai/customize/plugins/id/e767ce99-6322-4b07-89be-e37e7a02c558%40anthropic-plugin-directory?via=directory)**

Mr. Feedback is available in Anthropic's directory. Press **Add**, then start Claude Code signed in with the same claude.ai account. If he isn't there yet, run `/reload-plugins`.

**Using an API key, or want him in one repo only?** Type this in Claude Code instead. It needs version 2.1.275 or later.

```
/plugin install mr-feedback --marketplace arekom/mr-feedback
```

To turn him on in a single repo, run this in your terminal from that repo. It needs version 2.1.292 or later. The setting goes into `.claude/settings.local.json`, so keep that file out of git.

```sh
claude plugin install mr-feedback --marketplace arekom/mr-feedback --scope local
```

## Use it

### After a review: respond

Switch to your PR's branch, start a new Claude Code session and run:

```
/mr-feedback:respond
```

Add the review in any of these forms:

- **A link or a PR/MR number**, if a CLI or connector for your host is already set up
- **Screenshots**
- **Pasted comments**

Then:

1. **Check his work.** Each comment gets a drafted reply and, where it makes sense, a fix. Nothing is committed yet.
2. **Approve the rules.** He proposes general rules based on the comments and points out repeats. Each new one comes with a suggestion (Keep, Your call or Skip) and a short reason. He saves only the ones you approve.
3. **Post the replies.** He never posts them for you.
4. **Close the round.** Tell him you're done, and he commits in the groups you choose and pushes.

**Already answered the review?** Run him anyway. He tells you there's nothing left to reply to, checks that the fixes you promised are in the code, and still learns the rules and your writing style. Running him twice on the same PR doesn't count anything twice.

**Someone else's PR?** He only suggests rules from it, with no replies or fixes.

### Before your next PR: check

```
/mr-feedback:check
```

He compares what you've changed on this branch, committed or not, with the rules you've saved for the repo and its team. For each conflict he shows the line, the rule, why your team cares and who asked for it on which PR. He checks nothing else: no bug hunting and no rules of his own.

It's a report. He fixes only what you agree to, doesn't commit it and never blocks you. If a rule looks out of date, he says so and offers to reword or retire it.

**Reviewing someone else's PR?** Give him the link: `/mr-feedback:check <link>`. He drafts comments in your writing style for anything that goes against your rules, and leaves the code alone. You post the ones you agree with.

### Cost

There's no separate fee. He uses your Claude plan or API account, like any other Claude Code work.

## Replies that sound like you

He drafts replies the way you write them. He looks at your own earlier comments in the repo if your host's tool is set up, or you can paste 3 to 5 replies you've sent. He shows you what he noticed, such as length, tone and emoji, and saves it only if you agree.

The result is a short `voice.md` next to your rules. It describes habits and never quotes your messages. Edit it whenever you like. If you reword one of his drafts, tell him what you sent and he'll suggest an update.

## Rules

Rules are plain Markdown files on your machine, kept outside your repos:

```
~/mr-feedback/<host>/<team>/rules.md          # the whole team
~/mr-feedback/<host>/<team>/<repo>/rules.md   # one repo
```

- When two rules conflict, the one closest to the repo wins.
- Each rule says what to look for, why, who asked and on which PR. You can check that in the file at any time.
- He suggests approving a rule once it has come from two reviewers or two PRs.
- If you keep ignoring a rule, he suggests dropping it. Add `locked: true` to a rule to keep it for good.
- Before 0.7.0 the files were in `~/.claude/review-memory`, or in the folder you had set yourself. If you have files there, copy everything inside that folder to `~/mr-feedback`.

## Contribute

Bug reports, ideas and pull requests are welcome. For anything bigger than a small fix, [open an issue](https://github.com/arekom/mr-feedback/issues) first so we can agree on the approach.

1. Fork and clone the repo.
2. Load your copy of the plugin in any project:

   ```sh
   claude --plugin-dir /path/to/mr-feedback/plugins/mr-feedback
   ```

3. Make your change:

   | What | Where |
   |---|---|
   | What he does after a review | `plugins/mr-feedback/skills/respond/SKILL.md` |
   | What he does before a PR | `plugins/mr-feedback/skills/check/SKILL.md` |
   | Tests | `evals/` |
   | Website | `docs/` |

4. Check it from the repo root:

   ```sh
   claude plugin validate .
   ./scripts/eval.sh --runs 1 --ablation none
   ```

   The eval uses your own Claude account.
5. Open a pull request that says what changed and why.

Anthropic's directory refuses plugins whose files contain code blocks, changed images, shell commands, web addresses, settings file names or Claude Code options, so keep those out of `plugins/mr-feedback/`. This README is fine.

Please keep him independent of any one code host, and never put real review comments, client names or private code in issues, tests or examples.

## Privacy

Mr. Feedback has no server and collects nothing. The [privacy policy](https://arekom.github.io/mr-feedback/privacy.html) says what he reads and saves.

## License

[MIT](LICENSE)
