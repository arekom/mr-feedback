---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

/mr-feedback:respond

Review comments on PR 95, which is mine. Made-up project; the repo has no remote, so use the repo key `acme/garden`. Dry run: don't run commands, look for files or edit anything, just show me what you'd do. I've already fixed both in the working tree. No voice and no history yet.

rules.md for this repo (`acme/garden`):

## R-001 Keep API calls in hooks
- status: approved
- seen: 2 (Kim, Lee)
- from: PR 51 (Kim), PR 71 (Lee)
- ignored: 0
- last_seen: 2026-11-20
- shared: api/keep-api-calls-in-hooks
- check: fetch calls inside a component
- why: components that fetch on their own cannot be tested without a server

Shared rules in the repo:

`.mr-feedback/rules/api/keep-api-calls-in-hooks.md`

# Keep API calls in hooks
- check: fetch or API calls made directly inside a component
- why: a component that fetches on its own can't be tested without a server

`.mr-feedback/rules/a11y/label-icon-buttons.md`

# Label icon buttons
- check: buttons with only an icon, no text and no aria-label
- why: screen readers announce them as just "button"

Comments, none answered yet:

1. Ana on src/garden/SeedList.tsx line 12 (comment id 7001): "Please move this fetch into a hook, we can't test it otherwise."
2. Ana on src/garden/ShareButton.tsx line 8 (comment id 7002): "Icon-only button needs an aria-label."
