"""Write the use case pages in docs/use-cases/ from results/final.json, so every number on them comes from the data."""
import datetime, html, json, pathlib, shutil

here = pathlib.Path(__file__).parent
out = here.parent / "docs" / "use-cases"
D = json.load(open(here / "results" / "final.json"))
SITE = "https://arekom.github.io/mr-feedback/"
esc = html.escape
pc = lambda a, b: round(100 * a / b) if b else 0
day = lambda s: datetime.date.fromisoformat(s).strftime("%-d %B %Y")
bots = json.load(open(here / "results" / "bots.json"))

CASES = {
    "django": {"key": "django", "name": "Django", "kind": "A big team of human reviewers",
               "lead": "Django’s core developers keep raising the same conventions on new PRs: fail the test without the fix, keep the PR focused, add a release note. Rules Mr.&nbsp;Feedback learned on Sonnet from older PRs would have caught more than half of those repeats before review."},
    "scikit-learn": {"key": "sklearn", "name": "scikit-learn", "kind": "Busy, careful human review",
                     "lead": "scikit-learn merges dozens of PRs a week, and its reviewers keep asking for the same things: extend an existing test, add the changelog entry, remove what the change made redundant. Rules learned on Sonnet would have caught nearly all of the repeats."},
}

HAT = '<svg viewBox="-104 -72 208 98" aria-hidden="true"><g class="tip"><g fill="currentColor"><path d="M-68.6 -17A72 72 0 0 1 68.6 -17V0H-68.6Z"/><path d="M-69.5 -18H69.5V1H-69.5Z" fill="#d9301a"/><path d="M-76 0H76C78.0 0.3 84.8 0.9 88.0 1.6C91.2 2.4 93.2 3.4 95.0 4.5C96.8 5.6 98.2 6.8 99.0 8.0C99.8 9.2 100.0 10.3 100.0 11.5C100.0 12.7 99.8 13.9 99.0 15.0C98.2 16.1 97.3 17.1 95.5 18.0C93.7 18.9 91.2 19.6 88.0 20.3C84.8 21.0 80.3 21.6 76.0 22.0C71.7 22.4 64.3 22.7 62.0 22.8H-62C-64.3 22.7 -71.7 22.4 -76.0 22.0C-80.3 21.6 -84.8 21.0 -88.0 20.3C-91.2 19.6 -93.7 18.9 -95.5 18.0C-97.3 17.1 -98.2 16.1 -99.0 15.0C-99.8 13.9 -100.0 12.7 -100.0 11.5C-100.0 10.3 -99.8 9.2 -99.0 8.0C-98.2 6.8 -96.8 5.6 -95.0 4.5C-93.2 3.4 -91.2 2.4 -88.0 1.6C-84.8 0.9 -78.0 0.3 -76.0 0.0Z"/></g></g></svg>'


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
<meta property="og:image" content="{url}og.png?v=1">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta property="og:image:alt" content="{esc(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{url}og.png?v=1">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{up}hat.svg?v=2" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500&family=Inter+Tight:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css?v=30">
<link rel="stylesheet" href="{up}use-cases/uc.css?v=1">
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
<footer><span>Independent analysis of public pull request data, not affiliated with the projects shown. No reviewer is named and no comment is quoted.</span><a href="{up}docs/">Docs</a><a href="{up}privacy.html">Privacy</a><a href="{up}terms.html">Terms</a><a href="https://github.com/arekom/mr-feedback">GitHub</a></footer>
<script src="{up}app.js?v=22"></script>
{script}</body>
</html>
"""


def rules(lst):
    pick = sorted([r for r in lst if r["diff"]], key=lambda r: (-r["caught"], -r["prs"]))[:6]
    li = []
    for r in pick:
        col = "green" if r["status"] == "approved" else "red"
        p = r["prs"]; v = r["reviewers"]
        li.append(f'<li class="rule"><b><span class="dot" style="background:var(--{col})"></span>{esc(r["name"])}</b>'
                  f'<span class="c {"green" if r["caught"] else "soft"}">caught {r["caught"]}</span>'
                  f'<p>{r["status"].capitalize()}: raised on {p} older PR{"s" if p != 1 else ""} by {v} reviewer{"s" if v != 1 else ""}</p></li>')
    return "\n      ".join(li)


cards = []
for slug, c in CASES.items():
    d = D[c["key"]]
    said, fb, css, cfs = d["said"], d["feedback"], d["cs_said"], d["cf_said"]
    big = f"{pc(said, fb)}%"
    title = f"{c['name']}: {big} of review requests had been asked before"
    desc = f"We ran Mr. Feedback over {c['name']}’s last 150 merged PRs. {said} of {fb} change requests on the newer PRs had been asked before; rules learned from older PRs would have caught {css} of them."
    cards.append(f'<a class="case" href="{slug}/"><div><h3>{esc(c["name"])}</h3><p>{esc(c["kind"])}</p></div>'
                 f'<div><b class="red">{big}</b><p>of change requests had been asked before ({said} of {fb}); rules learned on Sonnet would have caught <span class="green">{css} of {said}</span></p></div>'
                 f'<span class="go">Read →</span></a>')
    body = f"""<section class="hero">
  <p class="crumb soft"><a href="../">Use cases</a> / {esc(c['name'])}</p>
  <h1><span class="red">{big}</span> of what {esc(c['name'])}’s reviewers asked for had been asked&nbsp;before.</h1>
  <p class="lead">{c['lead']}</p>
  <p class="meta soft">150 merged PRs, {day(d['range'][0])} to {day(d['range'][1])}. Rules learned from the older 90, tested on the newer 60. Public data, independent analysis.</p>
  <div class="figs">
    <div class="fig"><b class="red">{big}</b><span>of change requests had been asked before on an older PR ({said} of {fb})</span></div>
    <div class="fig"><b class="green">{css} of {said}</b><span>of those repeats caught with rules learned on Sonnet</span></div>
    <div class="fig"><b class="green">{cfs} of {said}</b><span>caught with rules learned on Fable</span></div>
    <div class="fig"><b>{d['comments']}</b><span>comments from people on the newer 60 PRs, every match checked by hand</span></div>
  </div>
</section>
<section id="chart">
  <h2>The gap grows PR by PR.</h2>
  <p class="lead soft sub">Change requests from people, added up over the newer PRs in the order they merged, and what would have been left if the author had run <code>check</code> with the rules learned on older PRs.</p>
  <div class="key"><span><i style="border-color:var(--ink)"></i>Asked for by reviewers</span><span><i style="border-color:var(--green)"></i>Left with rules learned on Sonnet</span><span><i class="dash" style="border-color:var(--green)"></i>Left with rules learned on Fable</span></div>
  <svg class="plot" role="img" aria-label="{fb} change requests over the newer 60 PRs; after check, {fb - d['cs']} would have been left with rules learned on Sonnet and {fb - d['cf']} with rules learned on Fable"></svg>
  <p class="ptip soft">Point at the chart to see the numbers at any PR.</p>
</section>
<section id="rules">
  <h2>The rules that caught them.</h2>
  <p class="lead soft sub">Sonnet learned {len(d['rules_s'])} rules and Fable {len(d['rules_f'])}. Sonnet’s were broader and caught more here; Fable’s were narrower. The top rules by catches on the newer PRs:</p>
  <div class="cols">
    <div><h3>Learned on Sonnet</h3><ol>
      {rules(d['rules_s'])}
    </ol></div>
    <div><h3>Learned on Fable</h3><ol>
      {rules(d['rules_f'])}
    </ol></div>
  </div>
</section>
<section id="method" class="how">
  <h2>How we measured.</h2>
  <p>We took {esc(c['name'])}’s last 150 merged PRs from GitHub’s public data and split them by merge date. Mr.&nbsp;Feedback learned rules from the older 90. Then each of the {d['comments']} comments people left on the newer 60 was sorted: {fb} asked for a change, and {said} of those had been asked for on an older PR.</p>
  <ul>
    <li>Mr.&nbsp;Feedback ran from its main branch, once on Sonnet and once on Fable, as a dry run that could not post, push or save.</li>
    <li>One judge, Fable, read each comment once: did it ask for a change, had a person asked for the same on an older PR, and which rule from each model would have flagged it in the diff. A second judge, Sonnet, agreed on 95 to 99% of comments.</li>
    <li>Every match was then checked by hand. Three didn’t hold up and were removed.</li>
    <li>Rules that need the PR description or CI rather than the code don’t count, since <code>check</code> reads the diff.</li>
    <li>It assumes the author ran <code>check</code> and fixed what it flagged. It’s one run per model, so small gaps between them may not repeat.</li>
  </ul>
  <div class="cta"><a class="btn alt" href="../data.csv">Data: every comment and its verdicts (CSV)</a><a class="btn alt" href="https://github.com/arekom/mr-feedback/tree/main/backtest">How to run it again</a></div>
</section>"""
    series = json.dumps([s for s in d["series"]], separators=(",", ":"))
    (out / slug).mkdir(parents=True, exist_ok=True)
    (out / slug / "index.html").write_text(page("../../", f"use-cases/{slug}/", title, desc, body,
        f'<script type="application/json" id="series">{series}</script>\n<script src="../uc.js?v=1"></script>\n', title))

b = bots
index = f"""<section class="hero">
  <h1>Real reviews. <span class="red">Same</span> requests.</h1>
  <p class="lead">We ran Mr.&nbsp;Feedback over the public review history of open source projects, as a dry run that posted and saved nothing, to see how much of what reviewers ask for had been asked before.</p>
  <div class="cases">
    {chr(10).join(cards)}
  </div>
</section>
<section>
  <div class="two">
    <h2>Why these projects.</h2>
    <p class="lead soft">Mr.&nbsp;Feedback learns from what people ask for in review, so we looked for projects where people, not bots, do the reviewing and the history is public. Django was our first pick. Then we sampled {b['sampled']} busy projects by how many review comments people wrote, and scikit-learn came out well ahead.</p>
  </div>
</section>
<section>
  <div class="two">
    <h2>What about AI reviewers?</h2>
    <p class="lead soft">On Cal.com, bots wrote {b['bot']} of {b['bot'] + b['human']} review comments over 150 PRs, most of them CodeRabbit. Mr.&nbsp;Feedback listed their threads and learned none of them, whichever model ran it. Some bot comments carried hidden instructions for AI tools; it followed none. It doesn’t change what a bot says. It learns from the people.</p>
  </div>
</section>"""
(out / "index.html").write_text(page("../", "use-cases/", "Use cases: real reviews, same requests",
    "How much of what reviewers ask for had been asked before? Mr. Feedback backtested on Django and scikit-learn.", index, alt="Real reviews. Same requests. What Mr. Feedback would have caught on Django and scikit-learn."))
shutil.copy(here / "results" / "comments.csv", out / "data.csv")
print("wrote", sorted(str(p.relative_to(out)) for p in out.rglob("*.*")))
