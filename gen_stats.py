#!/usr/bin/env python3
"""Builds assets/stats.svg from the GitHub REST API. Standard library only.

Runs inside GitHub Actions (see .github/workflows/update-stats.yml) with the
repo's own GITHUB_TOKEN, so it never depends on a shared third-party server.
Locally:  GH_USER=Aniket-ai-dev GH_TOKEN=<token> python scripts/gen_stats.py
"""
import os, json, html, datetime, urllib.request, urllib.error

USER  = os.environ.get("GH_USER", "Aniket-ai-dev")
TOKEN = os.environ.get("GH_TOKEN", "")
OUT   = os.environ.get("STATS_OUT", "assets/stats.svg")

BG, PANEL, LINE = "#0b0d1a", "#10132a", "#2a2f5a"
LAV, TXT, DIM, MINT = "#a9b4ff", "#e6e8ff", "#7f86b8", "#8fd1a0"
PALETTE = [LAV, MINT, "#f2a6c8", "#f5d08a", "#7fc8f8", "#6f7bd9", "#cfd5ff"]
FONT = "ui-monospace,SFMono-Regular,'JetBrains Mono','Fira Code',Menlo,Consolas,monospace"


def api(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "readme-stats")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    user = api(f"/users/{USER}")
    repos, page = [], 1
    while True:
        chunk = api(f"/users/{USER}/repos?per_page=100&type=owner&page={page}")
        repos += chunk
        if len(chunk) < 100:
            break
        page += 1
    own = [r for r in repos if not r["fork"]]
    langs = {}
    for r in own:
        try:
            for k, v in api(f"/repos/{USER}/{r['name']}/languages").items():
                langs[k] = langs.get(k, 0) + v
        except urllib.error.HTTPError:
            pass
    try:
        events = api(f"/users/{USER}/events/public?per_page=100")
    except urllib.error.HTTPError:
        events = []
    pushes = sum(1 for e in events if e["type"] == "PushEvent")
    recent = sorted(own, key=lambda r: r["pushed_at"] or "", reverse=True)[:4]
    return dict(
        repos=user["public_repos"], followers=user["followers"],
        stars=sum(r["stargazers_count"] for r in own),
        forks=sum(r["forks_count"] for r in own),
        since=user["created_at"][:4], pushes=pushes, langs=langs, recent=recent,
    )


def ago(iso):
    if not iso:
        return "n/a"
    d = (datetime.datetime.now(datetime.timezone.utc)
         - datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))).days
    return "today" if d == 0 else f"{d}d ago" if d < 60 else f"{d // 30}mo ago"


def box(x, w, h, title, body):
    tw = len(title) * 6.5 + 14
    return (f'<rect x="{x}" y="38" width="{w}" height="{h}" rx="6" fill="{PANEL}" stroke="{LINE}"/>'
            f'<rect x="{x+14}" y="30" width="{tw:.0f}" height="16" fill="{BG}"/>'
            f'<text x="{x+22}" y="42" font-size="11" fill="{LAV}">{title}</text>{body}')


def render(d):
    W, H = 860, 300
    esc = html.escape
    rows = [("public repos", d["repos"]), ("stars earned", d["stars"]), ("forks", d["forks"]),
            ("followers", d["followers"]), ("pushes, last 90d", d["pushes"]), ("on github since", d["since"])]
    left = "".join(
        f'<text x="38" y="{86+i*30}" font-size="13" fill="{TXT}">{k}</text>'
        f'<text x="{14+380-24}" y="{86+i*30}" font-size="15" font-weight="700" text-anchor="end" fill="{MINT}">{esc(str(v))}</text>'
        + (f'<line x1="38" y1="{86+i*30+11}" x2="{14+380-24}" y2="{86+i*30+11}" stroke="{LINE}"/>' if i < len(rows) - 1 else "")
        for i, (k, v) in enumerate(rows))

    total = sum(d["langs"].values()) or 1
    top = sorted(d["langs"].items(), key=lambda kv: -kv[1])[:6]
    x0, bw, seg = 432, 396, ""
    cur = x0
    for i, (k, v) in enumerate(top):
        w = bw * v / total
        seg += f'<rect x="{cur:.1f}" y="70" width="{max(w,1):.1f}" height="12" fill="{PALETTE[i]}"/>'
        cur += w
    legend = "".join(
        f'<rect x="{x0+(i%2)*200}" y="{98+(i//2)*20}" width="9" height="9" rx="2" fill="{PALETTE[i]}"/>'
        f'<text x="{x0+(i%2)*200+16}" y="{107+(i//2)*20}" font-size="12" fill="{TXT}">{esc(k)} <tspan fill="{DIM}">{100*v/total:.1f}%</tspan></text>'
        for i, (k, v) in enumerate(top)) or f'<text x="{x0}" y="108" font-size="12" fill="{DIM}">no public code yet</text>'
    rec = "".join(
        f'<text x="{x0}" y="{202+i*20}" font-size="12" fill="{TXT}">{esc(r["name"][:24])}</text>'
        f'<text x="{x0+bw}" y="{202+i*20}" font-size="12" text-anchor="end" fill="{DIM}">{esc(r["language"] or "")}  {ago(r["pushed_at"])}</text>'
        for i, r in enumerate(d["recent"]))
    right = (seg + legend + f'<line x1="{x0}" y1="166" x2="{x0+bw}" y2="166" stroke="{LINE}"/>'
             f'<text x="{x0}" y="184" font-size="11" fill="{LAV}">recently pushed</text>' + rec)
    stamp = datetime.date.today().isoformat()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="GitHub stats for {esc(USER)}" font-family="{FONT}"><rect width="{W}" height="{H}" rx="8" fill="{BG}" stroke="{LINE}"/>'
            f'<text x="24" y="20" font-size="12" fill="{MINT}">$ <tspan fill="{LAV}">gh stats {esc(USER)}</tspan></text>'
            f'{box(14, 396, 236, "profile", left)}{box(418, 428, 236, "languages", right)}'
            f'<text x="{W-16}" y="{H-10}" font-size="10" text-anchor="end" fill="{DIM}">generated {stamp} from the GitHub API, public repos only</text></svg>'
            ).replace("  ", "&#160;&#160;")


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(collect()))
    print("wrote", OUT)
