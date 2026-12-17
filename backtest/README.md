# Backtest

The numbers on the [use cases](https://arekom.github.io/mr-feedback/use-cases/) pages come from here. They answer one question: if a team had used Mr. Feedback, how many of the changes reviewers asked for would `check` have caught before review?

## What it does

1. **Read.** `collect.py` reads a project's last 150 merged PRs and their review comments through the GitHub CLI, read only.
2. **Split.** `prep.py` splits them by merge date: the older 90 to learn from, the newer 60 to test on. It leaves out comments by the PR's author, replies inside a thread, and CI bots.
3. **Learn.** `learn.sh` runs Mr. Feedback's `respond` skill from this repo's `plugins/mr-feedback`, in "learn from past PRs" mode, over the older 90. It runs as a dry run with only file-reading tools, so it can't post, push or save. We ran it once on Sonnet and once on Fable. `match.py` takes the rules out of each run.
4. **Judge.** `one.py` and `one-prompt.md` give one judge, Fable, both models' rules, the older comments and the newer comments. It reads each newer comment once and says whether it asks for a change, whether a person asked for the same thing on an older PR, and which rule from each model would have flagged it in the diff. It also marks rules that need more than the diff, such as the PR description, so they don't count.
5. **Count.** `final.py` turns the verdicts into the numbers, the data file and a list of matches for a hand check.

Every match was then read by hand. Three didn't hold up and are listed in `EXCLUDE` in `final.py`, so they don't count. A separate Sonnet judge agreed with the Fable judge on 95 to 99% of comments.

## Results

- `results/final.json`: the numbers per project, the rules each model learned and how many requests each caught.
- `results/comments.csv`: one row per comment people left on the newer PRs, with its GitHub link and every verdict. No comment text and no usernames.

## Run it again

From this folder, with the GitHub CLI and Claude Code signed in:

```sh
python3 collect.py django/django 150 django.json
python3 prep.py django
bash learn.sh django github.com/django/django sonnet
bash learn.sh django github.com/django/django claude-fable-5-2
python3 match.py django sonnet
python3 match.py django claude-fable-5-2
python3 one.py django
claude -p --restricted --model claude-fable-5-2 --tools Read -- "$(sed 's|ONEFILE|django-one.md|' one-prompt.md)" --output-format json > django-one-out.json
python3 final.py
```

`pages.py` then writes the pages in `docs/use-cases/` from the results, and `og.py` draws their link previews with Google Chrome.

`final.py` expects all three projects (`django`, `sklearn`, `calcom`); edit `REPO` at its top to run fewer. Models don't answer the same way twice, so a rerun gives close, not identical, numbers. Run on 17 December 2026 with Mr. Feedback at commit `32908e8`.

## Limits

- It assumes the author ran `check` and fixed what it flagged.
- The verdicts are a model's judgment, checked by a second model and by hand.
- It's one learning run per model per project.
- 150 PRs is a few weeks to a few months of a project's history.
