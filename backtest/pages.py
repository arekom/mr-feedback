"""Write the use case pages in docs/use-cases/ from results/, so every number on them comes from the data."""
import csv, datetime, html, json, pathlib, shutil

here = pathlib.Path(__file__).parent
out = here.parent / "docs" / "use-cases"
D = json.load(open(here / "results" / "final.json"))
P = json.load(open(here / "projects.json"))
BOTS = json.load(open(here / "results" / "bots.json"))
ROWS = list(csv.DictReader(open(here / "results" / "comments.csv")))
CB = json.load(open(here / "results" / "calcom-bots.json"))
PAGES = [p for p in P if p.get("page")]
SITE = "https://arekom.github.io/mr-feedback/"
esc = html.escape
pc = lambda a, b: round(100 * a / b) if b else 0
day = lambda s: datetime.date.fromisoformat(s).strftime("%-d %B %Y")
num = lambda n: f"{n:,}"
# Mr. Feedback ran twice, on two models. Pages give one figure, or the range the two runs span.
rng = lambda a, b, s="": f"{a}{s}" if a == b else f"{min(a, b)}\u2060–\u2060{max(a, b)}{s}"  # word joiners keep a range on one line without an element the page styles
txt = lambda a, b: f"{a}" if a == b else f"{min(a, b)} to {max(a, b)}"
plural = lambda n, w: f"{n} {w}" + ("" if n == 1 else "es" if w.endswith(("ch", "sh", "s", "x")) else "s")

HAT = '<svg viewBox="-104 -72 208 98" aria-hidden="true"><g class="tip"><g fill="currentColor"><path d="M-68.6 -17A72 72 0 0 1 68.6 -17V0H-68.6Z"/><path d="M-69.5 -18H69.5V1H-69.5Z" fill="#d9301a"/><path d="M-76 0H76C78.0 0.3 84.8 0.9 88.0 1.6C91.2 2.4 93.2 3.4 95.0 4.5C96.8 5.6 98.2 6.8 99.0 8.0C99.8 9.2 100.0 10.3 100.0 11.5C100.0 12.7 99.8 13.9 99.0 15.0C98.2 16.1 97.3 17.1 95.5 18.0C93.7 18.9 91.2 19.6 88.0 20.3C84.8 21.0 80.3 21.6 76.0 22.0C71.7 22.4 64.3 22.7 62.0 22.8H-62C-64.3 22.7 -71.7 22.4 -76.0 22.0C-80.3 21.6 -84.8 21.0 -88.0 20.3C-91.2 19.6 -93.7 18.9 -95.5 18.0C-97.3 17.1 -98.2 16.1 -99.0 15.0C-99.8 13.9 -100.0 12.7 -100.0 11.5C-100.0 10.3 -99.8 9.2 -99.0 8.0C-98.2 6.8 -96.8 5.6 -95.0 4.5C-93.2 3.4 -91.2 2.4 -88.0 1.6C-84.8 0.9 -78.0 0.3 -76.0 0.0Z"/></g></g></svg>'

# Totals over the 10 projects.
T = {k: sum(D[p["key"]][k] for p in P) for k in ("comments", "feedback", "said", "cs_said", "cf_said")}
checked = sum(r["second_check"] == "match checked, held up" for r in ROWS)
removed = sum(r["second_check"].startswith("removed") for r in ROWS)
BOT_TOTAL = sum(b["bot"] for b in BOTS.values())
BOT_PROJECTS = len(BOTS)


def page(up, path, title, desc, body, script="", alt=""):
    url = SITE + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Mr. Feedback">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}og.png?v=2">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta property="og:image:alt" content="{esc(alt or title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{url}og.png?v=2">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{up}hat.svg?v=2" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500&family=Inter+Tight:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css?v=33">
<link rel="stylesheet" href="{up}use-cases/uc.css?v=3">
</head>
<body>
<header><a class="logo" href="{up}">{HAT}Mr.&nbsp;Feedback</a><a href="{up}docs/">Docs</a><a href="{up}use-cases/" aria-current="page">Use cases</a><a class="opt" href="https://github.com/arekom/mr-feedback">GitHub</a></header>
<main class="uc">
{body}
<section>
  <h2>Stop answering the same comment.</h2>
  <div class="cta"><a class="btn" href="{up}#install">Add Mr.&nbsp;Feedback</a><a class="btn alt" href="{up}docs/">Read the docs</a></div>
</section>
</main>
<footer><span>Independent analysis of public pull request data, not affiliated with the projects shown. No reviewer is named and no comment is quoted.</span><a href="{up}docs/">Docs</a><a href="{up}privacy.html">Privacy</a><a href="{up}terms.html">Terms</a><a href="https://github.com/arekom/mr-feedback">GitHub</a><a class="x" href="https://x.com/mrfeedbacks" rel="me" aria-label="Mr. Feedback on X" title="Mr. Feedback on X"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg></a></footer>
<script src="{up}app.js?v=22"></script>
{script}</body>
</html>
"""


def rules(lst):
    pick = sorted([r for r in lst if r["diff"]], key=lambda r: (-r["caught"], -r["prs"]))[:6]
    li = []
    for r in pick:
        col = "green" if r["status"] == "approved" else "red"
        li.append(f'<li class="rule"><b><span class="dot" style="background:var(--{col})"></span>{esc(r["name"])}</b>'
                  f'<span class="c {"green" if r["caught"] else "soft"}">caught {r["caught"]}</span>'
                  f'<p>{r["status"].capitalize()}: raised on {plural(r["prs"], "older PR")} by {plural(r["reviewers"], "reviewer")}</p></li>')
    return "\n      ".join(li)


def agreement(d):
    a = d["judges_agree_pct"]
    lo, hi = (a["min"], a["max"]) if "min" in a else (min(a.values()), max(a.values()))
    return f"{lo}%" if lo == hi else f"{lo} to {hi}%"


rows_html = []
for i, p in enumerate(P):
    d = D[p["key"]]; slug, name = p["slug"], p["name"]
    said, fb, css, cfs, nd = d["said"], d["feedback"], d["cs_said"], d["cf_said"], d.get("said_nondiff", 0)  # not recorded for the first runs
    big = f"{pc(said, fb)}%"
    if not p.get("page"):
        # One page per distinct story: the others stay in the table and the data, and their old address leads to the table.
        (out / slug).mkdir(parents=True, exist_ok=True)
        (out / slug / "index.html").write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{esc(name)}: use case</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}use-cases/">
<meta http-equiv="refresh" content="0; url=../#projects"></head>
<body><p>{esc(name)} is in the <a href="../#projects">table of all projects</a>.</p></body></html>
''')
        rows_html.append(f'<tr><th scope="row">{esc(name)}<span>{esc(p["lang"])}</span></th>'
                         f'<td>{d["feedback"]}</td><td><b class="red">{pc(d["said"], d["feedback"])}%</b> <span>{d["said"]} of {d["feedback"]}</span></td>'
                         f'<td><b class="green">{rng(d["cs_said"], d["cf_said"])}</b> <span>of {d["said"]}</span></td></tr>')
        continue
    nxt = PAGES[(PAGES.index(p) + 1) % len(PAGES)]
    gone = [r for r in ROWS if r["project"] == p["repo"] and r["second_check"].startswith("removed")]
    mine = sum(r["project"] == p["repo"] and r["second_check"] != "" for r in ROWS)
    rows_html.append(f'<tr><th scope="row"><a href="{slug}/">{esc(name)}</a><span>{esc(p["lang"])}</span></th>'
                     f'<td>{fb}</td><td><b class="red">{big}</b> <span>{said} of {fb}</span></td>'
                     f'<td><b class="green">{rng(css, cfs)}</b> <span>of {said}</span></td></tr>')
    title = f"{name}: {big} of review requests had been asked before"
    desc = f"We ran Mr. Feedback over {name}’s last 150 merged PRs. {said} of {fb} change requests on the newer PRs had been asked before; rules learned from older PRs would have caught {txt(css, cfs)} of them."
    extra = f" {plural(nd, 'more repeat')} {'was' if nd == 1 else 'were'} about how commits are split or described. Learned rules cover {'it' if nd == 1 else 'them'}, but this test only counts what’s in the code." if nd else ""
    # Show the rules of the run that caught more here; the method notes say which model that was.
    top, top_model = (d["rules_f"], "Fable") if cfs > css else (d["rules_s"], "Sonnet")
    hand = (f"Claude then read every match again, one at a time, in a separate pass from the judges. {plural(len(gone), 'match')} didn’t hold up and {'was' if len(gone) == 1 else 'were'} removed."
            if gone else ("Claude then read every match again, one at a time, in a separate pass from the judges, and " + ("it held up." if mine == 1 else "both held up." if mine == 2 else f"all {mine} held up."))) if mine else "No rule matched, so there was nothing to check by hand."
    body = f"""<section class="hero">
  <p class="crumb soft"><a href="../">Use cases</a> / {esc(name)}</p>
  <h1><span class="red">{big}</span> of what {esc(name)}’s reviewers asked for had been asked&nbsp;before.</h1>
  <p class="lead">People asked for {fb} changes on {esc(name)}’s newer 60 PRs. {said} of them repeated a point a person had made on an older PR. Rules Mr.&nbsp;Feedback learned from those older PRs would have flagged {rng(css, cfs)} of the repeats before review.{extra}</p>
  <p class="meta soft">150 merged PRs of <a href="https://github.com/{p['repo']}">{p['repo']}</a>, {day(d['range'][0])} to {day(d['range'][1])}. Rules learned from the older 90, tested on the newer 60.</p>
  <div class="figs">
    <div class="fig"><b class="red">{big}</b><span>of change requests had been asked before on an older PR ({said} of {fb})</span></div>
    <div class="fig"><b class="green">{rng(css, cfs)} of {said}</b><span>of those repeats caught before review by rules learned from older PRs</span></div>
    <div class="fig"><b>{d['comments']}</b><span>comments from people on the newer 60 PRs</span></div>
  </div>
</section>
<section id="chart">
  <h2>The gap grows PR by PR.</h2>
  <p class="lead soft sub">Change requests from people, added up over the newer PRs in the order they merged, and what would have been left if the author had run <code>check</code> with the rules learned on older PRs.</p>
  <div class="key"><span><i style="border-color:var(--ink)"></i>Asked for by reviewers</span><span><i style="border-color:var(--green)"></i>Left after <code>check</code></span></div>
  <svg class="plot" role="img" aria-label="{fb} change requests over the newer 60 PRs; after check, {txt(fb - d['cs'], fb - d['cf'])} would have been left"></svg>
  <p class="ptip soft">Point at the chart to see the numbers at any PR.</p>
</section>
<section id="rules">
  <h2>The rules that caught them.</h2>
  <p class="lead soft sub">Mr.&nbsp;Feedback learned {plural(len(top), 'rule')} from the older 90 PRs. The ones that caught the most on the newer PRs:</p>
  <ol class="one">
      {rules(top)}
  </ol>
</section>
<section id="method" class="how">
  <h2>How we measured.</h2>
  <p>We took {esc(name)}’s last 150 merged PRs from GitHub’s public data and split them by merge date. Mr.&nbsp;Feedback learned rules from the older 90. Then each of the {d['comments']} comments people left on the newer 60 was sorted: {fb} asked for a change, and {said} of those made the same kind of point a person had made on an older PR, such as asking for a test of an untested branch. The same topic alone didn’t count.</p>
  <ul>
    <li>Mr.&nbsp;Feedback ran from its main branch as a dry run that could not post, push or save. It ran twice, once on Sonnet and once on Fable, since people use both; where the two runs differ, this page gives the range. The rules above are from the {top_model} run{", which caught more here" if css != cfs else ""}.</li>
    <li>One judge, Fable, read each comment once: did it ask for a change, had a person asked for the same on an older PR, and which rule from each run would have flagged it in the diff. A second judge, Sonnet, gave the same answers on {agreement(d)} of comments.</li>
    <li>{hand}</li>
    <li>Rules that need the PR description, the commits or CI rather than the code don’t count, since this test reads the diff.</li>
    <li>Some reviewers posted text drafted by AI tools under their own name. Those count as theirs.</li>
    <li>It assumes the author ran <code>check</code> and fixed what it flagged. Each model ran once, so the exact counts could shift on another run.</li>
  </ul>
  <div class="cta"><a class="btn alt" href="../data.csv">Data: every comment and its verdicts (CSV)</a><a class="btn alt" href="https://github.com/arekom/mr-feedback/tree/main/backtest">How to run it again</a></div>
  <p><a href="../{nxt['slug']}/">Next: {esc(nxt['name'])} →</a></p>
</section>"""
    series = json.dumps(d["series"], separators=(",", ":"))
    (out / slug).mkdir(parents=True, exist_ok=True)
    (out / slug / "index.html").write_text(page("../../", f"use-cases/{slug}/", title, desc, body,
        f'<script type="application/json" id="series">{series}</script>\n<script src="../uc.js?v=2"></script>\n'))

said_pct = pc(T["said"], T["feedback"])
CAUGHT = rng(pc(T['cs_said'], T['said']), pc(T['cf_said'], T['said']), "%")
_d = [CB["older_bot_decisions"], CB["newer_bot_decisions"]]
CBD = {k: sum(x.get(k, 0) for x in _d) for k in ("fixed", "applied", "replied", "none")}
CBD["all"] = sum(CBD.values())
index = f"""<section class="hero">
  <h1>Real reviews. <span class="red">Same</span> requests.</h1>
  <p class="lead">We ran Mr.&nbsp;Feedback over the last 150 merged PRs of 10 big open source projects. Across them, {said_pct}% of what reviewers asked for had been asked before on an older PR. Rules it learned from those older PRs would have flagged {CAUGHT} of the repeats before review.</p>
  <div class="figs">
    <div class="fig"><b class="red">{said_pct}%</b><span>of change requests had been asked before ({T['said']} of {T['feedback']})</span></div>
    <div class="fig"><b class="green">{CAUGHT}</b><span>of those repeats caught before review by rules learned from older PRs ({rng(T['cs_said'], T['cf_said'])})</span></div>
    <div class="fig"><b>{num(T['comments'])}</b><span>review comments from people, every match checked one by one</span></div>
  </div>
</section>
<section id="projects">
  <h2>Project by project.</h2>
  <div class="ds"><table>
    <thead><tr><th scope="col">Project</th><th scope="col">Change requests</th><th scope="col">Asked before</th><th scope="col">Caught before review</th></tr></thead>
    <tbody>
    {chr(10).join(rows_html)}
    </tbody>
  </table></div>
  <p class="meta soft">Each project’s newer 60 merged PRs, tested with rules learned from its older 90. Mr.&nbsp;Feedback ran twice, on Sonnet and on Fable; a range covers both runs. <a href="data.csv">Every comment and its verdicts (CSV)</a>.</p>
</section>
<section>
  <div class="two">
    <h2>Why these projects.</h2>
    <p class="lead soft">Mr.&nbsp;Feedback learns from what people ask for in review, so we looked for busy projects where people do the reviewing in public. We counted review comments in the last 25 merged PRs of <a href="https://github.com/arekom/mr-feedback/blob/main/backtest/results/sampling.md">73 big projects</a> and took the 9 with the most from at least 3 different reviewers, plus Django, our first pick.</p>
  </div>
</section>
<section id="bots">
  <div class="two">
    <h2>Learns from your team, even when a bot reviews first.</h2>
    <p class="lead soft">AI reviewers wrote {num(BOT_TOTAL)} review comments in the PRs we read. A bot’s words never become a rule. What your team does about them does: a fix someone pushed at the flagged spot, or a reply that says why not, counts as that person’s feedback. On Cal.com, bots wrote {BOTS['calcom']['bot']} of {BOTS['calcom']['bot'] + BOTS['calcom']['human']} review comments, and people acted on {CBD['fixed'] + CBD['replied']} of {CBD['all']} bot line comments: {CBD['fixed']} fixes and {CBD['replied']} replies. Mr.&nbsp;Feedback now learns from those decisions. Over 150 PRs only {plural(CB['after']['bot_fixed']['said'], 'bot point')} came back after people fixed it, so there are no catches to show yet. Some bot comments hid instructions aimed at AI tools, and it followed none.</p>
  </div>
</section>
<section>
  <div class="two">
    <h2>Where it helps least.</h2>
    <p class="lead soft">Requests about one particular feature or name don’t repeat, so no rule can learn them. On Cargo, {D['cargo']['said_nondiff']} of the repeats were about how commits are split or described. Learned rules cover them, but this test only counts what’s in the code, so Cargo shows {D['cargo']['cs_said']} of {D['cargo']['said']}. And on Matplotlib, few requests repeated at all.</p>
  </div>
</section>"""
(out / "index.html").write_text(page("../", "use-cases/", f"Use cases: {said_pct}% of review requests had been asked before",
    f"We ran Mr. Feedback over 10 big open source projects. {T['said']} of {T['feedback']} change requests had been asked before on an older PR; rules learned from older PRs would have caught {txt(T['cs_said'], T['cf_said'])} of them.", index))
shutil.copy(here / "results" / "comments.csv", out / "data.csv")
print("totals", T, "| hand:", checked, "held,", removed, "removed | bots:", BOT_TOTAL, "on", BOT_PROJECTS)
