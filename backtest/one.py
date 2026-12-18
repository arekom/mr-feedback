"""One-pass judging input: both rule sets, older comments, newer comments."""
import json, sys
n = sys.argv[1]
BOTS = "--bots" in sys.argv  # also: what people did about bots' comments (for repos reviewed mostly by bots)
split = json.load(open(f"{n}-split.json"))
S = json.load(open(sys.argv[2] if len(sys.argv) > 3 and not sys.argv[2].startswith("--") else f"{n}-rules-sonnet.json"))
F = json.load(open(sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else f"{n}-rules-claude-fable-5-2.json"))
out = sys.argv[4] if len(sys.argv) > 4 and not sys.argv[4].startswith("--") else f"{n}-one.md"
clip = lambda s, k: s if len(s) <= k else s[:k] + " …"
with open(out, "w") as f:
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
    if BOTS:
        f.write("\n# Points an AI reviewer flagged on the older PRs that a person acted on\n\n")
        for p in split["older"]:
            for i in p["items"]:
                if i["bot"] and i.get("decision") in ("fixed", "replied"):
                    what = "fixed in a later commit" if i["decision"] == "fixed" else "answered: " + clip(i["replies"][0]["text"], 200).replace(chr(10), " ")
                    f.write(f"- PR {p['number']}, {what}. The bot said: {clip(i['text'], 300).replace(chr(10), ' ')}\n")
        f.write("\n# Points an AI reviewer flagged on the newer PRs that a person then fixed in a later commit (classify each)\n\n")
        for p in split["newer"]:
            for i in p["items"]:
                if i["bot"] and i.get("decision") == "fixed":
                    f.write(f"- id {i['id']}, PR {p['number']}, on {i['where']}: {clip(i['text'], 700).replace(chr(10), ' ')}\n")
