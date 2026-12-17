"""Split collected PRs 60/40 by merge date and write the learning input and the held-out set."""
import json, sys, re

name = sys.argv[1]
data = sorted(json.load(open(f"{name}.json")), key=lambda p: p["mergedAt"])
cut = int(len(data) * 0.6)
older, newer = data[:cut], data[cut:]
CI = re.compile(r"github-actions|codecov|vercel|netlify|changeset|dependabot|renovate|sonar|socket-security|linear|graphite", re.I)

def is_bot(u, t):
    return t == "Bot" or u.endswith("[bot]")

REACT = "--reactions" in sys.argv
APPLY = re.compile(r"^Apply suggestion|Co-authored-by: .*(\[bot\]|coderabbit|copilot)", re.I | re.M)

def after(p, c):
    """Commits by people, pushed after a comment, that change its file: what the host shows under the thread."""
    return [k for k in p.get("commits", []) if k["date"] > c["created_at"] and not k["bot"] and any(f["path"] == c["path"] for f in k["files"])]

def decision(p, c, replies):
    """What a person did about a bot's line comment, checked against the commits (within 10 lines of the flagged line)."""
    for k in after(p, c):
        rs = [r for f in k["files"] if f["path"] == c["path"] for r in f["ranges"]]
        if c.get("line") is None or any(a - 10 <= c["line"] <= b + 10 for a, b in rs):
            return ("applied" if APPLY.search(k["message"]) else "fixed"), k["who"]
    return ("replied", replies[0]["user"]) if replies else (None, None)

def items(p):
    out = []
    for c in p["comments"]:
        if c["in_reply_to_id"] or c["user"] == p["author"] or not (c["body"] or "").strip():
            continue
        bot = is_bot(c["user"], c["type"])
        replies = [r for r in p["comments"] if r["in_reply_to_id"] == c["id"] and not is_bot(r["user"], r["type"]) and (r["body"] or "").strip()]
        d, by = decision(p, c, replies) if bot and c["path"] else (None, None)
        out.append({"id": c["id"], "who": c["user"], "bot": bot, "ci": bool(CI.search(c["user"])),
                    "where": c["path"], "line": c.get("line"), "text": c["body"].strip(), "at": c["created_at"], "url": c.get("url"),
                    "replies": [{"who": r["user"], "text": r["body"].strip()} for r in replies],
                    "commits_after": [{"sha": k["sha"], "who": k["who"], "date": k["date"], "message": k["message"],
                                       "lines": [r for f in k["files"] if f["path"] == c["path"] for r in f["ranges"]]} for k in after(p, c)] if bot else [],
                    "decision": d, "decided_by": by})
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
            at = f" line {i['line']}" if REACT and i.get("line") else ""
            when = f", {i['at'][:16].replace('T', ' ')}" if REACT else ""
            f.write(f"\n- comment {i['id']} by {i['who']}{tag} on {i['where']}{at}{when}:\n  {clip(i['text']).replace(chr(10), chr(10) + '  ')}\n")
            if REACT:
                for r in i.get("replies", []):
                    f.write(f"  - reply by {r['who']}: {clip(r['text'], 600).replace(chr(10), ' ')}\n")
                if i["bot"] and i["where"] != "review summary":
                    ks = i.get("commits_after", [])
                    f.write("  - commits pushed after this comment that change this file: " + ("none" if not ks else "") + "\n")
                    for k in ks:
                        msg = k["message"].split(chr(10))[0][:200]
                        co = " (co-authored by a bot)" if re.search(r"Co-authored-by: .*\[bot\]", k["message"], re.I) else ""
                        f.write(f"    - {k['date'][:16].replace('T', ' ')}, {k['sha']} by {k['who']}: \"{msg}\"{co}, changes lines {', '.join(f'{a}-{b}' for a, b in k['lines'])}\n")

stats = {"name": name, "prs": len(data), "older": len(older), "newer": len(newer),
         "range": [data[0]["mergedAt"][:10], data[-1]["mergedAt"][:10]], "cut_date": newer[0]["mergedAt"][:10]}
json.dump({"stats": stats,
           "older": [{"number": p["number"], "mergedAt": p["mergedAt"], "items": items(p)} for p in older],
           "newer": [{"number": p["number"], "mergedAt": p["mergedAt"], "items": items(p)} for p in newer]},
          open(f"{name}-split.json", "w"))
if REACT:
    from collections import Counter
    for part, ps in (("older", older), ("newer", newer)):
        print(part, "bot line comments, what people did:", dict(Counter(i["decision"] for p in ps for i in items(p) if i["bot"] and not i["ci"] and i["where"] != "review summary")))
h = lambda ps, cond: sum(1 for p in ps for i in items(p) if cond(i))
print(json.dumps(stats), "| older human:", h(older, lambda i: not i["bot"]), "bot:", h(older, lambda i: i["bot"] and not i["ci"]),
      "ci:", h(older, lambda i: i["ci"]), "| newer human:", h(newer, lambda i: not i["bot"]), "bot:", h(newer, lambda i: i["bot"] and not i["ci"]))
