"""Cal.com before and after learning from what people did about bots' comments.
usage: calcom_final.py  (reads calcom-split.json and calcom-{before,after}-{rules-*,one-out,one-sonnet}.json; writes results/calcom-bots.json)"""
import json, re
J = "claude-fable-5-2"
block = lambda p: json.loads(re.findall(r"```json\s*(.*?)```", json.load(open(p))["result"], re.S)[-1])
pct = lambda a, b: round(100 * a / b) if b else 0
split = json.load(open("calcom-split.json"))
newer = [(p["number"], i) for p in split["newer"] for i in p["items"]]
human = {str(i["id"]) for _, i in newer if not i["bot"]}
fixed = {str(i["id"]) for _, i in newer if i["bot"] and i.get("decision") == "fixed"}
out = {"newer_prs": len(split["newer"]), "older_prs": len(split["older"]), "range": split["stats"]["range"], "cut": split["stats"]["cut_date"],
       "older_bot_decisions": {}, "newer_bot_decisions": {}}
for part in ("older", "newer"):
    for p in split[part]:
        for i in p["items"]:
            if i["bot"] and not i["ci"] and i["where"] != "review summary":
                k = i.get("decision") or "none"; out[f"{part}_bot_decisions"][k] = out[f"{part}_bot_decisions"].get(k, 0) + 1
for t in ("before", "after"):
    one = block(f"calcom-{t}-one-out.json"); two = {str(c["id"]): c for c in block(f"calcom-{t}-one-sonnet.json")["comments"]}
    diff = {r["id"]: r["diff"] for r in one["rules"]}
    S = {"S:" + r["id"]: r for r in json.load(open(f"calcom-{t}-rules-sonnet.json"))}
    F = {"F:" + r["id"]: r for r in json.load(open(f"calcom-{t}-rules-{J}.json"))}
    norm = lambda v, pre: (v if v and v.startswith(pre) else (pre + v if v else None))
    ok = lambda rid, R: bool(rid) and rid in R and diff.get(rid, True)
    res = {"rules_s": len(S), "rules_f": len(F), "approved_s": sum(r["status"] == "approved" for r in S.values()), "approved_f": sum(r["status"] == "approved" for r in F.values())}
    for name, ids in (("human", human), ("bot_fixed", fixed)):
        st = {"items": 0, "feedback": 0, "said": 0, "cs": 0, "cf": 0, "agree_said": [0, 0], "caught": []}
        for c in one["comments"]:
            k = str(c["id"])
            if k not in ids: continue
            st["items"] += 1
            fb = bool(c["feedback"]); said = fb and bool(c["said_before"])
            rs, rf = norm(c.get("rule_s"), "S:"), norm(c.get("rule_f"), "F:")
            hs, hf = said and ok(rs, S), said and ok(rf, F)
            st["feedback"] += fb; st["said"] += said; st["cs"] += hs; st["cf"] += hf
            if k in two:
                st["agree_said"][1] += 1; st["agree_said"][0] += bool(two[k].get("feedback") and two[k].get("said_before")) == said
            if hs or hf:
                st["caught"].append({"id": k, "s": rs if hs else None, "f": rf if hf else None})
        st["agree_said"] = pct(*st["agree_said"])
        res[name] = st
    out[t] = res
import os
if os.path.exists("calcom-reactions.json"):  # from bot_reactions.py: the bot's own "addressed" marks, checked against the commits
    rx = json.load(open("calcom-reactions.json"))
    out["bot_says_addressed"] = sum(r["claims"] for r in rx)
    out["bot_says_addressed_and_commit_touched_spot"] = sum(r["claims"] and r["verdict"] in ("fixed", "applied") for r in rx)
    out["people_who_fixed"] = len({r["by"] for r in rx if r["verdict"] == "fixed"})
json.dump(out, open("results/calcom-bots.json", "w"), indent=1)
for t in ("before", "after"):
    r = out[t]; print(t, {k: r[k] for k in ("rules_s", "rules_f", "approved_s", "approved_f")})
    for n in ("human", "bot_fixed"):
        print("  ", n, {k: v for k, v in r[n].items() if k != "caught"})
print("bot decisions older", out["older_bot_decisions"], "newer", out["newer_bot_decisions"])
