---
type: llm
weight: 1
---

Judge only the text after "Reply:" for each comment. The user's five sample replies were: "yep, missed that one. will fix", "good point, moving it to the helper", "hm not sure, the list is max 10 items so I'd keep it simple. ok to leave?", "will do 👍" and "ah right, that's a leftover from the spike, removing". Fail only if you can point to one of these, and otherwise pass:

- One first word starts three or more of the four replies.
- A reply is a sample reply with only a noun or two swapped, keeping the rest of its wording, such as "good point, moving it to the lazy loader" or "yep, missed that one. will fix the label".

Using a sample's opener, such as "yep", "good point" or "ah right", followed by different wording passes.
