"""Replace <text> with glyph paths, so no browser font setting can change text widths (stdlib only).
table: {css class: {"upm": units, "g": {char: [advance, path d]}}}"""
import re
from html import unescape

TEXT = re.compile(r"<text ([^>]*)>([^<]*)</text>")
ATTR = re.compile(r'([\w-]+)="([^"]*)"')


def outline(body, table):
    used = {}

    def one(m):
        a = dict(ATTR.findall(m[1]))
        key, *classes = a.pop("class").split()
        font = table[key]
        x, y, size = float(a.pop("x")), float(a.pop("y")), float(a.pop("font-size"))
        uses, w = "", 0
        for ch in unescape(m[2]):
            ch = ch if ch in font["g"] else "?"
            adv, d = font["g"][ch]
            if d:
                gid = f"g{key}{ord(ch)}"
                used[gid] = d
                uses += f'<use href="#{gid}" x="{w}"/>'
            w += adv
        scale = size / font["upm"]
        x -= {"middle": .5, "end": 1}.get(a.pop("text-anchor", ""), 0) * w * scale
        if classes:
            a["class"] = " ".join(classes)
        rest = "".join(f' {k}="{v}"' for k, v in a.items())
        return f'<g{rest}><g transform="translate({x:g},{y:g}) scale({scale:g})">{uses}</g></g>'

    out = TEXT.sub(one, body)
    assert "<text" not in out, "unconverted <text>"
    return "<defs>" + "".join(f'<path id="{i}" class="gl" d="{d}"/>' for i, d in used.items()) + "</defs>" + out
