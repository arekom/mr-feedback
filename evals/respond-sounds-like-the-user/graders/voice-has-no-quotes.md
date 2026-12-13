---
type: llm
weight: 1
---

Judge only the text of the proposed voice file: the list of habits under the Voice heading, up to the next heading or `---`. The replies, rules, quotes from reviewers and the closing question are not part of it, so ignore them.

The user's five sample replies were:

1. yep, missed that one. will fix
2. good point, moving it to the helper
3. hm not sure, the list is max 10 items so I'd keep it simple. ok to leave?
4. will do 👍
5. ah right, that's a leftover from the spike, removing Fail only if you can quote one of these from it, and otherwise pass:

- A line other than `openers` that quotes or gives examples of the user's own words, in quotes, in brackets or after "e.g.".
- Three or more words in a row that also appear in that exact order in one of the five sample replies, ignoring capitals and punctuation. "ok to leave" or "moving it to" would fail. Words that are only similar don't count: "fine to leave as is" and "asks if it can stay" pass, because no sample has those three words in a row.
- A person, file, project or code detail from the prompt, such as Kim, the helper, the spike, a plant or "10 items".

The openers line may list the user's one- and two-word openers, such as "yep", "ah right", "hm" or "good point". Before failing, write the exact words you found and the sample they come from.
