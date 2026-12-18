"""Draw the link previews for the use case pages, 2400 x 1260 like the site's others, from results/final.json.
Needs Google Chrome. Writes docs/use-cases/og.png and docs/use-cases/<case>/og.png."""
import json, pathlib, shutil, subprocess, tempfile

here = pathlib.Path(__file__).parent
out = here.parent / "docs" / "use-cases"
D = json.load(open(here / "results" / "final.json"))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
pc = lambda a, b: round(100 * a / b)

HAT = '<svg viewBox="-104 -72 208 98"><g fill="#17211b"><path d="M-68.6 -17A72 72 0 0 1 68.6 -17V0H-68.6Z"/><path d="M-69.5 -18H69.5V1H-69.5Z" fill="#d9301a"/><path d="M-76 0H76C84 .5 100 3 100 11.5S84 22.5 62 22.8H-62C-84 22.5-100 20-100 11.5S-84 .5-76 0Z"/></g></svg>'
CSS = """*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#17211b;font-family:'Inter Tight';font-weight:700;position:relative;overflow:hidden}
.logo{position:absolute;left:78px;top:88px;display:flex;align-items:center;gap:26px;font-size:44px;letter-spacing:-.05em}.logo svg{width:92px}
.main{position:absolute;left:76px;right:70px;bottom:96px}h1{font-size:88px;line-height:.98;letter-spacing:-.055em}
p{margin-top:30px;font-size:36px;font-weight:500;letter-spacing:-.025em;color:#55605a}
.red{color:#d9301a}.green{color:#1a7f37}.bar{position:absolute;left:0;right:0;bottom:0;height:14px;background:#d9301a}"""

def shot(target, main):
    page = f"""<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;700&display=block" rel="stylesheet"><style>{CSS}</style></head>
<body><div class="logo">{HAT}Mr.&nbsp;Feedback</div><div class="main">{main}</div><div class="bar"></div></body></html>"""
    with tempfile.TemporaryDirectory(prefix="tt-og-") as tmp:
        f = pathlib.Path(tmp) / "og.html"; f.write_text(page)
        subprocess.run([CHROME, "--headless=new", f"--user-data-dir={tmp}/profile", "--hide-scrollbars", "--force-device-scale-factor=2",
                        "--window-size=1200,630", "--virtual-time-budget=5000", f"--screenshot={target}", f.as_uri()],
                       check=True, capture_output=True)
    print("wrote", target.relative_to(here.parent))

P = json.load(open(here / "projects.json"))
T = {k: sum(D[p["key"]][k] for p in P) for k in ("feedback", "said", "cs_said", "cf_said")}
rng = lambda a, b, s="": f"{a}{s}" if a == b else f"{min(a, b)}–{max(a, b)}{s}"
shot(out / "og.png", f'<h1><span class="red">{pc(T["said"], T["feedback"])}%</span> of review requests had been asked before.</h1>'
     f'<p>10 open source projects, {T["feedback"]} change requests. Rules learned from older PRs would have caught <span class="green">{rng(pc(T["cs_said"], T["said"]), pc(T["cf_said"], T["said"]), "%")}</span> of the repeats.</p>')
for p in P:
    if not p.get("page"):
        continue
    d = D[p["key"]]
    shot(out / p["slug"] / "og.png", f'<h1><span class="red">{pc(d["said"], d["feedback"])}%</span> of what {p["name"]}’s reviewers asked for had been asked&nbsp;before.</h1>'
         f'<p>Rules learned from older PRs would have caught <span class="green">{rng(d["cs_said"], d["cf_said"])} of {d["said"]}</span>.</p>')
