Read the file `ONEFILE` in the current folder, in parts with offset and limit until its last line. It has two rule sets that two models learned from a project's older PRs (ids prefixed S: and F:), the comments people made on those older PRs, and the comments people made on newer PRs.

First, for every rule in both sets, decide "diff": true if its check can be applied by reading the code diff alone, false if it needs the PR description, CI results, other comments or the PR's state.

Then classify every comment in the last part. Be strict and literal; when unsure, say false or null. Judge each comment once, the same way whatever the rules say:
- "feedback": true if it asks for or suggests a change to the code, tests or docs. False for questions only asking for information, approvals, thanks, status notes and chat.
- "said_before": true only if a feedback comment makes the same general point that a person made in at least one comment on the older PRs (the same convention or kind of problem, not just the same topic). Decide this from the older comments only, never from the rules.
- "rule_s": the id of one rule from set S whose check, applied to this PR's diff before review, would have flagged what the comment asks for; otherwise null. Only for feedback comments.
- "rule_f": the same for set F.

Reply with only one fenced block tagged json: {"rules": [{"id", "diff"}], "comments": [{"id", "feedback", "said_before", "rule_s", "rule_f"}]}, with every rule and every comment in the last part, in order.
