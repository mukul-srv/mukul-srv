"""Generate dist/stats.svg and stats-m.svg (phone layout) from the GitHub REST API (stdlib only).
Usage: GITHUB_TOKEN=... python .github/stats/gen_stats.py [owner]"""
import datetime, json, math, os, sys, textwrap, urllib.request
from html import escape
from pathlib import Path

from outline import outline

HERE = Path(__file__).parent
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf-8"))
INK, PANEL, LINE, CY, VI, BONE, DIM, GOLD = "#070b14", "#0c1526", "#173250", "#25d6ca", "#9b6bff", "#cddfe4", "#8aa3bd", "#ffc83d"
OWNER = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "mukul-srv")


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "stats-gen"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    repos = [r for r in api(f"/users/{OWNER}/repos?per_page=100&type=owner") if not r["fork"]]  # shortcut: first 100 repos, paginate past that
    return {
        "repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "followers": api(f"/users/{OWNER}")["followers"],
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


def radar(cx, cy, R, items, size=19):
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
    for k in (1 / 3, 2 / 3, 1):
        g += '<polygon fill="none" stroke="%s" stroke-width="2" points="%s"/>' % (LINE, " ".join(f"{cx+R*k*math.cos(a):.0f},{cy+R*k*math.sin(a):.0f}" for a in ang))
    for a in ang:
        g += f'<line stroke="{LINE}" stroke-width="2" x1="{cx}" y1="{cy}" x2="{cx+R*math.cos(a):.0f}" y2="{cy+R*math.sin(a):.0f}"/>'
    lab = ""
    for (name, _), a in zip(items, ang):
        lx, ly = cx + (R + 18) * math.cos(a), cy + (R + 18) * math.sin(a) + 4
        anchor = "middle" if abs(math.cos(a)) < .3 else ("start" if math.cos(a) > 0 else "end")
        lab += f'<text class="j" x="{lx:.0f}" y="{ly:.0f}" font-size="{size}" fill="{BONE}" text-anchor="{anchor}">{esc(name)}</text>'
    dots = "".join(f'<rect x="{px-3:.0f}" y="{py-3:.0f}" width="6" height="6" fill="{BONE}"/>' for px, py in pts)
    return f'<g>{g}</g><g class="pulse"><g fill="{CY}" opacity=".28">{fill}</g><g fill="{CY}">{edge}</g>{dots}</g>{lab}'


SHORT = {"orchestration": "ORCHESTRATION", "harness": "HARNESS", "structured": "STRUCTURED", "ondevice": "ON-DEVICE", "testing": "EVALS", "shipping": "SHIPPING"}
RANK_COL = {"S": GOLD, "A": CY, "B": VI, "C": BONE, "D": DIM, "E": DIM}


def rows(x, y0, stats):
    out = ""
    for i, st in enumerate(stats):
        y = y0 + i * 56
        col = RANK_COL.get(st["rank"], DIM)
        out += f'<rect x="{x}" y="{y}" width="38" height="38" fill="{LINE}"/><rect x="{x+4}" y="{y+4}" width="30" height="30" fill="{PANEL}" stroke="{col}" stroke-width="2"/>'
        out += f'<text class="p" x="{x+19}" y="{y+26}" font-size="14" fill="{col}" text-anchor="middle">{esc(st["rank"])}</text>'
        out += f'<text class="j" x="{x+52}" y="{y+16}" font-size="22" fill="{BONE}">{esc(st["label"])}</text>'
        out += f'<text class="p" x="{x+436}" y="{y+16}" font-size="14" fill="{col}" text-anchor="end">{st["score"]}</text>'
        filled = round(st["score"] / 100 * 22)
        for s_ in range(22):
            on = s_ < filled
            anim = f' class="seg" style="animation-delay:{(i*22+s_)*14}ms"' if on else ""
            out += f'<rect{anim} x="{x+52+s_*18}" y="{y+22}" width="14" height="8" fill="{col if on else LINE}"/>'
        out += f'<text class="j" x="{x+52}" y="{y+48}" font-size="17" fill="{DIM}">{esc(st["evidence"])}</text>'
    return out


def counters(items, y):
    out = ""
    for i, (label, val) in enumerate(items):
        x = 40 + i * 232
        out += f'<text class="p" x="{x}" y="{y}" font-size="20" fill="{CY}">{esc(val)}</text><text class="j" x="{x}" y="{y+24}" font-size="17" fill="{DIM}">{esc(label)}</text>'
        if i:
            out += f'<rect x="{x-24}" y="{y-24}" width="4" height="52" fill="{LINE}"/>'
    return out


def document(w, h, body, d, sk):
    style = (".gl{shape-rendering:geometricPrecision}"
             ".seg{animation:pop .4s steps(3) both}@keyframes pop{from{opacity:0}to{opacity:1}}"
             ".pulse{animation:pl 3.2s steps(4) infinite alternate}@keyframes pl{from{opacity:.78}to{opacity:1}}"
             "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="crispEdges" role="img" '
            f'aria-label="Skill assessment by {esc(sk["assessed_by"])}: total {sk["total_points"]} of {sk["max_points"]}, overall rank {esc(sk["overall_rank"])}. '
            + "; ".join(f'{esc(s["label"])} {s["score"]} rank {esc(s["rank"])}' for s in sk["stats"])
            + f'. {esc(d["repos"])} public repos, {esc(d["stars"])} stars, {esc(d["followers"])} followers.">'
            f'<style>{style}</style>{outline(body, GLYPHS)}</svg>')


def build(d, sk):
    stats = sk["stats"]
    items = [(SHORT.get(s["key"], s["label"]), max(.08, (s["score"] - 40) / 60)) for s in stats]  # radar scale 40-100
    H = 520
    body = (
        f'<rect width="1000" height="{H}" fill="{INK}"/>'
        f'<rect x="12" y="12" width="976" height="{H-24}" fill="{PANEL}"/>{frame(8, 8, 984, H - 16, CY)}'
        f'<text class="p" x="40" y="50" font-size="14" fill="{CY}">[ SKILL ASSESSMENT ]</text>'
        f'<text class="p" x="960" y="50" font-size="14" fill="{VI}" text-anchor="end">TOTAL {sk["total_points"]}/{sk["max_points"]} · RANK {esc(sk["overall_rank"])}</text>'
        f'<rect x="24" y="64" width="952" height="4" fill="{LINE}"/><rect x="494" y="84" width="4" height="330" fill="{LINE}"/>'
        f'{radar(250, 240, 118, items)}'
        f'<text class="j" x="250" y="408" font-size="17" fill="{DIM}" text-anchor="middle">radar scale 40 to 100</text>'
        f'{rows(520, 86, stats)}'
        f'<rect x="24" y="428" width="952" height="4" fill="{LINE}"/>'
        f'{counters([("PUBLIC REPOS", d["repos"]), ("STARS", d["stars"]), ("FOLLOWERS", d["followers"])], 464)}'
        f'<text class="j" x="960" y="470" font-size="17" fill="{DIM}" text-anchor="end">assessed by {esc(sk["assessed_by"])} from repo evidence · {esc(sk["assessed_on"])}</text>'
        f'<text class="j" x="960" y="492" font-size="17" fill="{DIM}" text-anchor="end">scores are my honest estimate, not a test</text>'
    )
    return document(1000, H, body, d, sk)


def build_narrow(d, sk):
    """Stacked 480-wide layout for phones; text >= 17 units."""
    stats = sk["stats"]
    items = [(SHORT.get(s["key"], s["label"]), max(.08, (s["score"] - 40) / 60)) for s in stats]
    t = lambda x, y, v, size, col, cls="j", anchor="start": f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}">{esc(v)}</text>'
    rule = lambda y: f'<rect x="24" y="{y}" width="432" height="4" fill="{LINE}"/>'
    body = (t(240, 52, "[ SKILL ASSESSMENT ]", 18, CY, "p", "middle")
            + t(240, 86, f'TOTAL {sk["total_points"]}/{sk["max_points"]} · RANK {sk["overall_rank"]}', 17, VI, "p", "middle")
            + rule(104) + radar(240, 262, 112, items, 22) + t(240, 436, "radar scale 40 to 100", 20, DIM, anchor="middle") + rule(454))
    y = 482
    for i, st in enumerate(stats):
        col = RANK_COL.get(st["rank"], DIM)
        body += f'<rect x="28" y="{y}" width="38" height="38" fill="{LINE}"/><rect x="32" y="{y+4}" width="30" height="30" fill="{PANEL}" stroke="{col}" stroke-width="2"/>'
        body += t(47, y + 28, st["rank"], 17, col, "p", "middle") + t(80, y + 17, st["label"], 25, BONE) + t(452, y + 17, st["score"], 17, col, "p", "end")
        filled = round(st["score"] / 100 * 22)
        for k in range(22):
            on = k < filled
            anim = f' class="seg" style="animation-delay:{(i*22+k)*14}ms"' if on else ""
            body += f'<rect{anim} x="{80+k*17}" y="{y+26}" width="13" height="10" fill="{col if on else LINE}"/>'
        lines = textwrap.wrap(st["evidence"], 50)  # Jersey averages 0.37em, so 50 chars fit 424 units at size 21
        body += "".join(t(28, y + 62 + j * 23, line, 21, DIM) for j, line in enumerate(lines))
        y += 62 + len(lines) * 23 + 20
    body += rule(y - 6)
    for i, (label, val) in enumerate((("PUBLIC REPOS", d["repos"]), ("STARS", d["stars"]), ("FOLLOWERS", d["followers"]))):
        body += t(100 + i * 140, y + 34, val, 22, CY, "p", "middle") + t(100 + i * 140, y + 60, label, 21, DIM, anchor="middle")
    body += (t(240, y + 100, f'assessed by {sk["assessed_by"]} from repo evidence', 20, DIM, anchor="middle")
             + t(240, y + 122, sk["assessed_on"], 20, DIM, anchor="middle")
             + t(240, y + 144, "scores are my honest estimate, not a test", 20, DIM, anchor="middle"))
    H = y + 172
    bg = f'<rect width="480" height="{H}" fill="{INK}"/><rect x="12" y="12" width="456" height="{H-24}" fill="{PANEL}"/>{frame(8, 8, 464, H - 16, CY)}'
    return document(480, H, bg + body, d, sk)


if __name__ == "__main__":
    assert esc("<&>") == "&lt;&amp;&gt;"
    sk = json.loads((HERE / "skills.json").read_text(encoding="utf-8"))
    assert sk["total_points"] == sum(s["score"] for s in sk["stats"]), "total_points must equal the sum of scores"
    out = Path(os.environ.get("OUT_DIR", "dist")); out.mkdir(parents=True, exist_ok=True)
    d = collect()
    for name, fn in (("stats.svg", build), ("stats-m.svg", build_narrow)):
        (out / name).write_text(fn(d, sk), encoding="utf-8")
        print("wrote", out / name)
