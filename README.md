<p align="center">
  <a href="https://arekom.github.io/mr-feedback/"><img src="docs/banner.png" alt="Mr. Feedback: remembers what your reviewers said, so your next PR gets fewer repeats" width="100%"></a>
</p>

<p align="center">
  <a href="https://arekom.github.io/mr-feedback/">Website</a> ·
  <a href="#install">Install</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

**Mr. Feedback** is a [Claude Code](https://claude.com/claude-code) plugin that learns from code review. Give him the comments on your PR or MR, and he drafts the replies, fixes the code and turns the comments into rules, so your next PR repeats fewer of them.

> [!NOTE]
> This is an early version. `respond` is ready to try; the pre-PR `check` is [planned](#roadmap).

## Install

```sh
claude plugin marketplace add arekom/mr-feedback
```

Then, from the repo where you want to use it:

```sh
claude plugin install mr-feedback@mr-feedback --scope local
```

`--scope local` turns the plugin on for you in that repo only. The setting goes into `.claude/settings.local.json`, so keep that file out of git.

## Use it

Start a new Claude Code session in the repo and run:

```
/mr-feedback:respond
```

Add the review in whichever form you have it:

| Source | What to give him |
| --- | --- |
| GitHub | A PR number or link, read through the `gh` CLI |
| GitLab and others | Screenshots or pasted comments |

## How it works

1. **Collect.** He puts every comment into the same shape: reviewer, file, line and text.
2. **Respond.** For each one, he quotes it, drafts a one-sentence reply and links the file. He makes the fixes without committing them.
3. **Learn.** He turns the comments into general rules and points out the ones that repeat an existing rule.
4. **Close the round.** Once you've replied to the reviewers, he commits in the groups you choose and logs how many comments were repeats.

### An example

Two reviewers comment on the same test file (made-up project):

> **Lee:** These two tests are the same apart from the input, use it.each.
>
> **Kim:** Same here, this case and the one above only differ by status code, merge them.

Both come down to one rule:

```markdown
## R-002 Merge near-duplicate tests into a table
- status: approved
- seen: 2 (Lee, Kim)
- ignored: 0
- last_seen: 2026-12-10
- check: two or more tests that differ only by input or expected value
- why: shorter tests; a new case is one line
```

## You stay in charge

- **He never posts replies.** You get drafts and send them yourself.
- **He doesn't save or change a rule until you say yes.**
- **One reviewer's taste isn't a convention.** He suggests approving a rule once it has come from two reviewers or two PRs.
- **Rules can expire.** If you keep ignoring a rule, he suggests demoting or retiring it. Add `locked: true` to keep one for good.

## Where the rules live

Rules are plain Markdown files on your machine, outside both this repo and the one under review:

```
~/.claude/review-memory/
└── gitlab.example.com/
    └── acme/
        ├── rules.md          # the whole team
        └── shop/web/
            ├── rules.md      # this repo only
            └── history.md    # one line per review round
```

When two rules conflict, the one closest to the repo wins. Set `MR_FEEDBACK_MEMORY_DIR` to keep the files somewhere else.

## Roadmap

- [x] `respond`, with rules per team and repo, and pruning of ignored rules
- [ ] `check`: compares your diff with the rules before you open a PR. It will warn, never block
- [ ] Fetching comments through other hosts' CLIs, such as `glab`

## Development

Load the plugin straight from a clone:

```sh
git clone https://github.com/arekom/mr-feedback.git
claude --plugin-dir ./mr-feedback/plugins/mr-feedback
```

Check the manifests and run the evals from the repo root:

```sh
claude plugin validate .
claude plugin eval plugins/mr-feedback --runs 1
```

The evals call Claude on your own account. Their test data is made up; please keep real review comments out of this repo.
