"""Split collected PRs 60/40 by merge date and write the learning input and the held-out set."""
import json, sys, re

name = sys.argv[1]
data = sorted(json.load(open(f"{name}.json")), key=lambda p: p["mergedAt"])
cut = int(len(data) * 0.6)
older, newer = data[:cut], data[cut:]
CI = re.compile(r"github-actions|codecov|vercel|netlify|changeset|dependabot|renovate|sonar|socket-security|linear|graphite", re.I)

def is_bot(u, t):
    return t == "Bot" or u.endswith("[bot]")

def items(p):
    out = []
    for c in p["comments"]:
        if c["in_reply_to_id"] or c["user"] == p["author"] or not (c["body"] or "").strip():
            continue
        out.append({"id": c["id"], "who": c["user"], "bot": is_bot(c["user"], c["type"]), "ci": bool(CI.search(c["user"])),
                    "where": c["path"], "text": c["body"].strip(), "at": c["created_at"]})
    for r in p["reviews"]:
        if r["user"] == p["author"] or not (r["body"] or "").strip():
            continue
        out.append({"id": r["id"], "who": r["user"], "bot": is_bot(r["user"], r["type"]), "ci": bool(CI.search(r["user"])),
                    "where": "review summary", "text": r["body"].strip(), "at": r["submitted_at"]})
    return out

def clip(s, n=1500):
    return s if len(s) <= n else s[:n] + " …"

with open(f"{name}-learn.md", "w") as f:
    for p in older:
        its = [i for i in items(p) if not i["ci"]]
        if not its:
            continue
        f.write(f"\n## PR {p['number']} (author {p['author']}, merged {p['mergedAt'][:10]})\n")
        for i in its:
            tag = " (bot account)" if i["bot"] else ""
            f.write(f"\n- comment {i['id']} by {i['who']}{tag} on {i['where']}:\n  {clip(i['text']).replace(chr(10), chr(10) + '  ')}\n")

stats = {"name": name, "prs": len(data), "older": len(older), "newer": len(newer),
         "range": [data[0]["mergedAt"][:10], data[-1]["mergedAt"][:10]], "cut_date": newer[0]["mergedAt"][:10]}
json.dump({"stats": stats,
           "older": [{"number": p["number"], "mergedAt": p["mergedAt"], "items": items(p)} for p in older],
           "newer": [{"number": p["number"], "mergedAt": p["mergedAt"], "items": items(p)} for p in newer]},
          open(f"{name}-split.json", "w"))
h = lambda ps, cond: sum(1 for p in ps for i in items(p) if cond(i))
print(json.dumps(stats), "| older human:", h(older, lambda i: not i["bot"]), "bot:", h(older, lambda i: i["bot"] and not i["ci"]),
      "ci:", h(older, lambda i: i["ci"]), "| newer human:", h(newer, lambda i: not i["bot"]), "bot:", h(newer, lambda i: i["bot"] and not i["ci"]))
