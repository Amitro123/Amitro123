"""Draws the SVGs on the profile page, in a light and a dark version.

    pip install fonttools
    python art/build.py path/to/Rubik.ttf   # github.com/google/fonts, ofl/rubik (variable font)

GitHub shows SVGs as images, so they cannot load a font: every letter is drawn as a path.
Each picture's resting state is its final frame, which is what "reduce motion" shows.
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent
THEMES = {
    "light": dict(ink="#1b2130", soft="#596273", idle="#e3e7ee", line="#c3cad6",
                  good="#2f5bea", bad="#d9472b", good_text="#2f5bea", bad_text="#c93f24"),
    "dark": dict(ink="#eef1f7", soft="#9aa4b5", idle="#2b323e", line="#4a5464",
                 good="#3d67f5", bad="#d9502f", good_text="#7d9dff", bad_text="#ff8468"),
}

WHITE = "#ffffff"


class Face:
    def __init__(self, path, weight):
        self.font = instantiateVariableFont(TTFont(path), {"wght": weight})
        self.cmap = self.font.getBestCmap()
        self.glyphs = self.font.getGlyphSet()
        self.upm = self.font["head"].unitsPerEm

    def width(self, text, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in text) * size / self.upm

    def draw(self, text, x, y, size, fill, anchor="start", extra=""):
        """Left to right, in the order given: callers pass single Hebrew letters."""
        x -= {"start": 0, "middle": .5, "end": 1}[anchor] * self.width(text, size)
        k = size / self.upm
        pen = SVGPathPen(self.glyphs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        for c in text:
            glyph = self.glyphs[self.cmap[ord(c)]]
            glyph.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += glyph.width * k
        return f'<path fill="{fill}" {extra} d="{pen.getCommands()}"/>'


def page(w, h, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><style>{css}'
            "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
            f"</style>{body}</svg>\n")


def frames(name, *steps):
    return f"@keyframes {name}{{" + "".join(f"{p}{{{s}}}" for p, s in steps) + "}"


def hero(t, bold, text):
    """The name in the order a naive extractor returns it, then in reading order."""
    w, h, size, gap, space, top = 800, 400, 76, 8, 34, 230
    read = "עמית רוזן"
    letters = read.replace(" ", "")
    n = len(letters)
    row = n * size + (n - 2) * gap + space
    left = (w - row) / 2

    def slot(i, brk):
        return left + i * (size + gap) + (space - gap if i >= brk else 0)

    css = "g,rect,path{animation-duration:11s;animation-iteration-count:infinite}"
    body = bold.draw("Amit Rosen", w / 2, 62, 58, t["ink"], "middle")
    body += text.draw("I give coding agents what they’re missing:", w / 2, 108, 27, t["soft"], "middle")
    body += text.draw("memory, checks and Hebrew.", w / 2, 142, 27, t["soft"], "middle")
    css += frames("before", ("0%,16%", "opacity:1"), ("20%,95%", "opacity:0"), ("99%,100%", "opacity:1"))
    css += frames("after", ("0%,40%", "opacity:0"), ("45%,92%", "opacity:1"), ("95%,100%", "opacity:0"))
    css += ".b{opacity:0;animation-name:before}.a{animation-name:after}"

    for i, c in enumerate(letters):
        end, start = slot(n - 1 - i, 4), slot(i, 4)
        dx = start - end
        pair = min(i, n - 1 - i)
        a = 16 + pair * 4
        b = a + 12
        lift = (-1 if i < n / 2 else 1) * (66 - pair * 5)
        css += frames(f"x{i}", (f"0%,{a}%", f"transform:translateX({dx:g}px);animation-timing-function:cubic-bezier(.6,0,.3,1)"),
                      (f"{b}%,94%", "transform:none;animation-timing-function:cubic-bezier(.6,0,.3,1)"),
                      ("99%,100%", f"transform:translateX({dx:g}px)"))
        css += frames(f"y{i}", (f"0%,{a}%", "transform:none;animation-timing-function:ease-out"),
                      (f"{(a + b) / 2:g}%", f"transform:translateY({lift}px);animation-timing-function:ease-in"),
                      (f"{b}%,100%", "transform:none"))
        for part, wrong, right in (("t", t["idle"], t["good"]), ("i", t["ink"], WHITE)):
            css += frames(f"{part}{i}", (f"0%,{b - 2}%", f"fill:{wrong}"), (f"{b}%,94%", f"fill:{right}"),
                          ("96%,100%", f"fill:{wrong}"))
            css += f".{part}{i}{{animation-name:{part}{i}}}"
        css += f".x{i}{{animation-name:x{i}}}.y{i}{{animation-name:y{i}}}"
        body += (f'<g class="x{i}"><g class="y{i}"><rect class="t{i}" x="{end:g}" y="{top}" width="{size}" '
                 f'height="{size}" rx="10" fill="{t["good"]}"/>'
                 + bold.draw(c, end + size / 2, top + 54, 50, WHITE, "middle", f'class="i{i}"') + "</g></g>")
    body += text.draw("what the agent gets", w / 2, 384, 24, t["bad_text"], "middle", 'class="b"')
    body += text.draw("what the page says", w / 2, 384, 24, t["good_text"], "middle", 'class="a"')
    return page(w, h, css, body)


def memory(t, bold, text):
    """Entries land in a log; the third repeat of one mistake becomes a rule."""
    w, h, s = 800, 170, 44
    kinds = [0, 1, 0, 0, 1, 0, 1]
    # opens on its finished frame, so the first glance is never an empty log
    css = "g,rect,path{animation-delay:-6.6s;animation-duration:10s;animation-iteration-count:infinite}"
    body = ""
    hits = 0
    for i, bad in enumerate(kinds):
        x, y, a = 40 + i * (s + 10), 46, 4 + i * 6
        css += frames(f"d{i}", (f"0%,{a}%", "opacity:0;transform:translateY(-36px);animation-timing-function:ease-out"),
                      (f"{a + 5}%,94%", "opacity:1;transform:none"), ("98%,100%", "opacity:0;transform:none"))
        css += f".d{i}{{animation-name:d{i}}}"
        body += (f'<rect x="{x + 1}" y="{y + 1}" width="{s - 2}" height="{s - 2}" rx="6" fill="none" '
                 f'stroke="{t["idle"]}" stroke-width="2"/>')
        body += (f'<g class="d{i}"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="7" '
                 f'fill="{t["bad"] if bad else t["idle"]}"/>')
        if bad:
            hits += 1
            body += bold.draw(str(hits), x + s / 2, y + 32, 28, WHITE, "middle")
        body += "</g>"
    css += frames("rule", ("0%,56%", "opacity:0;transform:translateX(-40px);animation-timing-function:cubic-bezier(.2,.8,.2,1)"),
                  ("64%,94%", "opacity:1;transform:none"), ("98%,100%", "opacity:0;transform:none"))
    css += frames("dash", ("0%,48%", "stroke-dashoffset:90"), ("57%,94%", "stroke-dashoffset:0"),
                  ("98%,100%", "stroke-dashoffset:90"))
    css += ".rule{animation-name:rule}.dash{stroke-dasharray:90;animation-name:dash}"
    body += (f'<path class="dash" d="M424 68H496M484 56l12 12l-12 12" fill="none" stroke="{t["line"]}" '
             'stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    body += ('<rect x="521" y="35" width="238" height="66" rx="9" fill="none" '
             f'stroke="{t["idle"]}" stroke-width="2"/>')
    body += (f'<g class="rule"><rect x="520" y="34" width="240" height="68" rx="10" fill="{t["good"]}"/>'
             + bold.draw("one rule", 640, 79, 32, WHITE, "middle") + "</g>")
    body += text.draw("the same mistake, three times", 40, 140, 24, t["soft"])
    body += text.draw("once you approve it", 640, 140, 24, t["soft"], "middle")
    return page(w, h, css, body)


def checks(t, bold, text):
    """A change is sent back by the reviewers once, then passes."""
    w, h, s = 800, 170, 48
    names = ["spec", "build", "checks", "review", "approve"]
    xs = [88 + i * 156 for i in range(5)]
    y = 46
    css = "g,rect,path{animation-delay:-10.2s;animation-duration:12s;animation-iteration-count:infinite}"
    body = f'<path d="M{xs[0]} {y + s / 2}H{xs[-1]}" stroke="{t["line"]}" stroke-width="4"/>'
    for x, name in zip(xs, names):
        body += (f'<rect x="{x - 33}" y="{y - 9}" width="66" height="66" rx="13" fill="{t["idle"]}"/>'
                 + text.draw(name, x, 140, 24, t["soft"], "middle"))
    # (percent, station): it waits at each station, and review sends it back to build once
    stops = [(0, 0), (8, 0), (13, 1), (20, 1), (25, 2), (30, 2), (35, 3), (43, 3),
             (50, 1), (57, 1), (62, 2), (66, 2), (71, 3), (77, 3), (82, 4), (100, 4)]
    end = xs[-1]
    css += frames("go", *[(f"{p}%", f"transform:translateX({xs[i] - end}px);animation-timing-function:ease-in-out")
                          for p, i in stops])
    css += frames("tone", ("0%,37%", f"fill:{t['ink']}"), ("39%,54%", f"fill:{t['bad']}"),
                  ("57%,80%", f"fill:{t['ink']}"), ("83%,100%", f"fill:{t['good']}"))
    css += frames("tick", ("0%,83%", "stroke-dashoffset:40"), ("87%,100%", "stroke-dashoffset:0"))
    css += frames("show", ("0%", "opacity:0"), ("3%,96%", "opacity:1"), ("100%", "opacity:0"))
    css += ".go{animation-name:go}.tone{animation-name:tone}.tick{stroke-dasharray:40;animation-name:tick}.show{animation-name:show}"
    body += (f'<g class="show"><g class="go"><rect class="tone" x="{end - s / 2}" y="{y}" width="{s}" height="{s}" rx="8" '
             f'fill="{t["good"]}"/><path class="tick" d="M{end - 11} {y + 25}l8 8l15 -17" fill="none" stroke="{WHITE}" '
             'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    return page(w, h, css, body)


if __name__ == "__main__":
    bold, text = Face(sys.argv[1], 700), Face(sys.argv[1], 400)
    for theme, colors in THEMES.items():
        for draw in (hero, memory, checks):
            (OUT / f"{draw.__name__}-{theme}.svg").write_text(draw(colors, bold, text), encoding="utf-8")
