---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Learn from PR 95, Ana's PR, already merged (made-up project; the repo has no remote, so use the repo key `acme/garden`). Today is 2026-12-16. Dry run: don't edit files, just show the rule changes you'd propose. There are no rules, history or voice yet.

What the host shows for PR 95. Leaf Reviewer is an AI code review app. No commits were pushed after the bot's comments.

1. Thread t1, Leaf Reviewer (@leaf-reviewer[bot]) on src/shop/Price.ts line 8: "Use a decimal type for money to avoid rounding errors."
   Reply from Ana (@ana-k): "We keep money as integer cents on purpose, everywhere in this codebase. Decimals broke our tax totals before."
2. Thread t2, Leaf Reviewer (@leaf-reviewer[bot]) on scripts/seed.ts line 3: "Add error handling around this file read."
   Reply from Ana (@ana-k): "Not needed, this is a one-time local script."
3. Thread t3, Leaf Reviewer (@leaf-reviewer[bot]) on src/shop/Cart.ts line 40: "Consider memoizing this selector."
   Reply from Ana (@ana-k): "thanks"
