"""Build the matching input for one repo: learned rules, earlier human comments, held-out human comments."""
import json, re, sys

name, L = sys.argv[1], sys.argv[2]
split = json.load(open(f"{name}-split.json"))
out = json.load(open(f"{name}-learn-{L}.json"))["result"]
blocks = re.findall(r"```json\s*(.*?)```", out, re.S)
rules = json.loads(blocks[-1]) if blocks else []
json.dump(rules, open(f"{name}-rules-{L}.json", "w"), indent=1)
clip = lambda s, n: s if len(s) <= n else s[:n] + " …"
with open(f"{name}-match-{L}.md", "w") as f:
    f.write("# Rules Mr. Feedback learned from the older PRs\n\n")
    for r in rules:
        f.write(f"- {r['id']} {r['name']} ({r['status']}): check: {r['check']}\n")
    f.write("\n# Comments people made on the older PRs\n\n")
    for p in split["older"]:
        for i in p["items"]:
            if not i["bot"]:
                f.write(f"- PR {p['number']}: {clip(i['text'], 300).replace(chr(10), ' ')}\n")
    f.write("\n# Comments people made on the newer PRs (classify each)\n\n")
    for p in split["newer"]:
        for i in p["items"]:
            if not i["bot"]:
                f.write(f"- id {i['id']}, PR {p['number']}, on {i['where']}: {clip(i['text'], 700).replace(chr(10), ' ')}\n")
print(name, "rules:", len(rules))
