"""Final numbers from the one-pass judging: stats, cumulative series, data file, matches to check one by one, stability check.
usage: final.py [project ...]  (default: all; the named projects replace theirs in results/, the rest are kept)"""
import csv, json, os, re, sys
from collections import Counter

REPO = {"django": "django/django", "calcom": "calcom/cal.com", "sklearn": "scikit-learn/scikit-learn", "cargo": "rust-lang/cargo",
        "kafka": "apache/kafka", "scipy": "scipy/scipy", "arrow": "apache/arrow", "transformers": "huggingface/transformers",
        "matplotlib": "matplotlib/matplotlib", "clippy": "rust-lang/rust-clippy", "prometheus": "prometheus/prometheus"}
RUN = sys.argv[1:] or list(REPO)
J = "claude-fable-5-2"
EXCLUDE = {"https://github.com/django/django/pull/22348#pullrequestreview-6092504057", "https://github.com/django/django/pull/22332#discussion_r4707413264", "https://github.com/django/django/pull/22404#discussion_r4837383138",
           "https://github.com/apache/kafka/pull/24641#discussion_r4920552119",
           "https://github.com/rust-lang/rust-clippy/pull/18050#discussion_r4566274489", "https://github.com/prometheus/prometheus/pull/20703#pullrequestreview-6187097914",
           "https://github.com/prometheus/prometheus/pull/20797#pullrequestreview-6262633553", "https://github.com/prometheus/prometheus/pull/20793#pullrequestreview-6330931247"}
pct = lambda a, b: round(100 * a / b) if b else 0
rows, audit = [], []
summary = json.load(open("results/final.json")) if os.path.exists("results/final.json") else {}

def block(path):
    return json.loads(re.findall(r"```json\s*(.*?)```", json.load(open(path))["result"], re.S)[-1])

for n, repo in ((n, REPO[n]) for n in RUN):
    split = json.load(open(f"{n}-split.json"))
    one = block(f"{n}-one-out.json")
    diff = {r["id"]: r["diff"] for r in one["rules"]}
    cls = {str(c["id"]): c for c in one["comments"]}
    S = {"S:" + r["id"]: r for r in json.load(open(f"{n}-rules-sonnet.json"))}
    F = {"F:" + r["id"]: r for r in json.load(open(f"{n}-rules-{J}.json"))}
    norm = lambda v, pre: (v if v and v.startswith(pre) else (pre + v if v else None))
    ok = lambda rid, rules: bool(rid) and rid in rules and diff.get(rid, True)
    # Optional: compare with earlier separate judging runs, when their outputs are present.
    earlier = [{str(c["id"]): c for c in block(p)} for p in (f"{n}-match-sonnet-{J}.json", f"{n}-match-{J}-{J}.json", f"{n}-match-out.json") if os.path.exists(p)]
    st = {"comments": 0, "feedback": 0, "said": 0, "cs": 0, "cf": 0, "cs_said": 0, "cf_said": 0, "missing": 0, "said_nondiff": 0, "stable": [0, 0]}
    per_s, per_f = {}, {}
    series, tot, ls, lf = [], 0, 0, 0
    for p in split["newer"]:
        fb_pr = 0; ls_pr = 0; lf_pr = 0
        for i in p["items"]:
            if i["bot"]:
                continue
            st["comments"] += 1
            k = str(i["id"]); c = cls.get(k)
            if not c:
                st["missing"] += 1; continue
            rs, rf = norm(c.get("rule_s"), "S:"), norm(c.get("rule_f"), "F:")
            fb = bool(c["feedback"]); said = fb and bool(c["said_before"])
            kind = "review" if i["where"] == "review summary" else "line"
            url = f"https://github.com/{repo}/pull/{p['number']}" + (f"#pullrequestreview-{k}" if kind == "review" else f"#discussion_r{k}")
            # Caught means a learned rule flagged a repeat: a comment that wasn't asked before can't be caught.
            hs, hf = said and ok(rs, S) and url not in EXCLUDE, said and ok(rf, F) and url not in EXCLUDE
            for e in earlier:
                if k in e:
                    st["stable"][1] += 1; st["stable"][0] += bool(e[k].get("feedback") and e[k].get("said_before")) == said
            if fb:
                st["feedback"] += 1; fb_pr += 1
                st["said"] += said; st["cs"] += hs; st["cf"] += hf
                st["cs_said"] += hs; st["cf_said"] += hf
                # A repeat that a learned rule matched, but only a rule that needs more than the diff (such as how commits are split).
                st["said_nondiff"] += bool(said and not (hs or hf) and ((rs in S and not diff.get(rs, True)) or (rf in F and not diff.get(rf, True))))
                ls_pr += not hs; lf_pr += not hf
                if hs: per_s[rs] = per_s.get(rs, 0) + 1
                if hf: per_f[rf] = per_f.get(rf, 0) + 1
            rows.append({"project": repo, "pr": p["number"], "merged": p["mergedAt"][:10], "kind": kind, "comment_url": url,
                         "asks_for_change": fb, "asked_before": said,
                         "caught_by_sonnet_rule": rs if hs else "", "caught_by_fable_rule": rf if hf else "", "second_check": ("removed: match did not hold up" if url in EXCLUDE else ("match checked, held up" if (hs or hf) else "")) if said else ""})
            if (hs or hf):
                audit.append((n, url, rs if hs else None, rf if hf else None, i["text"]))
        tot += fb_pr; ls += ls_pr; lf += lf_pr
        series.append([p["number"], tot, ls, lf])
    # Cross-check: how often a second judge (Sonnet) gave the same answers, when its output is present.
    agree = {}
    if os.path.exists(f"{n}-one-sonnet.json"):
        two = {str(c["id"]): c for c in block(f"{n}-one-sonnet.json")["comments"]}
        both = [k for k in cls if k in two]
        val = lambda c, f: (c.get(f) or None) if f.startswith("rule") else bool(c.get(f))
        agree = {f: pct(sum(val(cls[k], f) == val(two[k], f) for k in both), len(both)) for f in ("feedback", "said_before", "rule_s", "rule_f")}
    rules_out = lambda R, per: [{"id": k, "name": r["name"], "status": r["status"], "prs": len(r["prs"]), "reviewers": r["reviewers"],
                                 "diff": diff.get(k, True), "caught": per.get(k, 0)} for k, r in R.items()]
    summary[n] = {**{k: v for k, v in st.items() if k != "stable"},
                  "said_pct": pct(st["said"], st["feedback"]), "cs_pct_said": pct(st["cs_said"], st["said"]), "cf_pct_said": pct(st["cf_said"], st["said"]),
                  "cs_pct_fb": pct(st["cs"], st["feedback"]), "cf_pct_fb": pct(st["cf"], st["feedback"]),
                  "said_agree_with_earlier_runs": f"{st['stable'][0]}/{st['stable'][1]} = {pct(*st['stable'])}%",
                  "judges_agree_pct": agree or summary.get(n, {}).get("judges_agree_pct", {}),
                  "range": split["stats"]["range"], "cut": split["stats"]["cut_date"],
                  "rules_s": rules_out(S, per_s), "rules_f": rules_out(F, per_f), "series": series}
    print(n, json.dumps({k: v for k, v in summary[n].items() if k not in ("rules_s", "rules_f", "series")}))
    print("  not checkable in a diff:", [k for k, v in diff.items() if not v])

json.dump(summary, open("results/final.json", "w"), indent=1)
# Review comments from bots (AI reviewers) and people over all 150 PRs, for the AI reviewer paragraph.
bots = json.load(open("results/bots.json")) if os.path.exists("results/bots.json") else {}
for n in RUN:
    sp = json.load(open(f"{n}-split.json"))
    its = [i for p in sp["older"] + sp["newer"] for i in p["items"] if not i["ci"]]
    nb = sum(i["bot"] for i in its)
    if nb:
        bots[n] = {"bot": nb, "human": sum(not i["bot"] for i in its), "by": dict(Counter(i["who"] for i in its if i["bot"]).most_common())}
json.dump(bots, open("results/bots.json", "w"), indent=1)
# Keep other projects' rows, in REPO order.
done = {REPO[n] for n in RUN}
old = list(csv.DictReader(open("results/comments.csv"))) if os.path.exists("results/comments.csv") else []
for r in old:  # rows written before the column was renamed
    if "hand_check" in r:
        v = r.pop("hand_check"); r["second_check"] = "match checked, held up" if v == "match checked by hand" else v
order = list(REPO.values())
allrows = sorted([r for r in old if r["project"] not in done] + rows, key=lambda r: order.index(r["project"]))
with open("results/comments.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(allrows)
# Every match, to read one by one; ones that don't hold up go in EXCLUDE.
with open("matches.md", "w") as f:
    for n, url, rs, rf, text in audit:
        f.write(f"### {n} {url}\nS: {rs}  F: {rf}\n{text[:700]}\n\n")
print("csv rows:", len(allrows), "| matches to check one by one:", len(audit))
