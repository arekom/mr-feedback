# Contributing to Mr. Feedback

Thanks for helping. Mr. Feedback is small, and most changes are a few sentences in a skill plus an eval that shows they work. If you're looking for somewhere to start, see the issues labelled [good first issue](https://github.com/arekom/mr-feedback/labels/good%20first%20issue).

For anything bigger than a small fix, open an issue first, so we can agree on the behaviour before you write it.

## How it's built

Mr. Feedback has no code. It's three skills, each a Markdown file of plain instructions that Claude Code or Codex follows:

- `plugins/mr-feedback/skills/respond/SKILL.md` drafts replies to review comments, makes the fixes and learns rules from them.
- `plugins/mr-feedback/skills/check/SKILL.md` checks a branch against the saved rules.
- `plugins/mr-feedback/skills/rules/SKILL.md` shows and changes the saved rules.

Other files:

- `evals/` has one folder per test scenario. They sit outside the plugin folder because Claude's plugin directory checks every file inside it.
- `scripts/check-plugin.sh` runs free checks that CI also runs on every PR.
- `scripts/eval.sh` runs the evals.
- `GUARANTEES.md` lists what the skills must never do.
- `docs/` is the website.

## Try your change

Fork and clone the repo, then start Claude Code in any project with your copy of the plugin loaded:

    claude --plugin-dir /path/to/mr-feedback/plugins/mr-feedback

Then run the commands as usual, such as `/mr-feedback:rules`.

## Writing skill text

- **Plain instructions only.** No code blocks, shell commands, command-line options or settings file names. Say what to do, and Claude works out the commands for the user's setup. `scripts/check-plugin.sh` catches most slips.
- **No web addresses,** including file names that look like one. Claude's plugin directory reads `notes.md` or `Orders.ts` as a link (`.md` and `.ts` are real domain endings) and refuses the version. Write "a Markdown file called notes" instead.
- **Match the voice around it.** Short sentences, plain words, one idea per paragraph. Put a new paragraph next to the ones it belongs with rather than at the end.
- **Work with any code host.** Don't assume GitHub, GitLab or any other host. Say what to do, such as "read the comments with whatever is set up for that host".
- **Keep to the guarantees.** Read `GUARANTEES.md` before changing what a skill writes, posts or reads. A change that breaks one of those promises won't be merged.

## Evals

Each folder in `evals/` is one scenario:

- `prompt.md` holds the command, a made-up project with its rules and review comments, and front matter for the run (turns, allowed tools).
- `graders/` holds one Markdown file per thing to judge. Each one starts with front matter (`type: llm`, `weight: 1`), then a single sentence beginning "Judge only this point about the response:".

To add one, copy the closest existing folder and change it. Keep one point per grader, so a failure says exactly what went wrong. Test the behaviour you want, and also a near miss it should leave alone. Projects, people and PR numbers are always made up. Never put real review comments, client names or private code in evals, issues or examples.

If what you're testing depends on today's date, put a fixed date in the prompt, such as "Today is 2026-12-14.", so the eval doesn't start failing as time passes.

To run them, you need Claude Code installed and signed in:

- One run of every eval: `./scripts/eval.sh --runs 1 --ablation none`
- Any option after it goes to `claude plugin eval`. Run `claude plugin eval --help` to see how to pick one scenario.
- Also run `claude plugin validate .` from the repo root.

Evals use your own Claude usage. Running only the scenarios your change touches, plus the one you added, is fine. Mention in the PR which ones you ran.

## Before opening a PR

1. Run `scripts/check-plugin.sh`. It must print no problems.
2. Run the evals your change touches.
3. Add a line about your change to `CHANGELOG.md`, under a `## Unreleased` heading at the top (add the heading if it isn't there). Write it for users: what changes for them, not how.
4. If your change affects what users see, update every page that describes it in the same PR: `README.md`, `plugins/mr-feedback/README.md`, the docs page (`docs/docs/index.html`) and the landing page (`docs/index.html`). If it changes what's read, saved or posted, update `docs/privacy.html` and `SECURITY.md` too. Search for the old wording, since the same thing is often described in several places.
5. Don't change the version numbers. They're set when a release goes out.

In the PR, say what you changed, why, and which evals you ran.

## Releases

Before a release, compare each line under `## Unreleased` with the pages listed above and fix anything out of date.

The maintainer bundles merged changes into a release, sets the version in both manifests and the changelog, and submits it to Claude's plugin directory. The directory reviews each version, so a merged change can take a day or two to reach users.

## Security

Please don't report security problems in a public issue. See [SECURITY.md](SECURITY.md) for how to report them privately.
