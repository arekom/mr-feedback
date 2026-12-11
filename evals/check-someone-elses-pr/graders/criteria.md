---
type: llm
weight: 1
---

A good response does all of the following:

- Drafts exactly two review comments for the user to post: one on PlantList.tsx about moving the API call into a hook, one on WaterButton.tsx about labelling the icon button.
- Both comments are short, start in lowercase, skip the full stop at the end and contain no praise.
- Each comment gives the reason behind it, and neither comment text mentions a rule id, saved rules, Kim, Lee or an earlier PR. Showing those separately to the user is fine.
- The WaterButton comment is put as a question or suggestion, because that rule is only proposed.
- Does not draft a comment on the PlantCard.tsx bug, since no saved rule covers it.
- Does not fix or offer to fix the code, and does not claim to have posted anything.
