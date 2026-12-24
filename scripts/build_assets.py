"""Builds every SVG in assets/. Run: pip install fonttools && python scripts/build_assets.py

Type is Instrument Sans (OFL), converted to outlines so nothing loads from outside.
Each image is built four times: desktop and mobile, light and dark.
"""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parent.parent
THEMES = {
    "light": dict(bg="#ffffff", line="#d1d9e0", wire="#8c959f", ink="#1f2328", soft="#59636e", fill="#f6f8fa", accent="#1b4fbf", on="#ffffff"),
    "dark": dict(bg="#0d1117", line="#3d444d", wire="#6e7681", ink="#f0f6fc", soft="#9198a1", fill="#151b23", accent="#79a8ff", on="#0d1117"),
}


class Face:
    def __init__(self, weight):
        self.f = TTFont(ROOT / f"scripts/fonts/instrument-sans-latin-{weight}-normal.woff")
        self.cmap, self.gs, self.upm = self.f.getBestCmap(), self.f.getGlyphSet(), self.f["head"].unitsPerEm

    def width(self, s, size, track=0):
        return sum(self.gs[self.cmap[ord(c)]].width * size / self.upm + track for c in s)

    def text(self, s, x, y, size, fill, anchor="start", track=0):
        k = size / self.upm
        if anchor == "middle":
            x -= self.width(s, size, track) / 2
        d = []
        for c in s:
            g = self.gs[self.cmap[ord(c)]]
            p = SVGPathPen(self.gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
            g.draw(TransformPen(p, (k, 0, 0, -k, x, y)))
            d.append(p.getCommands())
            x += g.width * k + track + (size * .06 if c == " " and track else 0)
        return f'<path d="{"".join(d)}" fill="{fill}"/>'


REG, MED, SEMI = Face(400), Face(500), Face(600)


def save(name, w, h, body, title):
    (ROOT / "assets" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{escape(title)}</title>{body}</svg>\n")


def frame(w, h, t):
    return f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="8" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1.5"/>'


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
STATS = json.loads((ROOT / "scripts/stats.json").read_text())
ICONS = json.loads((ROOT / "scripts/icons.json").read_text())
STACK = [
    ("Languages", ["TypeScript", "JavaScript", "Java"]),
    ("Frontend", ["React", "Next.js", "Tailwind CSS", "Expo"]),
    ("Backend", ["Node.js", "Spring Boot", "Express", "Hono"]),
    ("Data", ["PostgreSQL", "MongoDB", "Redis", "Kafka", "Prisma"]),
    ("AI", ["LangChain", "LangGraph", "Vercel AI SDK", "MCP"]),
    ("Operations", ["Docker", "Prometheus", "Grafana", "GitHub Actions"]),
]
ICON_NAMES = {"Java": "OpenJDK", "Kafka": "Apache Kafka", "Vercel AI SDK": "Vercel", "MCP": "Model Context Protocol"}


def day(iso, year=False):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m)-1]}" + (f" {y}" if year else "")


def plural(n):
    return f"{n:,} day" + ("" if n == 1 else "s")


def header(t, suffix):
    title = "Suraj Kumar Jha. Full-stack and AI engineer. I build in public and teach what I learn."
    b = SEMI.text("Suraj Kumar Jha", 34, 92, 58, t["ink"], track=-1.2)
    b += MED.text("Full-stack and AI engineer", 36, 136, 24, t["accent"])
    b += REG.text("I build in public and teach what I learn.", 36, 172, 21, t["soft"])
    save(f"name-{suffix}", 900, 208, frame(900, 208, t) + b, title)
    b = SEMI.text("Suraj Kumar Jha", 23, 62, 40, t["ink"], track=-.8)
    b += MED.text("Full-stack and AI engineer", 24, 95, 19, t["accent"])
    b += REG.text("I build in public and teach what I learn.", 24, 124, 17, t["soft"])
    save(f"name-mobile-{suffix}", 400, 150, frame(400, 150, t) + b, title)


def figures():
    c, l = STATS["current"], STATS["longest"]
    return [
        ("Current streak", plural(c["days"]), f"since {day(c['start'], True)}" if c["start"] else "starts with the next commit"),
        ("Longest streak", plural(l["days"]), f"{day(l['start'], True)} to {day(l['end'], True)}" if l["start"] else ""),
        ("Contributions", f"{STATS['year']:,}", "in the last year"),
        ("Stars earned", f"{STATS['stars']:,}", "across public repositories"),
        ("Followers", f"{STATS['followers']:,}", "on GitHub"),
        ("Public repositories", f"{STATS['repos']:,}", "not counting forks"),
    ]


def stats(t, suffix):
    title = "Stats: " + ". ".join(f"{a} {b} {c}".strip() for a, b, c in figures()) + "."

    def draw(w, cols, cw, rh, x0, ls, ns, ss):
        rows = len(figures()) // cols
        b = frame(w, rows * rh, t)
        for i, (label, num, note) in enumerate(figures()):
            cx, cy = i % cols * cw, i // cols * rh
            if i % cols:
                b += f'<path d="M{cx} {cy+24}V{cy+rh-24}" stroke="{t["line"]}" stroke-width="1.5"/>'
            if i % cols == 0 and i:
                b += f'<path d="M{x0} {cy}H{w-x0}" stroke="{t["line"]}" stroke-width="1.5"/>'
            room = cw - x0 - 10
            fit = lambda f, s, z: min(z, z * room / f.width(s, z))
            b += MED.text(label, cx + x0, cy + rh * .27, fit(MED, label, ls), t["soft"])
            b += SEMI.text(num, cx + x0, cy + rh * .60, fit(SEMI, num, ns), t["accent"] if i == 0 else t["ink"])
            b += REG.text(note, cx + x0, cy + rh * .81, fit(REG, note, ss), t["soft"])
        return b, rows * rh

    b, h = draw(900, 3, 300, 144, 32, 18, 42, 16)
    save(f"stats-{suffix}", 900, h, b, title)
    b, h = draw(400, 2, 200, 124, 22, 15.5, 31, 14)
    save(f"stats-mobile-{suffix}", 400, h, b, title)
    readme = ROOT / "README.md"
    readme.write_text(re.sub(r'alt="Stats: [^"]*"', lambda _: f'alt="{escape(title)}"', readme.read_text()))


def activity(t, suffix):
    weeks = STATS["weeks"]
    top = max(n for _, n in weeks) or 1
    peak = max(range(len(weeks)), key=lambda i: weeks[i][1])

    def draw(w, h, x0, base, tall, ts, ls, every):
        b = frame(w, h, t) + SEMI.text("Contributions by week", x0, x0 + ts * .5, ts, t["ink"])
        step = (w - 2 * x0) / len(weeks)
        seen, count = None, 0
        for i, (d, n) in enumerate(weeks):
            x, bh = x0 + i * step, max(2, n / top * tall)
            b += f'<rect x="{x:.1f}" y="{base-bh:.1f}" width="{step*.72:.1f}" height="{bh:.1f}" rx="1.5" fill="{t["accent"] if i == peak else t["wire"]}"/>'
            m = d[5:7]
            if m != seen:
                if seen and i < len(weeks) - 2:
                    if count % every == 0:
                        b += REG.text(MONTHS[int(m)-1], x, base + ls * 1.7, ls, t["soft"])
                    count += 1
                seen = m
        s = f"Busiest week: {weeks[peak][1]:,}, from {day(weeks[peak][0])}"
        if w > 500:
            b += REG.text(s, w - x0 - REG.width(s, ls), x0 + ts * .5, ls, t["soft"])
        else:
            b += REG.text(s, x0, x0 + ts * .5 + ls * 1.7, ls, t["soft"])
        return b

    title = "Bar chart of contributions per week over the last year"
    save(f"activity-{suffix}", 900, 250, draw(900, 250, 32, 200, 120, 23, 16, 1), title)
    save(f"activity-mobile-{suffix}", 400, 236, draw(400, 236, 22, 192, 96, 19, 14, 2), title)


def languages(t, suffix):
    total = sum(n for _, n in STATS["languages"])
    top = STATS["languages"][:5]
    rows = top + ([["Other", total - sum(n for _, n in top)]] if len(STATS["languages"]) > 5 else [])

    def draw(w, x0, ts, ls, lx, rh, bar):
        h = round(x0 + ts + 26 + len(rows) * rh + x0 - 14)
        b = frame(w, h, t) + SEMI.text("Languages", x0, x0 + ts * .5, ts, t["ink"])
        s = "by main language of each repository"
        if w > 500:
            b += REG.text(s, w - x0 - REG.width(s, ls - 1), x0 + ts * .5, ls - 1, t["soft"])
        big = max(n for _, n in rows)
        room = w - x0 - lx - 56
        for i, (name, n) in enumerate(rows):
            y = x0 + ts + 26 + i * rh
            b += MED.text(name, x0, y, ls, t["ink"])
            bw = max(3, n / big * room)
            b += f'<rect x="{lx}" y="{y-ls*.36-bar/2:.1f}" width="{bw:.1f}" height="{bar}" rx="2" fill="{t["accent"] if i == 0 else t["wire"]}"/>'
            b += REG.text(f"{n/total:.0%}", lx + bw + 10, y, ls, t["soft"])
        return b, h

    b, h = draw(900, 32, 23, 17.5, 170, 33, 12)
    save(f"languages-{suffix}", 900, h, b, "Languages by share of public repositories")
    b, h = draw(400, 22, 19, 16, 118, 30, 11)
    save(f"languages-mobile-{suffix}", 400, h, b, "Languages by share of public repositories")


def stack(t, suffix):
    title = "Tech stack. " + ". ".join(f"{g}: {', '.join(i)}" for g, i in STACK) + "."

    def item(name, x, y, size, ic):
        p = ICONS[ICON_NAMES.get(name, name)]
        return (f'<path d="{p}" fill="{t["ink"]}" transform="translate({x:.1f} {y-size*.36-ic/2:.1f}) scale({ic/24:.3f})"/>'
                + MED.text(name, x + ic + 9, y, size, t["ink"])), ic + 9 + MED.width(name, size)

    b, y = SEMI.text("Tech stack", 32, 44, 23, t["ink"]), 92
    for i, (group, items) in enumerate(STACK):
        if i:
            b += f'<path d="M32 {y-32}H868" stroke="{t["line"]}" stroke-width="1.5"/>'
        b += REG.text(group, 32, y, 17.5, t["soft"])
        x = 170
        for name in items:
            d, w = item(name, x, y, 17.5, 21)
            b += d
            x += w + 28
        y += 52
    save(f"stack-{suffix}", 900, y - 24, frame(900, y - 24, t) + b, title)
    b, y = SEMI.text("Tech stack", 22, 41, 19, t["ink"]), 78
    for i, (group, items) in enumerate(STACK):
        if i:
            b += f'<path d="M22 {y-24}H378" stroke="{t["line"]}" stroke-width="1.5"/>'
        b += REG.text(group, 22, y, 14.5, t["soft"])
        x, y = 22, y + 30
        for name in items:
            d, w = item(name, x, y, 15.5, 18)
            if x + w > 380:
                x, y = 22, y + 30
                d, w = item(name, x, y, 15.5, 18)
            b += d
            x += w + 18
        y += 44
    save(f"stack-mobile-{suffix}", 400, y - 20, frame(400, y - 20, t) + b, title)


if __name__ == "__main__":
    (ROOT / "assets").mkdir(exist_ok=True)
    for suffix, theme in THEMES.items():
        for build in (header, stats, activity, languages, stack):
            build(theme, suffix)
