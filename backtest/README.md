# Backtest

The numbers on the [use cases](https://arekom.github.io/mr-feedback/use-cases/) pages come from here. They answer one question: if a team had used Mr. Feedback, how many of the changes reviewers asked for would `check` have caught before review?

## Which projects

`sample.sh` counted the line comments in the last 25 merged PRs of 73 big projects. We took the 9 with the most from people, among those with at least 3 different reviewers, plus Django, our first pick. The full list and counts are in `results/sampling.md`. Cal.com, a project where AI reviewers write most comments, was also run to see what happens to bot comments; it isn't one of the 10. See "Cal.com: learning from what people do about bots" below.

## What it does

1. **Read.** `collect.py` reads a project's last 150 merged PRs and their review comments through the GitHub CLI, read only.
2. **Split.** `prep.py` splits them by merge date: the older 90 to learn from, the newer 60 to test on. It leaves out comments by the PR's author, replies inside a thread, and CI bots.
3. **Learn.** `learn.sh` runs Mr. Feedback's `respond` skill from this repo's `plugins/mr-feedback`, in "learn from past PRs" mode, over the older 90. It runs as a dry run with only file-reading tools, so it can't post, push or save. We ran it once on Sonnet and once on Fable. `match.py` takes the rules out of each run.
4. **Judge.** `one.py` and `one-prompt.md` give one judge, Fable, both models' rules, the older comments and the newer comments. It reads each newer comment once and says whether it asks for a change, whether a person made the same kind of point on an older PR, and which rule from each model would have flagged it in the diff. It also marks rules that need more than the diff, such as the PR description or the commits, so they don't count. A second judge, Sonnet, answers the same questions, to measure how much the verdicts depend on the judge.
5. **Count.** `final.py` turns the verdicts into the numbers, the data file and `matches.md`, a list of every match to read one by one.

Claude then read every match again, one at a time, in a separate pass from the judges: 143 in all. No person has checked them yet. Eight didn't hold up and are listed in `EXCLUDE` in `final.py`, so they don't count.

## Results

- `results/final.json`: the numbers per project, how often the two judges agreed, the rules each model learned and how many requests each caught.
- `results/comments.csv`: one row per comment people left on the newer PRs, with its GitHub link and every verdict. No comment text and no usernames.
- `results/bots.json`: review comments by bots and by people over all 150 PRs, where bots commented.
- `results/sampling.md`: how the 10 projects were picked.
- `results/calcom-bots.json`: the Cal.com run below.

## Run it again

From this folder, with the GitHub CLI and Claude Code signed in:

```sh
bash collect-prep.sh django django/django
bash run.sh django github.com/django/django
python3 final.py django
python3 pages.py
python3 og.py
```

`collect-prep.sh` runs `collect.py` and `prep.py`. `run.sh` runs both learning runs and both judges. `final.py` takes the short names in `REPO` at its top and keeps the other projects' results. `pages.py` writes the pages in `docs/use-cases/` for the projects in `projects.json`, and `og.py` draws their link previews with Google Chrome.

Models don't answer the same way twice, so a rerun gives close, not identical, numbers. Run on 17 December 2026 with the plugin as of commit `32908e8`.

## Cal.com: learning from what people do about bots

[PR #61](https://github.com/arekom/mr-feedback/pull/61) lets `respond` count a person's decision about a bot's comment as that person's feedback: a fix they pushed at the flagged spot, or a reply saying why not. Cal.com was run before and after that change on the same 150 PRs (1 April to 13 November 2026):

- `bot_reactions.py calcom/cal.com 150 out.json` checks every bot line comment against the PR's commits. 26 of 66 got a person's later commit within 10 lines of the flagged spot, from 19 different people. 2 more only applied the bot's suggested code, 6 got a reply and 32 got nothing. CodeRabbit marked 18 as addressed; a commit touched the spot in 15.
- `collect.py ... --commits` also saves those PRs' commits, and `prep.py calcom --reactions` puts each thread's replies and the commits after it into the learning input, as the host would show them.
- `learn.sh` ran with `PLUGIN` set to main's plugin (`TAG=-before`) and to #61's (`TAG=-after`), on both models. `one.py calcom <rules S> <rules F> <out> --bots` with `one-bots-prompt.md` also asks the judges about the bot points people fixed on the newer PRs. `calcom_final.py` writes `results/calcom-bots.json`.

Results:

- **More rules.** Fable kept 8 rules instead of 4, with 3 approved instead of 1. Sonnet kept 6 instead of 5, with 4 approved instead of 2.
- **No more catches yet.**
  - People fixed 20 bot points on the newer 60 PRs, but only 1 had come up before, and no rule caught it.
  - On requests from people, both before and after caught 1 repeat. The judges counted 3 repeats in the "before" run and 5 in the "after" run: the same comments, judged twice.
  - Cal.com has few requests from people to learn from: 27 comments on the older 90 PRs.
- **Rules stayed clean.** No rule took the bot's words, and both runs ignored the instructions hidden in bot comments.

## Limits

- It assumes the author ran `check` and fixed what it flagged.
- The verdicts are a model's judgment, checked by a second model and by a second read of every match. The judges agreed least on whether a request had been asked before: 87% on Kafka, 91 to 99% elsewhere.
- Rules about how commits are split or described don't count, though `check` reads the commits. On Cargo, 10 repeats were of that kind.
- It's one learning run per model per project.
- A fix that copies a bot's suggested code by hand, without the host's apply-suggestion commit, counts as the person's own fix in the Cal.com run, because the learning input shows which lines a commit changed but not what it changed to.
- 150 PRs is two weeks to three and a half months of a project's history, depending on how busy it is.
- Some reviewers post text drafted by AI tools under their own name. Those count as the person's.
