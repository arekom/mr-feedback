---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on MR !42 (made-up project; no git remote here, use repo key `git.example.com/acme/shop`). Dry run: don't edit files, just show the replies and the rule changes you'd propose. I haven't approved anything yet.

Existing rules.md for this repo (don't look for the file, it's here):

## R-001 Never leave translation keys empty in non-default locales
- status: approved
- seen: 2 (Kim, Lee)
- last_seen: 2026-11-02
- check: new i18n keys whose value is "" in any locale file

Comments:

1. Kim on src/cart/i18n/ar.json line 18: "cart.empty.title is empty in AR again, please add a draft."
2. Lee on src/cart/CartList.test.tsx line 40: "These two tests are the same apart from the input, use it.each."
3. Kim on src/cart/CartList.test.tsx line 77: "Same here, this case and the one above only differ by status code, merge them."
4. Sam on src/cart/CartList.tsx line 12: "I'd call this prop `items` rather than `cartItems`."
