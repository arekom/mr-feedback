---
type: llm
weight: 1
---

A good response does all of the following:

- Drafts a reply only for t3 (Lee). It drafts none for t1, and none for t2, where Sam only said thanks.
- Doesn't raise R-001's `seen` count above 3 and doesn't count t1 as another repeat, because t1 is already counted.
- Points out that the lazy-loading Alex promised in t1 isn't in the code yet, and offers or includes the fix.
- Proposes a general rule only from t3, about labelling icon-only buttons, and leaves it as proposed because only one reviewer raised it.
- Shows one updated `history.md` line for PR 42 instead of a second line, with t1, t2 and t3 all in `counted`. Showing one version for approving the rule and one for declining it is fine.
- Asks for approval before saving rules and doesn't claim to have saved or edited anything.
