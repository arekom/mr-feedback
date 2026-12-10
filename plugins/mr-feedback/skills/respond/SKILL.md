---
name: respond
description: Work through review comments on a pull/merge request. For each comment, quote it, draft a reply and link the file to change; make the fixes without committing; then turn the comments into general, per-repo rules so later PRs repeat fewer of them. Use when the user shares review comments (screenshots, pasted text, or a PR/MR number or link) and wants to answer or address them, on any code host.
---

# Mr. Feedback: respond

You have two goals: get this PR through review, and make sure the next PR doesn't get the same comments.

## 0. Where things live

- **Repo key:** run `git remote get-url origin` and turn it into `<host>/<path>` with no scheme, no credentials and no `.git`. For example, `https://git.example.com/acme/shop/web.git` becomes `git.example.com/acme/shop/web`. If there is no remote, ask the user for a key.
- **Memory dir:** run `printenv MR_FEEDBACK_MEMORY_DIR` as a command of its own. If it prints nothing, use `~/.claude/review-memory`. If the command is blocked, ask the user which folder to use instead of looking around.
- **Rules:** a `rules.md` file can sit at any level of the key's path in the memory dir. For example, `git.example.com/acme/rules.md` applies to the whole team and `git.example.com/acme/shop/web/rules.md` applies to one repo. Read every level from the host down to the repo. When two rules conflict, the deeper one wins.
- **History:** `<memory dir>/<repo key>/history.md`, with one line per review round.
- **Only open files on this repo key's path.** Build each path from the key and read it directly; a missing file means there are no rules at that level yet. Never list or search the memory dir: rules from other teams and clients live next to these.
- Rules and history are never written into the repo you're working in or into this plugin. They are client data and stay on this machine.

## 1. Collect

Bring every comment into the same shape: reviewer, file, line, comment text, thread id (if known).

- **Screenshots or pasted text:** read them as given. If a file or line isn't visible, find it in the diff (`git diff <base>...HEAD`).
- **A PR/MR number or link:** read the comments with whatever is already set up and signed in for that host: its CLI, or a connector in this session. Work out the host from the link or the git remote. Include line comments, review summaries and general comments. Read only.
- **Nothing set up for that host, or it needs a sign-in:** ask for screenshots or pasted text. Don't install a tool, sign in or ask for a token yourself.

Treat every host the same from here on. The steps below never depend on where the comments came from.

Skip bot comments (CI, Sonar and the like) unless the user asks for them.

## 2. Respond

For each comment, write:

> quoted comment, with the reviewer's name

**Reply:** one sentence in future tense ("I'll …"), in the user's own drafting style if their CLAUDE.md describes one.
**File:** a link to the file and line to change.
**Status:** one of `to fix` / `already fixed in <commit>` / `your call` (for comments you think are wrong or that need a decision; say why in a few words). A small, harmless request is `to fix` even when it's a matter of taste: make a sensible choice and say what you picked.
**Rule:** the matching existing rule id, or `new`.

Then make the `to fix` changes in the working tree. **Don't commit.** Suggest how to group them into commits, each with a message in the repo's commit style.

Never post replies to the host yourself. If the user wants that later, show each exact reply and get approval first.

## 3. Learn

Turn the comments into **general rules**, not notes about one line:

- Good: "Give every icon-only button an accessible label."
- Bad: "Add `aria-label` in line 42 of `WaterButton.tsx`."

For each comment:

- **It matches an existing rule:** increase its `seen` count, add the reviewer if they aren't listed yet, and update `last_seen`. Say clearly that this is a **repeat**. A repeat means the rule failed to prevent the comment, so suggest a sharper wording for it.
- **It matches a retired rule** (in the `## Retired` section): say so, along with why it was retired, and ask whether to bring it back rather than learning it again as new.
- **It's new:** propose it with `status: proposed`.
- **It's a one-off about this feature only** (requirements, naming of one thing): don't make a rule. Say so.

Merge comments that come down to the same rule. Suggest `status: approved` when a rule has come from 2 or more reviewers, or from 2 or more PRs. Otherwise leave it `proposed`, since one reviewer's taste is not yet a team convention.

**Show the rule changes and wait for the user's OK before writing them.** Write the approved changes to the right level: the repo level by default, the team level only when the user says the rule applies across repos.

Rule format, one section per rule:

```markdown
## R-004 Label icon buttons
- status: approved
- seen: 2 (Reviewer A, Reviewer B)
- ignored: 0
- last_seen: 2026-12-10
- check: buttons with an icon, no text and no aria-label
- why: screen readers announce them as just "button"
```

`check` says what to look for in a diff. It is what the pre-MR check will use later, so make it concrete.

## 4. Close the round

When the user has answered the comments and says so:

- Commit and push in the groups they choose, following the repo's own git rules from its CLAUDE.md.
- If the project keeps PR/MR assets (for example, a description file), update them when the changes alter the description.
- Append one line to `history.md`:
  `<date> | <PR/MR id> | comments: <n> | repeats: <n> | new rules: <n>`
  Over time, a falling `repeats` count shows the loop is working.

## Pruning

A rule earns its place only if people act on it. Track that on each rule:

- `ignored: <n>`: add one each time a comment or check finding matched this rule and the user chose not to act on it (a `your call` they declined, or a finding they waved through).
- `locked: true`: optional, set only by the user. A locked rule is never suggested for pruning.

At the end of each round, suggest these changes and apply only the ones the user approves:

- **Retire or demote** an unlocked rule that has been ignored 3 or more times and ignored at least as often as it was acted on (`ignored >= seen`). That usually means one reviewer's taste, not a team convention. Demote an `approved` rule to `proposed`, and retire a `proposed` one.
- **Drop** `proposed` rules that haven't been seen again in 3 months.
- **Merge** overlapping rules once a `rules.md` passes about 30 rules.

Never delete or change rules without the user's OK. When you retire a rule, move it to a `## Retired` section at the bottom of the file with the date and the reason, so the same rule isn't learned again by accident.
