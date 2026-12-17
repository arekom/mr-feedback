"""One-pass judging input: both rule sets, older comments, newer comments."""
import json, sys
n = sys.argv[1]
split = json.load(open(f"{n}-split.json"))
S = json.load(open(f"{n}-rules-sonnet.json")); F = json.load(open(f"{n}-rules-claude-fable-5-2.json"))
clip = lambda s, k: s if len(s) <= k else s[:k] + " …"
with open(f"{n}-one.md", "w") as f:
    f.write("# Rule set S (learned by one model)\n\n")
    for r in S: f.write(f"- S:{r['id']} {r['name']}: check: {r['check']}\n")
    f.write("\n# Rule set F (learned by another model)\n\n")
    for r in F: f.write(f"- F:{r['id']} {r['name']}: check: {r['check']}\n")
    f.write("\n# Comments people made on the older PRs\n\n")
    for p in split["older"]:
        for i in p["items"]:
            if not i["bot"]: f.write(f"- PR {p['number']}: {clip(i['text'], 300).replace(chr(10), ' ')}\n")
    f.write("\n# Comments people made on the newer PRs (classify each)\n\n")
    for p in split["newer"]:
        for i in p["items"]:
            if not i["bot"]: f.write(f"- id {i['id']}, PR {p['number']}, on {i['where']}: {clip(i['text'], 700).replace(chr(10), ' ')}\n")
