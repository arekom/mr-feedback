"""Collect review comments of the last N merged PRs of a repo, read-only, via gh.
usage: collect.py owner/repo N out.json [--commits]"""
import json, re, subprocess, sys

repo, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]

def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)
    return r.stdout

prs = json.loads(gh("pr", "list", "-R", repo, "--state", "merged", "--limit", str(n),
                    "--json", "number,mergedAt,createdAt,author,title"))
data = []
for i, p in enumerate(prs):
    num = p["number"]
    author = (p.get("author") or {}).get("login", "")
    comments = json.loads(gh("api", f"repos/{repo}/pulls/{num}/comments?per_page=100", "--paginate",
                             "--jq", "[.[]|{id,user:.user.login,type:.user.type,body,path,line:(.line // .original_line),in_reply_to_id,created_at,url:.html_url}]")
                          .replace("]\n[", ","))
    reviews = json.loads(gh("api", f"repos/{repo}/pulls/{num}/reviews?per_page=100", "--paginate",
                            "--jq", "[.[]|{id,user:.user.login,type:.user.type,body,state,submitted_at}]")
                         .replace("]\n[", ","))
    # With --commits: the commits of PRs that have a bot line comment, with the lines each one changed,
    # so a run can see what people did after a bot's comment, as the host would show it.
    commits = []
    if "--commits" in sys.argv and any((c["type"] == "Bot" or c["user"].endswith("[bot]")) and c["path"] and not c["in_reply_to_id"] for c in comments):
        for c in json.loads(gh("api", f"repos/{repo}/pulls/{num}/commits?per_page=100")):
            full = json.loads(gh("api", f"repos/{repo}/commits/{c['sha']}"))
            files = [{"path": f["filename"], "ranges": [[int(m.group(1)), int(m.group(1)) + max(int(m.group(2) or 1), 1) - 1]
                      for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", f.get("patch") or "", re.M)]} for f in full.get("files", [])]
            commits.append({"sha": c["sha"][:7], "who": (c.get("author") or {}).get("login") or c["commit"]["author"]["name"],
                            "bot": (c.get("author") or {}).get("type") == "Bot", "date": c["commit"]["committer"]["date"],
                            "message": c["commit"]["message"][:500], "files": files})
    data.append({"number": num, "author": author, "createdAt": p["createdAt"], "mergedAt": p["mergedAt"],
                 "comments": comments, "reviews": reviews, "commits": commits})
    print(f"{i+1}/{len(prs)} #{num}", file=sys.stderr)
json.dump(data, open(out, "w"))
print(f"saved {len(data)} PRs to {out}")
