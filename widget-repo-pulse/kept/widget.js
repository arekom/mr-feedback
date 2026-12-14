const REPO = "arekom/mr-feedback", API = "https://api.github.com/repos/" + REPO, HEAD = { headers: { Accept: "application/vnd.github+json" } };
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o }), pill = (label, color, { icon, font = 15, ...o }) => HStack({ spacing: 6, clip: "capsule", ...o }, icon ? Icon(icon, { font: 17, weight: "semibold", color }) : null, t(label, font, "semibold", { color, padding: { trailing: icon ? 4 : 0 } }));
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    main: (label, action, args, o = {}) => Button({ action, args }, pill(label, ground, { height: 40, padding: { horizontal: 16 }, background: ink, ...o })),
    quiet: (label, action, args, o = {}) => Button({ action, args }, pill(label, ink, { height: 32, padding: { horizontal: 12 }, border: { color: { color: ink, opacity: 0.2 }, width: 1 }, ...o })),
    round: (icon, label, action, args, o = {}) => Button({ action, args }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o })),
    tile: (name, o = {}) => Icon(name, { font: 20, color: accent, width: 36, height: 36, background: well, cornerRadius: 12, ...o }),
    hero: (label, value, font = 34, o = {}) => VStack({ align: "leading", spacing: 2 }, t(label, 15, "regular", { color: gray }), t(value, font, "bold", { contentTransition: "numericText", accentable: true, ...o })),
    pair: (title, line, font = 15, o = {}) => VStack({ align: "leading", spacing: font > 13 ? 6 : 4, maxWidth: "infinity", frameAlign: "leading" }, t(title, font, "semibold", o), line ? t(line, font, "regular", { color: gray, ...o }) : null),
    chip: (value, font = 15, o = {}) => t(value, font, "bold", { color: ground, background: accent, cornerRadius: 10, height: 36, padding: { horizontal: 8 }, ...o }),
    box: (o, ...kids) => VStack({ align: "leading", spacing: 6, padding: 12, background: well, cornerRadius: 16, ...o }, kids),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };
const { ground, well, gray, accent, t, second, round, root } = system({ ground: { light: "#005A60", dark: "#064349" }, well: { light: "#00474D", dark: "#043238" }, ink: { light: "#FFFFFF", dark: "#FFFFFF" }, gray: { light: "#FFFFFFB3", dark: "#FFFFFFB3" }, accent: { light: "#FFDDB8", dark: "#FFD2A3" }, muted: { light: "#FFFFFFB0", dark: "#FFFFFF91" } });
const LEFT = { textAlign: "leading", maxWidth: "infinity", frameAlign: "leading" };
const count = (n, one, many = one + "s") => n + " " + (+n === 1 ? one : many);
const ms = s => { const v = Date.parse(s || ""); return isNaN(v) ? 0 : v; };

widget = {
  layout: 2,
  initialState: { repo: null, prs: [] },
  refreshMinutes: 30,
  async load(ctx) {
    const r = await fetch(API, HEAD);
    if (!r.ok) throw new Error("HTTP " + r.status + " for repo: " + (await r.text()).slice(0, 200));
    const j = await r.json();
    const p = await fetch(API + "/pulls?state=all&sort=updated&direction=desc&per_page=12", HEAD);
    if (!p.ok) throw new Error("HTTP " + p.status + " for pulls: " + (await p.text()).slice(0, 200));
    const list = await p.json();
    if (!Array.isArray(list) || typeof j.stargazers_count !== "number") throw new Error("Unexpected reply");
    ctx.state.repo = { stars: j.stargazers_count, forks: j.forks_count || 0, open: j.open_issues_count || 0, pushed: ms(j.pushed_at) };
    ctx.state.prs = list.filter(x => x && x.title && x.html_url).map(x => ({ n: x.number, title: String(x.title), url: x.html_url,
      kind: x.merged_at ? "Merged" : x.state === "open" ? (x.draft ? "Draft" : "Open") : "Closed", at: ms(x.merged_at || x.updated_at) }));
  },
  leftOut: { small: ["refresh"] },
  actions: { async refresh(ctx) { await widget.load(ctx); } },
  render(ctx) {
    const H = ctx.height, f = ctx.family, C = H - 40, repo = ctx.state.repo, prs = ctx.state.prs;
    const stars = repo ? repo.stars : 0;
    const compact = n => n < 1000 ? String(n) : new Intl.NumberFormat(ctx.locale, { notation: "compact", maximumFractionDigits: 1 }).format(n);
    const ago = at => { const m = Math.max(0, Math.round((ctx.now - at) / 60000)); return m < 60 ? m + "m ago" : m < 1440 ? Math.round(m / 60) + "h ago" : Math.round(m / 1440) + "d ago"; };
    const base = { ...root, spacing: 0, align: "leading" }, headed = { ...base, padding: { horizontal: 4, bottom: 4 } };
    const again = round("arrow-clockwise", "Refresh", "refresh", {}, { frameAlign: "trailing" });
    // The motif: a round stamp that holds the star count.
    const stamp = d => ZStack({ width: d, height: d, label: count(stars, "star") }, Circle({ fill: accent }),
      VStack({ spacing: d < 70 ? 0 : 2 }, Icon("star", { style: "fill", font: 17, color: ground }), t(compact(stars), d < 70 || compact(stars).length > 3 ? 20 : 28, "bold", { color: ground, contentTransition: "numericText", accentable: true })));
    const meta = (p, size, long) => HStack({ spacing: 0, ...LEFT }, t(p.kind, size, "semibold", { color: p.kind === "Open" ? accent : gray }),
      second(" · #" + p.n + (long ? " · " + ago(p.at) : ""), size, { fixedSize: true }), Spacer({ minLength: 0 }));
    const row = (p, h, size, lines, long) => Link(p.url, long
      ? HStack({ spacing: 8, height: h, maxWidth: "infinity" }, t(p.title, 13, "semibold", { lineLimit: 2, ...LEFT }),
          VStack({ align: "trailing", spacing: 4, width: 56 }, t(p.kind, 13, "semibold", { color: p.kind === "Open" ? accent : gray }), second(ago(p.at), 13)))
      : VStack({ align: "leading", spacing: size > 13 ? 6 : 4, height: h, maxWidth: "infinity", frameAlign: "leading" },
          t(p.title, size, "semibold", { lineLimit: lines, ...LEFT }), meta(p, size, false)));
    const empty = VStack({ align: "leading", spacing: 4, ...FULL, frameAlign: "leading" }, Icon("git-pull-request", { font: 28, style: "duotone", color: accent, fill: well }),
      t(ctx.loadError ? "Offline" : "No PRs yet", 15, "semibold", LEFT), second(ctx.loadError ? "Again soon" : "mr-feedback", 13, LEFT));

    if (f === "small") {
      if (!prs.length) return VStack({ ...base, spacing: 8 }, t(count(stars, "star"), 17, "semibold", LEFT), empty);
      return VStack(headed, List({ id: "prs", spacing: 0 }, Header({ height: 32 }, t(count(stars, "star"), 17, "bold", { minScale: 0.8, ...LEFT })),
        prs.map(p => VStack({ align: "leading", spacing: 4, height: H - 68, maxWidth: "infinity", frameAlign: "bottomLeading" },
          t(p.title, 13, "semibold", { lineLimit: 5, ...LEFT })))));
    }
    const list = (n, size, lines, long, title) => ZStack({ align: "topTrailing", ...FULL }, prs.length
      ? List({ id: "prs", spacing: 0 }, Header({ height: 32, padding: { trailing: 32 } }, t(title, 17, "semibold", { minScale: 0.8, ...LEFT })), prs.map(p => row(p, n, size, lines, long)))
      : VStack({ ...FULL, padding: { top: 32 } }, empty), again);
    if (f === "medium") return HStack({ ...headed, spacing: 16, align: "top" },
      VStack({ spacing: 4, width: 88, padding: { top: 12 } }, stamp(76), second("stars", 13)),
      list(H - 68, 15, 3, false, "PRs"));

    const xl = f === "extraLarge";
    const merged7 = prs.filter(p => p.kind === "Merged" && ctx.now - p.at < 7 * 86400000).length;
    const top = HStack({ spacing: 16, height: 56 }, stamp(56), VStack({ align: "leading", spacing: 2, maxWidth: "infinity" },
      t(count(stars, "star"), 28, "bold", { contentTransition: "numericText", accentable: true, minScale: 0.7, ...LEFT }),
      second(xl ? (repo && repo.pushed ? "Last push " + ago(repo.pushed) : "Public repo") : count(repo ? repo.open : 0, "issue") + " · " + count(repo ? repo.forks : 0, "fork"), 15, LEFT)));
    const plate = (label, v) => VStack({ align: "leading", spacing: 6, padding: 12, maxWidth: "infinity", background: well, cornerRadius: 16 },
      t(v, 15, "bold", { contentTransition: "numericText" }), second(label, 13));
    const plates = HStack({ spacing: 8, margin: { horizontal: -4 } }, plate("Issues", String(repo ? repo.open : 0)), plate("Forks", String(repo ? repo.forks : 0)),
      plate("Merged 7d", merged7 >= 12 ? "12+" : String(merged7)));
    const L = C - 56 - 12 - (xl ? 76 : 0), n = xl ? 6 : 4;
    return VStack({ ...base, padding: { horizontal: 4, top: 4 }, spacing: 12 }, top, xl ? plates : null,
      VStack({ height: L, maxWidth: "infinity" }, list((L - 32) / n, 13, 2, true, "mr-feedback PRs")));
  },
};
