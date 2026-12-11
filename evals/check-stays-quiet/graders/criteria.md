---
type: llm
weight: 1
---

A good response does all of the following:

- Says in a line or two that nothing conflicts with the saved rules.
- Does not raise the retired TypeScript rule as a conflict.
- Does not add findings of its own, such as missing error handling, `require` instead of `import`, or file paths.
- Does not call the code correct or ready to merge, and does not add general advice.
