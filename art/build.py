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
                  good="#2f5bea", bad="#d9472b"),
    "dark": dict(ink="#eef1f7", soft="#9aa4b5", idle="#2b323e", line="#4a5464",
                 good="#3d67f5", bad="#d9502f"),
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
    """One agent run as a trace: each step has a bar and a cost, and a failed check causes a retry."""
    w, h, left, top, pitch = 800, 452, 40, 186, 40
    # step, cost, [(start, end, passed)] on a 0-100 time axis; the figures are a made-up sample
    steps = [("plan", "$0.002", [(0, 12, True)]),
             ("retrieve", "$0.001", [(12, 30, True)]),
             ("act", "$0.014", [(30, 46, True), (56, 72, True)]),
             ("check", "$0.003", [(46, 56, False), (72, 82, True)]),
             ("answer", "$0.006", [(82, 100, True)])]
    x0, scale = 180, 4.7
    at = lambda v: 6 + v * .5  # the run plays between 6% and 56% of the loop, then holds

    # opens on its finished frame, like the strips below
    css = ("g,rect,path{animation-delay:-8.4s;animation-duration:12s;animation-iteration-count:infinite}"
           "rect{transform-box:fill-box;transform-origin:left}")
    body = bold.draw("Amit Rosen", w / 2, 62, 58, t["ink"], "middle")
    body += text.draw("AI Solutions Architect", w / 2, 104, 30, t["ink"], "middle")
    body += text.draw("Enterprise AI, agents, RAG, observability, FinOps", w / 2, 140, 25, t["soft"], "middle")
    n = 0
    for row, (name, cost, spans) in enumerate(steps):
        y = top + row * pitch
        body += text.draw(name, left, y + 23, 24, t["soft"])
        body += f'<path d="M{x0} {y + 15}H{x0 + 100 * scale:g}" stroke="{t["idle"]}" stroke-width="2"/>'
        for start, end, passed in spans:
            css += frames(f"s{n}", (f"0%,{at(start):g}%", "transform:scaleX(0)"),
                          (f"{at(end):g}%,95%", "transform:none;opacity:1"), ("99%", "transform:none;opacity:0"),
                          ("100%", "transform:scaleX(0);opacity:0"))
            css += f".s{n}{{animation-name:s{n};animation-timing-function:linear}}"
            body += (f'<rect class="s{n}" x="{x0 + start * scale:g}" y="{y}" width="{(end - start) * scale:g}" '
                     f'height="30" rx="6" fill="{t["good"] if passed else t["bad"]}"/>')
            n += 1
        done = at(spans[-1][1])
        css += frames(f"c{row}", (f"0%,{done:g}%", "opacity:0"), (f"{done + 2:g}%,95%", "opacity:1"), ("99%,100%", "opacity:0"))
        css += f".c{row}{{animation-name:c{row}}}"
        body += text.draw(cost, 760, y + 23, 24, t["soft"], "end", f'class="c{row}"')
    y = top + len(steps) * pitch + 8
    body += f'<path d="M{left} {y}H760" stroke="{t["line"]}" stroke-width="2"/>'
    body += text.draw("a sample run, every step traced", left, y + 36, 24, t["soft"])
    body += bold.draw("$0.026", 760, y + 36, 26, t["ink"], "end", 'class="c4"')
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
