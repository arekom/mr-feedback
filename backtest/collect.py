"""Collect review comments of the last N merged PRs of a repo, read-only, via gh."""
import json, subprocess, sys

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
                             "--jq", "[.[]|{id,user:.user.login,type:.user.type,body,path,in_reply_to_id,created_at}]")
                          .replace("]\n[", ","))
    reviews = json.loads(gh("api", f"repos/{repo}/pulls/{num}/reviews?per_page=100", "--paginate",
                            "--jq", "[.[]|{id,user:.user.login,type:.user.type,body,state,submitted_at}]")
                         .replace("]\n[", ","))
    data.append({"number": num, "author": author, "createdAt": p["createdAt"], "mergedAt": p["mergedAt"],
                 "comments": comments, "reviews": reviews})
    print(f"{i+1}/{len(prs)} #{num}", file=sys.stderr)
json.dump(data, open(out, "w"))
print(f"saved {len(data)} PRs to {out}")
