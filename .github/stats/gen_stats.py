"""Generate dist/stats.svg from the GitHub REST API (stdlib only).
Usage: GITHUB_TOKEN=... python .github/stats/gen_stats.py [owner]"""
import base64, datetime, json, math, os, sys, urllib.request
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
INK, PANEL, LINE, CY, VI, BONE, DIM = "#070b14", "#0c1526", "#173250", "#2ef2e0", "#9b6bff", "#dff3f2", "#6f8aa6"
OWNER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "mukul-srv")


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "stats-gen"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    repos = [r for r in api(f"/users/{OWNER}/repos?per_page=100&type=owner") if not r["fork"]]  # shortcut: first 100 repos, paginate past that
    langs = {}
    for r in repos:
        for k, v in api(f"/repos/{OWNER}/{r['name']}/languages").items():
            langs[k] = langs.get(k, 0) + v
    return {
        "repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "followers": api(f"/users/{OWNER}")["followers"],
        "langs": sorted(langs.items(), key=lambda kv: -kv[1]),
    }


def esc(s):
    return escape(str(s), quote=True)


def frame(x, y, w, h, c, n=4):
    """Double border with notched corners, drawn as filled pixel rects."""
    p = n
    out = ""
    for off, col in ((0, c), (2 * p, LINE)):
        x0, y0, w0, h0 = x + off, y + off, w - 2 * off, h - 2 * off
        out += (f'<path fill="none" stroke="{col}" stroke-width="{p}" d="M{x0+p},{y0+p/2} H{x0+w0-p} V{y0+p} H{x0+w0-p/2} V{y0+h0-p} H{x0+w0-p} V{y0+h0-p/2} '
                f'H{x0+p} V{y0+h0-p} H{x0+p/2} V{y0+p} H{x0+p}Z"/>')
    return out


def radar(cx, cy, R, items):
    """items: [(label, 0..1)] -> pixel-rasterised polygon + ring guides + labels."""
    n = len(items)
    ang = [-math.pi / 2 + 2 * math.pi * i / n for i in range(n)]
    pts = [(cx + R * v * math.cos(a), cy + R * v * math.sin(a)) for (_, v), a in zip(items, ang)]

    def inside(px, py):
        ok = False
        for i in range(n):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
            if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
                ok = not ok
        return ok

    c = 5
    xs0, ys0 = int(cx - R) // c * c, int(cy - R) // c * c
    cells = {(gx, gy) for gx in range(xs0, int(cx + R) + c, c) for gy in range(ys0, int(cy + R) + c, c) if inside(gx + c / 2, gy + c / 2)}
    fill = edge = ""
    for gx, gy in sorted(cells):
        rect = f'<rect x="{gx}" y="{gy}" width="{c}" height="{c}"/>'
        if all((gx + dx * c, gy + dy * c) in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            fill += rect
        else:
            edge += rect
    g = ""
    for k in (0.33, 0.66, 1):
        g += '<polygon fill="none" stroke="%s" stroke-width="2" points="%s"/>' % (LINE, " ".join(f"{cx+R*k*math.cos(a):.0f},{cy+R*k*math.sin(a):.0f}" for a in ang))
    for a in ang:
        g += f'<line stroke="{LINE}" stroke-width="2" x1="{cx}" y1="{cy}" x2="{cx+R*math.cos(a):.0f}" y2="{cy+R*math.sin(a):.0f}"/>'
    lab = ""
    for (name, _), a in zip(items, ang):
        lx, ly = cx + (R + 18) * math.cos(a), cy + (R + 18) * math.sin(a) + 4
        anchor = "middle" if abs(math.cos(a)) < .3 else ("start" if math.cos(a) > 0 else "end")
        lab += f'<text class="x" x="{lx:.0f}" y="{ly:.0f}" font-size="13" fill="{BONE}" text-anchor="{anchor}">{esc(name)}</text>'
    dots = "".join(f'<rect x="{px-3:.0f}" y="{py-3:.0f}" width="6" height="6" fill="{BONE}"/>' for px, py in pts)
    return f'<g>{g}</g><g class="pulse"><g fill="{CY}" opacity=".28">{fill}</g><g fill="{CY}">{edge}</g>{dots}</g>{lab}'


def bars(x, y, langs, total):
    out, top = "", langs[:5]
    shown = [v / total * 100 for _, v in top]
    for i, ((name, _), pct) in enumerate(zip(top, shown)):
        yy = y + i * 36
        out += f'<text class="x" x="{x}" y="{yy}" font-size="15" fill="{BONE}">{esc(name)}</text>'
        out += f'<text class="x" x="{x+420}" y="{yy}" font-size="15" fill="{CY if i == 0 else BONE}" text-anchor="end">{pct:.1f}%</text>'
        filled = max(1, round(pct / 100 * 24))
        for s in range(24):
            on = s < filled
            col = (CY if i == 0 else VI) if on else LINE
            anim = f' class="seg" style="animation-delay:{(i*24+s)*18}ms"' if on else ""
            out += f'<rect{anim} x="{x+s*17.5:.1f}" y="{yy+10}" width="13" height="10" fill="{col}"/>'
    return out


def counters(items):
    out = ""
    for i, (label, val) in enumerate(items):
        x = 40 + i * 232
        out += f'<text class="p" x="{x}" y="292" font-size="20" fill="{CY}">{esc(val)}</text><text class="x" x="{x}" y="314" font-size="13" fill="{DIM}" letter-spacing="1">{esc(label)}</text>'
        if i:
            out += f'<rect x="{x-24}" y="272" width="4" height="52" fill="{LINE}"/>'
    return out


def build(d):
    langs = d["langs"] or [("NONE", 1)]
    total = sum(v for _, v in langs)
    top = langs[:6]
    top = top + [("-", 0)] * (3 - len(top)) if len(top) < 3 else top
    mx = max(v for _, v in top) or 1
    items = [(n, max(.2, (v / mx) ** .35) if v else .2) for n, v in top]  # sqrt is too flat for 1-lang-dominant repos
    chars = "".join(sorted({ch for ch in "".join(n for n, _ in top) + "0123456789.%-:[]/ UPDATEDSTAPUBLICEOWRFLNGHYCBMVIQ" if ch}))
    css = lambda fam, f: f"@font-face{{font-family:'{fam}';src:url(data:font/woff;base64,{base64.b64encode((HERE/'fonts'/f).read_bytes()).decode()}) format('woff')}}"
    style = (css("Press", "press.woff") + css("Pixelify", "pixelify.woff") +
             ".p{font-family:'Press',monospace}.x{font-family:'Pixelify',monospace}"
             ".seg{animation:pop .4s steps(3) both}@keyframes pop{from{opacity:0}to{opacity:1}}"
             ".pulse{animation:pl 3.2s steps(4) infinite alternate}@keyframes pl{from{opacity:.78}to{opacity:1}}"
             "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    today = datetime.date.today().isoformat()
    body = (
        f'<rect width="1000" height="340" fill="{INK}"/>'
        f'<rect x="12" y="12" width="976" height="316" fill="{PANEL}"/>{frame(8, 8, 984, 324, CY)}'
        f'<text class="p" x="40" y="46" font-size="12" fill="{CY}">[ LANGUAGE RADAR ]</text>'
        f'<text class="p" x="530" y="46" font-size="12" fill="{VI}">[ TOP SKILLS ]</text>'
        f'<text class="x" x="960" y="46" font-size="12" fill="{DIM}" text-anchor="end">UPDATED {today}</text>'
        f'<rect x="496" y="62" width="4" height="190" fill="{LINE}"/><rect x="24" y="258" width="952" height="4" fill="{LINE}"/>'
        f'{radar(250, 152, 64, items)}{bars(530, 90, langs, total)}'
        f'{counters([("PUBLIC REPOS", d["repos"]), ("STARS", d["stars"]), ("FOLLOWERS", d["followers"]), ("LANGUAGES", len(d["langs"]))])}'
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 340" width="1000" height="340" shape-rendering="crispEdges" role="img" '
            f'aria-label="GitHub stats: {esc(d["repos"])} public repos, {esc(d["stars"])} stars, {esc(d["followers"])} followers, top language {esc(langs[0][0])}.">'
            f'<style>{style}</style>{body}</svg>')


if __name__ == "__main__":
    assert esc("<&>") == "&lt;&amp;&gt;"
    out = Path(os.environ.get("OUT_DIR", "dist")); out.mkdir(parents=True, exist_ok=True)
    (out / "stats.svg").write_text(build(collect()), encoding="utf-8")
    print("wrote", out / "stats.svg")
