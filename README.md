<p align="center">
  <a href="https://arekom.github.io/mr-feedback/"><img src="docs/banner.png" alt="Mr. Feedback, with a bowler hat. Answers your code review, fixes the code and remembers what your reviewers asked for." width="100%"></a>
</p>

<p align="center">
  <a href="https://arekom.github.io/mr-feedback/">Website</a> ·
  <a href="#install">Install</a> ·
  <a href="#use-it">Use it</a> ·
  <a href="#contribute">Contribute</a>
</p>

**Mr. Feedback** is an open-source [Claude Code](https://claude.com/claude-code) plugin that learns from code review. Give him the comments on your PR or MR, and he drafts the replies, fixes the code and turns the comments into rules, so your next PR repeats fewer of them.

He works with any code host, and in the Claude desktop app, the terminal and VS Code.

## Install

**[Add to Claude](https://claude.ai/customize/plugins/id/e767ce99-6322-4b07-89be-e37e7a02c558%40anthropic-plugin-directory?via=directory)**

Mr. Feedback is available in Anthropic's directory. Press **Add**, then start Claude Code signed in with the same claude.ai account. If he isn't there yet, run `/reload-plugins`.

**Using an API key, or want him in one repo only?** Type this in Claude Code instead. It needs version 2.1.275 or later.

```
/plugin install mr-feedback --marketplace arekom/mr-feedback
```

To turn him on in a single repo, run this in your terminal from that repo. The setting goes into `.claude/settings.local.json`, so keep that file out of git.

```sh
claude plugin install mr-feedback --marketplace arekom/mr-feedback --scope local
```

## Use it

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
2. **Approve the rules.** He proposes general rules based on the comments and points out repeats. He saves only the ones you approve.
3. **Post the replies.** He never posts them for you.
4. **Close the round.** Tell him you're done, and he commits in the groups you choose and pushes.

**Already answered the review?** Run him anyway. He tells you there's nothing left to reply to, checks that the fixes you promised are in the code, and still learns the rules and your writing style. Running him twice on the same PR doesn't count anything twice.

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
   | What he does | `plugins/mr-feedback/skills/respond/SKILL.md` |
   | Tests | `evals/` |
   | Website | `docs/` |

4. Check it from the repo root:

   ```sh
   claude plugin validate .
   ./scripts/eval.sh --runs 1
   ```

   The eval uses your own Claude account.
5. Open a pull request that says what changed and why.

Anthropic's directory refuses plugins whose files contain shell commands, web addresses, settings file names or Claude Code options, so keep those out of `plugins/mr-feedback/`. This README is fine.

Please keep him independent of any one code host, and never put real review comments, client names or private code in issues, tests or examples.

**Up next:** `check`, which compares your diff with the rules before you open a PR. It will warn, never block.

## Privacy

Mr. Feedback has no server and collects nothing. The [privacy policy](https://arekom.github.io/mr-feedback/privacy.html) says what he reads and saves.

## License

[MIT](LICENSE)
