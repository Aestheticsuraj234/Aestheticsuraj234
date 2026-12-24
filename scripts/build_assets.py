"""Builds every SVG in assets/. Run: pip install fonttools && python scripts/build_assets.py

Type is outlined, so nothing loads from outside: Instrument Sans, JetBrains Mono and Unbounded (all OFL).
Edit ABOUT, GRID and PILLS below to change the text and the tech stack.
"""
import json
import math
import re
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parent.parent
STATS = json.loads((ROOT / "scripts/stats.json").read_text())
ICONS = json.loads((ROOT / "scripts/icons.json").read_text())
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()

ABOUT = [  # each line is a list of (text, colour role)
    [("const ", "key"), ("suraj ", "name"), ("= {", "txt")],
    [("  role: ", "prop"), ('"Full-stack and AI engineer"', "str"), (",", "txt")],
    [("  location: ", "prop"), ('"India"', "str"), (",", "txt")],
    [],
    [("  building: ", "prop"), ("[", "txt")],
    [('    "AI agents"', "str"), (",", "txt")],
    [('    "Full-stack products"', "str")],
    [("  ],", "txt")],
    [],
    [("  teaching: ", "prop"), ("[", "txt")],
    [('    "YouTube, @codebysuraj"', "str"), (",", "txt")],
    [('    "ChaiCode"', "str")],
    [("  ],", "txt")],
    [],
    [("  tech: ", "prop"), ("{", "txt")],
    [("    frontend: ", "prop"), ("[", "txt"), ('"React"', "str"), (", ", "txt"), ('"Next.js"', "str"), ("],", "txt")],
    [("    backend: ", "prop"), ("[", "txt"), ('"Node.js"', "str"), (", ", "txt"), ('"Spring Boot"', "str"), ("],", "txt")],
    [("    mobile: ", "prop"), ("[", "txt"), ('"Expo"', "str"), ("],", "txt")],
    [("    ai: ", "prop"), ("[", "txt"), ('"LangGraph"', "str"), (", ", "txt"), ('"MCP"', "str"), ("],", "txt")],
    [("    data: ", "prop"), ("[", "txt"), ('"PostgreSQL"', "str"), (", ", "txt"), ('"Redis"', "str"), ("]", "txt")],
    [("  }", "txt")],
    [("};", "txt")],
]
GRID = ["TypeScript", "JavaScript", "OpenJDK", "Python", "HTML5", "CSS", "React", "Next.js", "Tailwind CSS", "Expo",
        "Node.js", "Express", "Spring Boot", "Hono", "Bun", "PostgreSQL", "MongoDB", "Redis", "Prisma", "Drizzle",
        "Supabase", "Apache Kafka", "Docker", "Git", "GitHub", "pnpm", "Prometheus", "Grafana", "Rust", "FFmpeg"]
PILLS = [("LangChain", 0), ("LangGraph", 0), ("Vercel AI SDK", "Vercel"), ("MCP", "Model Context Protocol"), ("Ollama", 0), ("Pinecone", "#1c17ff"),
         ("Inngest", "#5b5bd6"), ("BullMQ", "#c8102e"), ("React Query", 0), ("Zustand", "#7a5230"), ("shadcn/ui", 0), ("Socket.io", 0),
         ("Clerk", 0), ("Better Auth", 0), ("Turborepo", 0), ("Vitest", 0), ("GitHub Actions", 0)]
BRAND = {"OpenJDK": "#e76f00"}
LANG = {"TypeScript": "#3178c6", "JavaScript": "#f1e05a", "Java": "#b07219", "HTML": "#e34c26", "CSS": "#8a5cc4", "Python": "#3572a5",
        "Jupyter Notebook": "#da5b0b", "SCSS": "#c6538c", "C#": "#178600", "Rust": "#dea584", "Shell": "#89e051", "Go": "#00add8"}
THEMES = {
    "dark": dict(card="#161b28", edge="#232a3b", title="#7aa2f7", text="#43c6ac", soft="#8f9bb8", ink="#e6ebf7", hue="#bf91f3", chip="#232a3b",
                 key="#7aa2f7", name="#7dcfff", prop="#73daca", str="#ffb27a", txt="#c0caf5"),
    "light": dict(card="#f4f6fc", edge="#d8deec", title="#2a56c6", text="#0b7567", soft="#5b6680", ink="#1f2433", hue="#8a4fe0", chip="#e4e9f6",
                  key="#2a56c6", name="#0b6fa4", prop="#0b7567", str="#a8480a", txt="#333b52"),
}


class Face:
    def __init__(self, name):
        self.f = TTFont(ROOT / f"scripts/fonts/{name}-normal.woff")
        self.cmap, self.gs, self.upm = self.f.getBestCmap(), self.f.getGlyphSet(), self.f["head"].unitsPerEm

    def width(self, s, size, track=0):
        return sum(self.gs[self.cmap[ord(c)]].width * size / self.upm + track for c in s)

    def text(self, s, x, y, size, fill, anchor="start", track=0):
        k = size / self.upm
        if anchor != "start":
            x -= self.width(s, size, track) / (2 if anchor == "middle" else 1)
        d = []
        for c in s:
            g = self.gs[self.cmap[ord(c)]]
            p = SVGPathPen(self.gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            g.draw(TransformPen(p, (k, 0, 0, -k, x, y)))
            d.append(p.getCommands())
            x += g.width * k + track
        return f'<path d="{"".join(d)}" fill="{fill}"/>'


REG, MED, SEMI = (Face(f"instrument-sans-latin-{w}") for w in (400, 500, 600))
MONO, WIDE = Face("jetbrains-mono-latin-500"), Face("unbounded-latin-800")


def save(name, w, h, body, title):
    (ROOT / "assets" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" role="img">'
        f"<title>{escape(title)}</title>{body}</svg>\n")


def at(x, y, body, scale=1):
    return f'<g transform="translate({x:g} {y:g}) scale({scale:g})">{body}</g>'


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{extra}/>'


def card(w, h, t):
    return rect(.5, .5, w - 1, h - 1, t["card"], 8, f' stroke="{t["edge"]}"')


def rgb(c):
    return [int(c[i:i+2], 16) for i in (1, 3, 5)]


def on(c):
    r, g, b = [(v / 255) ** 2.2 for v in rgb(c)]
    return "#ffffff" if .2126 * r + .7152 * g + .0722 * b < .36 else "#15181f"


def day(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m)-1]} {y}"


def noise(i):
    """Repeatable pseudo-random number from 0 to 1."""
    return math.sin(i * 127.1 + 11.7) * 43758.5453 % 1


# ---------------------------------------------------------------- artwork
def skyline(w, base, tall, bw, fill, lit, seed, chance):
    b, x, i = "", -6, seed
    while x < w:
        ww, hh = bw * (.7 + noise(i) * .8), tall * (.35 + noise(i + 50) * .65)
        b += rect(x, base - hh, ww, hh + 1, fill)
        for r in range(int(hh // 13) - 1):
            for c in range(int(ww // 10) - 1):
                if noise(i * 31 + r * 7 + c * 3) < chance:
                    b += rect(x + 7 + c * 10, base - hh + 9 + r * 13, 4.5, 6, lit[int(noise(i + r * 5 + c) * len(lit))], .5)
        x += ww + 2
        i += 1
    return b


def banner(w, h, size, sub, lines):
    b = ('<defs><linearGradient id="s" x2="1" y2="1"><stop stop-color="#0d1630"/><stop offset=".55" stop-color="#27407a"/><stop offset="1" stop-color="#c8764f"/></linearGradient>'
         f'<linearGradient id="f" x2="1"><stop stop-color="#0b1228" stop-opacity=".97"/><stop offset=".5" stop-color="#0b1228" stop-opacity=".72"/><stop offset="1" stop-color="#0b1228" stop-opacity=".08"/></linearGradient>'
         f'<clipPath id="c"><rect width="{w}" height="{h}" rx="8"/></clipPath></defs><g clip-path="url(#c)">') + rect(0, 0, w, h, "url(#s)")
    for i in range(6):  # beams of light across the glass
        x = w * (.32 + i * .13)
        b += f'<path d="M{x:.0f} 0h{w*.045:.0f}L{x-h*.7+w*.045:.0f} {h}h-{w*.045:.0f}Z" fill="#ffffff" opacity="{.05+.03*(i%3):.2f}"/>'
    b += f'<g opacity=".55">{skyline(w, h, h*.72, 46, "#1c2f60", ["#ffd58a", "#9fc3ff"], 3, .18)}</g>'
    b += skyline(w, h, h * .46, 38, "#0c1531", ["#ffc56b", "#ffe2a8", "#7fb0ff"], 40, .26)
    b += rect(0, 0, w, h, "url(#f)")
    y = h * (.47 if len(lines) == 1 else .33)
    for i, l in enumerate(lines):
        b += WIDE.text(l, w * .045, y + i * size * 1.12, size, "#ffffff")
    y += (len(lines) - 1) * size * 1.12 + size * .85
    for i, l in enumerate(sub):
        b += MED.text(l, w * .047, y + i * 23, 18.5 if len(lines) == 1 else 16.5, "#dbe5ff")
    save("banner" if len(lines) == 1 else "banner-mobile", w, h, b + "</g>", "Suraj Kumar Jha. " + " ".join(sub))


def desk(w, h):
    """An engineer at a desk by the window, in the evening."""
    dy = h - 200  # desk line
    b = ('<defs><linearGradient id="k" x2="0" y2="1"><stop stop-color="#1a1d4b"/><stop offset=".5" stop-color="#6a3f86"/><stop offset=".82" stop-color="#ef7f6a"/><stop offset="1" stop-color="#ffc07a"/></linearGradient>'
         '<radialGradient id="g"><stop stop-color="#8fd3ff" stop-opacity=".5"/><stop offset="1" stop-color="#8fd3ff" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="l"><stop stop-color="#ffc978" stop-opacity=".55"/><stop offset="1" stop-color="#ffc978" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="a"><rect width="{w}" height="{h}" rx="8"/></clipPath><clipPath id="v"><rect x="34" y="34" width="{w-68}" height="{dy-84}"/></clipPath></defs><g clip-path="url(#a)">')
    b += rect(0, 0, w, h, "#1b1830") + rect(24, 24, w - 48, dy - 64, "#0f0d1f", 4)
    b += '<g clip-path="url(#v)">' + rect(34, 34, w - 68, dy - 84, "url(#k)")
    b += f'<path d="M{w*.82:.0f} 96a26 26 0 1 0 22 38a21 21 0 1 1 -22 -38Z" fill="#ffe9c9"/>'
    for i in range(26):
        b += f'<circle cx="{40+noise(i)*(w-80):.0f}" cy="{42+noise(i+90)*130:.0f}" r="{.7+noise(i+9):.1f}" fill="#fff" opacity=".7"/>'
    b += f'<g opacity=".75">{skyline(w, dy-48, 210, 44, "#4b2f6b", ["#ffd28a"], 12, .16)}</g>' + skyline(w, dy - 48, 130, 38, "#231a45", ["#ffc56b", "#ffe2a8", "#8fc4ff"], 70, .3)
    b += "</g>"
    for x in (w / 3, w * 2 / 3):
        b += rect(x - 3, 30, 6, dy - 74, "#0f0d1f")
    for i in range(9):  # raised blind
        b += rect(28, 28 + i * 8, w - 56, 4.5, "#352d57", 1)
    b += rect(24, 26, w - 48, 7, "#463c70", 2)
    # lamp
    b += f'<circle cx="78" cy="{dy-104}" r="120" fill="url(#l)"/>'
    b += f'<path d="M52 {dy}h52M78 {dy}V{dy-72}L62 {dy-122}" fill="none" stroke="#0d0b1a" stroke-width="6" stroke-linecap="round"/><path d="M40 {dy-112}L62 {dy-142}L98 {dy-116}Z" fill="#e2603a"/><path d="M42 {dy-111}L97 {dy-115}L70 {dy-104}Z" fill="#ffe0a0"/>'
    # monitor
    mx, my, mw, mh = 132, dy - 168, 196, 128
    b += f'<ellipse cx="{mx+mw/2}" cy="{my+mh/2}" rx="180" ry="140" fill="url(#g)"/>'
    b += rect(mx + mw / 2 - 9, my + mh, 18, 34, "#0d0b1a") + rect(mx + mw / 2 - 40, dy - 7, 80, 7, "#0d0b1a", 3) + rect(mx, my, mw, mh, "#0d0b1a", 7) + rect(mx + 6, my + 6, mw - 12, mh - 12, "#16233f", 3)
    cols = ["#7aa2f7", "#73daca", "#ffb27a", "#bf91f3", "#c0caf5"]
    for r in range(9):
        x = mx + 16 + [0, 1, 2, 2, 3, 2, 1, 1, 0][r] * 10
        for c in range(1 + int(noise(r + 5) * 3)):
            ww = 14 + noise(r * 4 + c) * 34
            b += rect(x, my + 16 + r * 11.5, ww, 4.5, cols[int(noise(r * 9 + c * 2) * 5)], 2)
            x += ww + 6
    # books, glass of chai, plant
    b += rect(346, dy - 12, 66, 12, "#c9503a", 1) + rect(350, dy - 23, 58, 11, "#e9b44c", 1) + rect(344, dy - 35, 60, 12, "#3f7fb5", 1)
    b += f'<path d="M360 {dy-67}h26l-4 32h-18Z" fill="#b8682f"/><path d="M360 {dy-67}h26l-1 7h-24Z" fill="#f3dcc0"/>'
    b += f'<path d="M368 {dy-76}q-5 -8 0 -15t0 -14M378 {dy-76}q-5 -8 0 -15t0 -14" fill="none" stroke="#fff" stroke-width="2" opacity=".45" stroke-linecap="round"/>'
    # desk
    b += rect(0, dy, w, 16, "#5b3a45") + rect(0, dy + 16, w, h, "#2a1d2e") + rect(0, dy, w, 3, "#a5655a")
    # person seen from behind, in a chair
    cx = mx + mw / 2
    b += f'<path d="M{cx-86} {h}C{cx-88} {h-116} {cx-66} {h-150} {cx-28} {h-160}H{cx+28}C{cx+66} {h-150} {cx+88} {h-116} {cx+86} {h}Z" fill="#17171f"/>'
    b += f'<path d="M{cx-84} {h-60}C{cx-82} {h-118} {cx-62} {h-148} {cx-30} {h-158}" fill="none" stroke="#5f86b8" stroke-width="3" opacity=".8"/><path d="M{cx+84} {h-60}C{cx+82} {h-118} {cx+62} {h-148} {cx+30} {h-158}" fill="none" stroke="#5f86b8" stroke-width="3" opacity=".8"/>'
    b += f'<path d="M{cx-14} {h-196}V{h-166}Q{cx-14} {h-156} {cx-30} {h-157}Q{cx} {h-138} {cx+30} {h-157}Q{cx+14} {h-156} {cx+14} {h-166}V{h-196}Z" fill="#a9714f"/>'
    b += f'<path d="M{cx-37} {h-206}C{cx-46} {h-262} {cx-20} {h-276} {cx+4} {h-274}C{cx+36} {h-274} {cx+44} {h-246} {cx+37} {h-206}C{cx+32} {h-176} {cx-30} {h-176} {cx-37} {h-206}Z" fill="#191318"/>'
    b += f'<path d="M{cx-38} {h-218}C{cx-40} {h-290} {cx+40} {h-290} {cx+38} {h-218}" fill="none" stroke="#e8ecf5" stroke-width="6"/>' + rect(cx - 47, h - 228, 14, 32, "#f08330", 6) + rect(cx + 33, h - 228, 14, 32, "#f08330", 6)
    b += rect(cx - 62, h - 84, 124, 100, "#38304f", 16) + rect(cx - 50, h - 72, 100, 100, "#2b2540", 12)
    return b + "</g>"


# ---------------------------------------------------------------- about
def about(t, suffix):
    W, lead = 440, 23
    ch = len(ABOUT) * lead + 34
    size = min(15.6, 15.6 * (W - 40) / max(MONO.width("".join(s for s, _ in l), 15.6) for l in ABOUT))
    code = card(W, ch, t)
    for i, line in enumerate(ABOUT):
        x = 20
        for s, role in line:
            code += MONO.text(s, x, 34 + i * lead, size, t[role])
            x += MONO.width(s, size)
    qh = 118
    quote = card(W, qh, t) + SEMI.text("\u201cPrograms must be written", 20, 38, 19, t["text"]) + SEMI.text("for people to read.\u201d", 20, 63, 19, t["text"])
    quote += REG.text("Abelson and Sussman, SICP", W - 20, 96, 15.5, t["title"], "end")
    alt = "Code card. " + " ".join("".join(s for s, _ in l).strip() for l in ABOUT if l) + " Illustration of an engineer coding by a window at dusk."
    H = ch + 16 + qh
    save(f"about-{suffix}", 896, H, code + at(0, ch + 16, quote) + at(456, 0, desk(W, H)), alt)
    save(f"about-mobile-{suffix}", W, H + 16 + 520, code + at(0, ch + 16, quote) + at(0, H + 16, desk(W, 520)), alt)
    return alt


# ---------------------------------------------------------------- badges and stack
def pill(label, color, icon=None, size=13.5, h=30):
    s, x = label.upper(), 12
    fg, b = on(color), ""
    if icon:
        b += f'<path d="{icon}" fill="{fg}" transform="translate({x} {h/2-7.5}) scale({15/24})"/>'
        x += 23
    w = x + SEMI.width(s, size, 1.1) + 11
    return rect(0, 0, w, h, color, 4) + b + SEMI.text(s, x, h / 2 + size * .35, size, fg, track=1.1), w


def badges():
    for name, color in (("LinkedIn", "#0a66c2"), ("YouTube", "#e60023"), ("Instagram", "#d62f6f")):
        b, w = pill(name, color, ICONS.get(name, [None])[0], 15, 34)
        save(f"badge-{name.lower()}", round(w), 34, b, name)


def stack(t, suffix):
    def draw(w, cols, cell, ic):
        b = ""
        rows = [GRID[i:i+cols] for i in range(0, len(GRID), cols)]
        for r, row in enumerate(rows):
            x0 = (w - len(row) * cell + cell - ic) / 2
            for c, name in enumerate(row):
                path, hue = ICONS[name]
                hue = BRAND.get(name, hue)
                x, y = x0 + c * cell, r * cell
                if name in ("TypeScript", "JavaScript"):  # square marks with the letters cut out
                    b += f'<clipPath id="q{r}{c}"><rect x="{x}" y="{y}" width="{ic}" height="{ic}" rx="{ic*.24:.1f}"/></clipPath>' + rect(x + 1, y + 1, ic - 2, ic - 2, on(hue), 10)
                    b += f'<g clip-path="url(#q{r}{c})"><path d="{path}" fill="{hue}" transform="translate({x} {y}) scale({ic/24:.3f})"/></g>'
                    continue
                dark = sum(rgb(hue)) < 190
                back = t["chip"] if dark else hue
                fg = t["ink"] if dark else on(hue)
                b += rect(x, y, ic, ic, back, round(ic * .24)) + f'<path d="{path}" fill="{fg}" transform="translate({x+ic*.19:.1f} {y+ic*.19:.1f}) scale({ic*.62/24:.3f})"/>'
        y = len(rows) * cell + 12
        line, lw = [], 0

        def flush(y):
            x, out = (w - lw + 7) / 2, ""
            for p, pw in line:
                out += at(round(x, 1), y, p)
                x += pw + 7
            return out
        for label, src in PILLS:
            if isinstance(src, str) and src.startswith("#"):
                p = pill(label, src)
            else:
                path, hue = ICONS[src or label]
                p = pill(label, "#2a3040" if not 190 <= sum(rgb(hue)) <= 740 else hue, path)
            if lw + p[1] > w:
                b += flush(y)
                y, line, lw = y + 37, [], 0
            line.append(p)
            lw += p[1] + 7
        return b + flush(y), y + 30

    alt = "Tech stack: " + ", ".join([{"OpenJDK": "Java"}.get(n, n) for n in GRID] + [p for p, _ in PILLS])
    b, h = draw(896, 15, 59, 48)
    save(f"stack-{suffix}", 896, h, b, alt)
    b, h = draw(440, 8, 54, 45)
    save(f"stack-mobile-{suffix}", 440, h, b, alt)
    return alt


# ---------------------------------------------------------------- analytics
STAR = "M0 -8L2.4 -2.8L8 -2.3L3.8 1.6L5 7.2L0 4.3L-5 7.2L-3.8 1.6L-8 -2.3L-2.4 -2.8Z"
GLYPHS = {
    "star": STAR, "commit": "M-9 0H-4M4 0H9M4 0A4 4 0 1 1 -4 0A4 4 0 1 1 4 0Z", "pr": "M-5 -3V7M-5 -7A2 2 0 1 0 -5 -3A2 2 0 1 0 -5 -7M5 7V-1Q5 -5 0 -5M2 -8L-1 -5L2 -2",
    "clock": "M8 0A8 8 0 1 1 -8 0A8 8 0 1 1 8 0ZM0 -4V0L3 2", "repo": "M-6 7V-6Q-6 -8 -4 -8H6V5H-4Q-6 5 -6 7Q-6 8 -4 8H6V5", "people": "M3 -4A3 3 0 1 1 -3 -4A3 3 0 1 1 3 -4ZM-7 7Q-7 1 0 1T7 7",
    "flame": "M0 8C-5 8 -7 4 -5 0C-4 2 -3 2 -2 1C-3 -3 -1 -6 2 -8C1 -4 6 -2 6 3C6 6 4 8 0 8Z", "sum": "M-7 7V1M-2 7V-3M3 7V-1M8 7V-7",
}


def glyph(name, x, y, color):
    return f'<path d="{GLYPHS[name]}" transform="translate({x} {y})" fill="none" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'


def facts(rows, x, y, step, t, value_x=None):
    b = ""
    for i, (icon, label, value) in enumerate(rows):
        yy = y + i * step
        b += glyph(icon, x + 8, yy - 6, t["hue"])
        if value_x:
            b += MED.text(label, x + 27, yy, 17, t["text"]) + SEMI.text(value, value_x, yy, 17, t["ink"], "end")
        else:
            b += MED.text(f"{value} {label}", x + 27, yy, 17, t["text"])
    return b


def streaks(t, w, stacked):
    c, l = STATS["current"], STATS["longest"]
    d = lambda n: f"{n:,}"
    cells = [("Total contributions", d(STATS["all_time"]), f"since {day(STATS['joined'])}", t["title"]),
             ("Current streak", f"{d(c['days'])} day{'s' * (c['days'] != 1)}", f"since {day(c['start'])}" if c["start"] else "starts with the next commit", "#ff9e64"),
             ("Longest streak", f"{d(l['days'])} day{'s' * (l['days'] != 1)}", f"{day(l['start'])} to {day(l['end'])}" if l["start"] else "", t["hue"])]
    h = 330 if stacked else 150
    b = card(w, h, t)
    for i, (label, num, note, hue) in enumerate(cells):
        cx, y = (w / 2, i * 108) if stacked else (w * (i + .5) / 3, 12)
        if i:
            b += (f'<path d="M30 {y+6}H{w-30}"' if stacked else f'<path d="M{w*i/3:.1f} 28V{h-28}"') + f' stroke="{t["edge"]}" stroke-width="1.5"/>'
        if t["card"] == "#f4f6fc" and hue == "#ff9e64":
            hue = "#c2500f"
        b += SEMI.text(num, cx, y + 55, 34, hue, "middle") + MED.text(label, cx, y + 81, 17, t["ink"], "middle") + REG.text(note, cx, y + 103, 14.5, t["soft"], "middle")
    return b, h


def profile_text(t):
    years = (date.today() - date.fromisoformat(STATS["joined"])).days // 365
    return SEMI.text("Aestheticsuraj234 (Suraj Kumar Jha)", 26, 44, 20, t["title"]) + facts([
        ("sum", "contributions in the last year", f"{STATS['year']:,}"), ("repo", "public repositories", f"{STATS['repos']:,}"),
        ("people", "followers", f"{STATS['followers']:,}"), ("clock", "years on GitHub", f"{years}")], 26, 84, 34, t)


def ticks(top):
    step = next(s for s in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000) if top / s <= 5)
    return [i * step for i in range(math.ceil(top / step) + 1)]


def area(t, w, h):
    m = STATS["months"]
    tk = ticks(max(n for _, n in m))
    x0, x1, y0, y1 = 24, w - 58, 40, h - 34
    X = lambda i: x0 + i * (x1 - x0) / (len(m) - 1)
    Y = lambda n: y1 - n / tk[-1] * (y1 - y0)
    pts = [(X(i), Y(n)) for i, (_, n) in enumerate(m)]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for (a, b_), (c, e) in zip(pts, pts[1:]):
        d += f"C{(a+c)/2:.1f} {b_:.1f} {(a+c)/2:.1f} {e:.1f} {c:.1f} {e:.1f}"
    b = f'<path d="{d}V{y1}H{x0}Z" fill="{t["hue"]}" opacity=".85"/><path d="M{x0} {y1}H{x1}V{y0}" fill="none" stroke="{t["text"]}" stroke-width="1.3"/>'
    for n in tk:
        b += f'<path d="M{x1} {Y(n):.1f}h5" stroke="{t["text"]}" stroke-width="1.3"/>' + REG.text(f"{n}", x1 + 10, Y(n) + 4.5, 13.5, t["text"])
    for i in range(0, len(m), 2):
        b += REG.text(f"{MONTHS[int(m[i][0][5:])-1]}", X(i), y1 + 19, 13.5, t["text"], "middle")
    return b + REG.text("contributions per month", w - 14, 22, 14, t["text"], "end")


def donut(title, data, t, w=440, h=252):
    total, top = sum(n for _, n in data), [list(x) for x in data[:5]]
    if len(data) > 5:
        top.append(["Other", total - sum(n for _, n in top)])
    b = card(w, h, t) + SEMI.text(title, 24, 40, 21, t["title"])
    cx, cy, r, sw, a = w - 100, h / 2 + 14, 58, 34, -math.pi / 2
    for i, (name, n) in enumerate(top):
        hue, f = LANG.get(name, "#8b949e"), n / total
        z = a + f * 2 * math.pi
        if f > .999:
            b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{hue}" stroke-width="{sw}"/>'
        else:
            b += f'<path d="M{cx+r*math.cos(a):.2f} {cy+r*math.sin(a):.2f}A{r} {r} 0 {int(f>.5)} 1 {cx+r*math.cos(z):.2f} {cy+r*math.sin(z):.2f}" fill="none" stroke="{hue}" stroke-width="{sw}"/>'
        a = z
        y = 78 + i * 28
        share = f"{f:.0%}" if f >= .01 else "<1%"
        b += rect(26, y - 12, 14, 14, hue, 2) + MED.text(name, 50, y, 16.5, t["text"]) + REG.text(share, 218, y, 16, t["soft"], "end")
    return b


def hours(t, w=440, h=252):
    data = STATS["hours"]
    tk = ticks(max(data) or 1)
    x0, y0, y1 = 60, 64, h - 42
    step = (w - x0 - 22) / 24
    b = card(w, h, t) + SEMI.text("Commits by hour (India time)", 24, 40, 21, t["title"])
    for n in tk:
        y = y1 - n / tk[-1] * (y1 - y0)
        b += REG.text(f"{n}", x0 - 9, y + 4.5, 13.5, t["text"], "end") + f'<path d="M{x0-5} {y:.1f}h5" stroke="{t["text"]}" stroke-width="1.3"/>'
    for i, n in enumerate(data):
        bh = n / tk[-1] * (y1 - y0)
        b += rect(x0 + 2 + i * step, y1 - bh, step - 2, bh, t["hue"], 1)
    b += f'<path d="M{x0} {y0}V{y1}H{w-22}" fill="none" stroke="{t["text"]}" stroke-width="1.3"/>'
    for i, s in ((0, "12 am"), (6, "6 am"), (12, "12 pm"), (18, "6 pm")):
        b += REG.text(s, x0 + 2 + i * step, y1 + 20, 13.5, t["text"])
    return b


def totals(t, w=440, h=252):
    b = card(w, h, t) + SEMI.text("Stats", 24, 40, 21, t["title"]) + facts([
        ("star", "Total stars", f"{STATS['stars']:,}"), ("commit", "Commits, last year", f"{STATS['commits']:,}"), ("pr", "Pull requests", f"{STATS['prs']:,}"),
        ("people", "Followers", f"{STATS['followers']:,}"), ("flame", "Longest streak", f"{STATS['longest']['days']} days")], 24, 82, 34, t, 278)
    return b + f'<path d="{ICONS["GitHub"][0]}" fill="{t["hue"]}" transform="translate({w-136} 78) scale({112/24:.3f})"/>'


def analytics(t, suffix):
    G, W = 16, 440
    s, sh = streaks(t, 896, False)
    save(f"streak-{suffix}", 896, sh, s, "Streaks")
    m, mh = streaks(t, W, True)
    save(f"streak-mobile-{suffix}", W, mh, m, "Streaks")
    cards = [donut("Top languages by repository", STATS["languages"], t), hours(t), totals(t), donut("Top languages by commit", STATS["commit_languages"], t)]
    b = card(896, 238, t) + profile_text(t) + at(420, 0, area(t, 476, 228))
    for i, c in enumerate(cards):
        b += at(i % 2 * (W + G), 238 + G + i // 2 * (252 + G), c)
    save(f"analytics-{suffix}", 896, 238 + 2 * (252 + G), b, "GitHub analytics")
    b = card(W, 410, t) + profile_text(t) + at(0, 200, area(t, W, 200))
    for i, c in enumerate(cards):
        b += at(0, 410 + G + i * (252 + G), c)
    save(f"analytics-mobile-{suffix}", W, 410 + 4 * (252 + G), b, "GitHub analytics")
    c, l = STATS["current"], STATS["longest"]
    streak = f"Streaks: {STATS['all_time']:,} contributions since {day(STATS['joined'])}. Current streak {c['days']} days. Longest streak {l['days']} days, {day(l['start'])} to {day(l['end'])}."
    share = lambda data: ", ".join(f"{n} {v/sum(x for _, x in data):.0%}" for n, v in data[:5])
    stat = (f"Analytics: {STATS['year']:,} contributions in the last year. {STATS['repos']} public repositories. {STATS['stars']:,} stars. {STATS['commits']:,} commits in the last year. "
            f"{STATS['prs']} pull requests. {STATS['followers']:,} followers. Languages by repository: {share(STATS['languages'])}. Languages by commit: {share(STATS['commit_languages'])}.")
    return streak, stat


# ---------------------------------------------------------------- trophies
# Value needed for each grade: C, B, A, S.
def awards():
    years = (date.today() - date.fromisoformat(STATS["joined"])).days / 365.25
    return [("Languages", len(STATS["languages"]), "languages used", (2, 4, 7, 10)), ("Commits", STATS["commits"], "in the last year", (50, 200, 500, 1000)),
            ("Streak", STATS["longest"]["days"], "days, longest", (3, 10, 30, 100)), ("Pull requests", STATS["prs"], "opened", (10, 50, 200, 500)),
            ("Repositories", STATS["repos"], "public", (5, 20, 50, 100)), ("Stars", STATS["stars"], "earned", (10, 100, 500, 1000)),
            ("Followers", STATS["followers"], "on GitHub", (10, 100, 500, 1000)), ("Experience", int(years), "years on GitHub", (1, 2, 3, 5))]


def trophies(t, suffix):
    metal = {"S": ("#ffd75e", "#c98a10"), "A": ("#cfd8ea", "#7d8bab"), "B": ("#e8a06a", "#99572a"), "C": ("#8fa3c4", "#51617f")}

    def one(name, value, note, marks, w=212, h=196):
        won = sum(value >= m for m in marks)
        grade = "CBAS"[max(won - 1, 0)]
        done = 1 if won == 4 else value / marks[won]
        lit, deep = metal[grade]
        cx = w / 2
        b = card(w, h, t) + SEMI.text(name, cx, 30, 17.5, t["title"], "middle")
        b += (f'<path d="M{cx-25} 54H{cx-39}Q{cx-39} 80 {cx-18} 82M{cx+25} 54H{cx+39}Q{cx+39} 80 {cx+18} 82" fill="none" stroke="{deep}" stroke-width="5"/>'
              f'<path d="M{cx-27} 46H{cx+27}V66Q{cx+27} 94 {cx} 96Q{cx-27} 94 {cx-27} 66Z" fill="{lit}"/><path d="M{cx-5} 95H{cx+5}V106H{cx+17}V114H{cx-17}V106H{cx-5}Z" fill="{deep}"/>')
        b += SEMI.text(grade, cx, 79, 26, "#1b2030", "middle")
        b += SEMI.text(f"{value:,}", cx, 143, 22, t["ink"], "middle") + REG.text(note, cx, 163, 14.5, t["soft"], "middle")
        return b + rect(26, 176, w - 52, 5, t["edge"], 2.5) + rect(26, 176, (w - 52) * min(done, 1), 5, t["hue"], 2.5)

    items = [one(*a) for a in awards()]
    save(f"trophies-{suffix}", 896, 408, "".join(at(i % 4 * 228, i // 4 * 212, b) for i, b in enumerate(items)), "GitHub trophies")
    save(f"trophies-mobile-{suffix}", 440, 832, "".join(at(i % 2 * 228, i // 2 * 212, b) for i, b in enumerate(items)), "GitHub trophies")
    return "Trophies: " + ". ".join(f"{n} {v:,} {note}" for n, v, note, _ in awards()) + "."


def main():
    (ROOT / "assets").mkdir(exist_ok=True)
    banner(896, 210, 47, ["Full-Stack Developer  |  AI Engineer  |  Educator"], ["SURAJ KUMAR JHA"])
    banner(440, 210, 38, ["Full-Stack Developer  |  AI Engineer  |  Educator"], ["SURAJ", "KUMAR JHA"])
    badges()
    alts = {}
    for suffix, t in THEMES.items():
        alts["about"], alts["stack"] = about(t, suffix), stack(t, suffix)
        alts["streak"], alts["analytics"] = analytics(t, suffix)
        alts["trophies"] = trophies(t, suffix)
    readme = ROOT / "README.md"
    text = readme.read_text()
    for name, alt in alts.items():  # keep the descriptions for screen readers in step with the pictures
        alt = escape(alt, {'"': "&quot;"})
        text = re.sub(rf'(assets/{name}-light\.svg" width="100%" alt=")[^"]*', lambda m: m[1] + alt, text)
    readme.write_text(text)


if __name__ == "__main__":
    main()
