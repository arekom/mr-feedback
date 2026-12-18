"""How do people react to AI reviewer comments? Read-only, via gh.

usage: bot_reactions.py owner/repo N out.json

For each top-level line comment by a bot in the last N merged PRs, it records
what the people did, checked against the commits rather than the bot's word:

  fixed     a person's later commit on the PR changed the flagged file within
            LINES lines of the flagged line, and it isn't the bot's own suggestion
  applied   the same, but the commit applied the bot's suggestion (GitHub's
            "Apply suggestion" commit, or the bot as co-author); the code then
            is the bot's, so it's weaker evidence
  replied   no such commit, but a person replied in the thread
  none      no such commit and no reply from a person

"claims" counts the bot's own "Addressed in commit" mark, to compare.
"""
import json, re, subprocess, sys
from collections import Counter

LINES = 10
repo, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]


def gh(path):
    r = subprocess.run(["gh", "api", path, "--paginate"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)
    return json.loads(r.stdout.replace("]\n[", ",").replace("][", ","))


is_bot = lambda u: (u or {}).get("type") == "Bot" or (u or {}).get("login", "").endswith("[bot]")


def hunks(patch):
    """New-file line ranges a patch touches."""
    for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", patch or "", re.M):
        a = int(m.group(1)); yield a, a + max(int(m.group(2) or 1), 1) - 1


prs = json.loads(subprocess.run(["gh", "pr", "list", "-R", repo, "--state", "merged", "--limit", str(n), "--json", "number"],
                                capture_output=True, text=True, check=True).stdout)
rows, commit_cache = [], {}
for i, p in enumerate(prs):
    num = p["number"]
    cs = gh(f"repos/{repo}/pulls/{num}/comments?per_page=100")
    tops = [c for c in cs if is_bot(c["user"]) and not c.get("in_reply_to_id") and c.get("path")]
    print(f"{i+1}/{len(prs)} #{num}: {len(tops)} bot line comments", file=sys.stderr)
    if not tops:
        continue
    commits = gh(f"repos/{repo}/pulls/{num}/commits?per_page=100")
    for t in tops:
        line = t.get("line") or t.get("original_line")
        later = [c for c in commits if c["commit"]["committer"]["date"] > t["created_at"]]
        hit = None
        for c in later:
            sha = c["sha"]
            if sha not in commit_cache:
                commit_cache[sha] = gh(f"repos/{repo}/commits/{sha}")
            full = commit_cache[sha]
            if is_bot(c.get("author")) and is_bot(c.get("committer")):
                continue
            for f in full.get("files", []):
                if f["filename"] != t["path"]:
                    continue
                if line is None or any(a - LINES <= line <= b + LINES for a, b in hunks(f.get("patch"))):
                    msg = c["commit"]["message"]
                    bot_code = bool(re.search(r"^Apply suggestion|Co-authored-by: .*(\[bot\]|coderabbit|copilot)", msg, re.I | re.M))
                    hit = ("applied" if bot_code else "fixed", (c.get("author") or {}).get("login") or c["commit"]["author"]["name"])
                    break
            if hit:
                break
        replies = [c for c in cs if c.get("in_reply_to_id") == t["id"] and not is_bot(c["user"])]
        verdict = hit[0] if hit else ("replied" if replies else "none")
        rows.append({"pr": num, "bot": t["user"]["login"], "path": t["path"], "line": line, "url": t["html_url"],
                     "verdict": verdict, "by": hit[1] if hit else (replies[0]["user"]["login"] if replies else ""),
                     "claims": "Addressed in commit" in (t["body"] or ""),
                     "replies": [r["body"][:400] for r in replies]})
json.dump(rows, open(out, "w"), indent=1)

v = Counter(r["verdict"] for r in rows)
tot = len(rows)
print(f"PRs read: {len(prs)}, with bot line comments: {len({r['pr'] for r in rows})}, bot line comments: {tot}")
for k in ("fixed", "applied", "replied", "none"):
    print(f"  {k:8} {v[k]:4}  {v[k] / tot:.0%}" if tot else f"  {k:8} 0")
cl = [r for r in rows if r["claims"]]
print(f"bot says addressed: {len(cl)}; of those, a commit touched the spot: {sum(r['verdict'] in ('fixed', 'applied') for r in cl)}")
print("people who fixed:", len({r['by'] for r in rows if r['verdict'] == 'fixed'}), "| bots:", dict(Counter(r["bot"] for r in rows)))
