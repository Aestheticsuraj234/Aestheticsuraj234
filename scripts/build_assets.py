"""Builds every SVG in assets/. Run: pip install fonttools && python scripts/build_assets.py

Type is Instrument Sans (OFL), converted to outlines so nothing loads from outside.
Each image is built four times: desktop and mobile, light and dark.
"""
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

    def wrap(self, s, size, room):
        lines = [""]
        for word in s.split():
            trial = f"{lines[-1]} {word}".strip()
            if self.width(trial, size) > room:
                lines.append(word)
            else:
                lines[-1] = trial
        return lines


REG, MED, SEMI = Face(400), Face(500), Face(600)


def save(name, w, h, body, title):
    (ROOT / "assets" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{escape(title)}</title>{body}</svg>\n")


def frame(w, h, t):
    return f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="8" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1.5"/>'


def para(s, x, y, size, room, lead, fill, face=REG):
    lines = face.wrap(s, size, room)
    return "".join(face.text(l, x, y + i * lead, size, fill) for i, l in enumerate(lines)), y + len(lines) * lead


# ---------------------------------------------------------------- header
ROLE = "Full-stack and AI engineer"
LINE = "I build complete systems in public, then teach how they work."
# The five steps in arena/docs/ARCHITECTURE.md, "Life of a submission": (label, start, end, accent)
SPANS = [("Create", 0, .2, 0), ("Claim", .2, .36, 0), ("Execute", .36, .74, 1), ("Judge", .74, .87, 0), ("Save and notify", .87, 1, 0)]


def trace(x, y, w, t, size, step, bar):
    b = "".join(f'<path d="M{x+w*f:.1f} {y-8}V{y+step*len(SPANS)-step+bar+8}" stroke="{t["line"]}"/>' for f in (0, .25, .5, .75, 1))
    for i, (label, a, z, hot) in enumerate(SPANS):
        yy = y + i * step
        b += f'<rect x="{x+a*w:.1f}" y="{yy}" width="{(z-a)*w:.1f}" height="{bar}" rx="2" fill="{t["accent"] if hot else t["wire"]}"/>'
        lw = MED.width(label, size)
        left = z * w + 10 + lw > w
        lx = x + a * w - 10 - lw if left else x + z * w + 10
        ty = yy + bar / 2 + size * .35
        b += f'<rect x="{lx-4:.1f}" y="{yy-1}" width="{lw+8:.1f}" height="{bar+2}" fill="{t["bg"]}"/>' + MED.text(label, lx, ty, size, t["ink"])
    return b


def header(t, suffix):
    title = f"Suraj Kumar Jha. {ROLE}. {LINE}"
    b = frame(900, 300, t) + SEMI.text("Suraj Kumar Jha", 38, 104, 52, t["ink"], track=-1.1)
    b += MED.text(ROLE, 40, 146, 23, t["accent"])
    b += para(LINE, 40, 194, 21, 350, 30, t["soft"])[0]
    b += trace(520, 62, 340, t, 16.5, 35, 20)
    b += REG.text("A code submission moving through Arena,", 520, 254, 15, t["soft"]) + REG.text("one of the systems below. Not to scale.", 520, 274, 15, t["soft"])
    save(f"intro-{suffix}", 900, 300, b, title)
    b = frame(400, 390, t) + SEMI.text("Suraj Kumar Jha", 23, 62, 38, t["ink"], track=-.8)
    b += MED.text(ROLE, 24, 94, 18.5, t["accent"])
    b += para(LINE, 24, 128, 17, 340, 25, t["soft"])[0]
    b += trace(24, 188, 352, t, 15, 29, 17)
    b += REG.text("A code submission moving through Arena,", 24, 348, 14, t["soft"]) + REG.text("one of the systems below. Not to scale.", 24, 367, 14, t["soft"])
    save(f"intro-mobile-{suffix}", 400, 390, b, title)


# ---------------------------------------------------------------- systems
# Six cells: top row left to right, then bottom row left to right. The accent cell is the hard part.
SYSTEMS = {
    "arena": ("Arena", "Remote code execution engine that runs untrusted code in locked-down containers.",
              ["API", "Queue", "Worker", "Verdict", None, "Sandbox"], 5, "loop"),
    "vidflow": ("Vidflow", "Video pipeline that turns one upload into adaptive streaming.",
                ["Upload", "Probe", "Transcode", "Player", "CDN", "Package"], 2, "snake"),
    "binary": ("Binary", "Self-hosted AI agents that use real computers, with a person approving risky steps.",
               ["Web, mobile", "Agent", "Approval", "Sandbox", "Browser", "Computer"], 2, "fan"),
    "payments": ("Payments", "Spring Boot microservices that move money through a double-entry ledger.",
                 ["Gateway", "Transfers", "Wallets", "Email", "Kafka", "Outbox"], 1, "snake"),
}


def head(x, y, d, t):
    dx, dy = {"r": (1, 0), "l": (-1, 0), "d": (0, 1), "u": (0, -1)}[d]
    p = [(x - 7*dx - 4*dy, y - 7*dy - 4*dx), (x, y), (x - 7*dx + 4*dy, y - 7*dy + 4*dx)]
    return f'<path d="M{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}L{p[2][0]} {p[2][1]}Z" fill="{t["wire"]}"/>'


def schematic(cells, hot, kind, t, x0, y0, cw, ch, gx, gy, size):
    X = [x0 + i * (cw + gx) for i in range(3)]
    Y = [y0, y0 + ch + gy]
    mid = [v + cw / 2 for v in X]
    top, bot = Y[0] + ch / 2, Y[1] + ch / 2
    w, h = [], ""
    for i in (0, 1):
        w.append(f"M{X[i]+cw} {top}H{X[i+1]-1}"); h += head(X[i+1], top, "r", t)
    if kind == "fan":
        m = Y[0] + ch + gy / 2
        w.append(f"M{mid[2]} {Y[0]+ch}V{Y[1]-1}M{mid[2]} {m}H{mid[0]}V{Y[1]-1}M{mid[1]} {m}V{Y[1]-1}")
        h += "".join(head(v, Y[1], "d", t) for v in mid)
    else:
        w.append(f"M{mid[2]} {Y[0]+ch}V{Y[1]-1}"); h += head(mid[2], Y[1], "d", t)
        if kind == "loop":
            w.append(f"M{X[2]} {bot}H{X[0]+cw+1}M{mid[0]} {Y[1]}V{Y[0]+ch+1}")
            h += head(X[0] + cw, bot, "l", t) + head(mid[0], Y[0] + ch, "u", t)
        else:
            w.append(f"M{X[2]} {bot}H{X[1]+cw+1}M{X[1]} {bot}H{X[0]+cw+1}")
            h += head(X[1] + cw, bot, "l", t) + head(X[0] + cw, bot, "l", t)
    b = f'<path d="{"".join(w)}" fill="none" stroke="{t["wire"]}" stroke-width="1.5"/>{h}'
    for i, c in enumerate(cells):
        if c:
            on = i == hot
            x, y = X[i % 3], Y[i // 3]
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="4" fill="{t["accent"] if on else t["fill"]}" stroke="{t["accent"] if on else t["line"]}" stroke-width="1.5"/>'
            b += MED.text(c, x + cw / 2, y + ch / 2 + size * .35, size, t["on"] if on else t["ink"], "middle")
    return b


def systems(t, suffix):
    for name, (title, desc, cells, hot, kind) in SYSTEMS.items():
        alt = f"{title}. {desc}"
        b = frame(900, 204, t) + SEMI.text(title, 32, 66, 33, t["ink"], track=-.5)
        b += para(desc, 32, 102, 19.5, 320, 28, t["soft"])[0]
        b += schematic(cells, hot, kind, t, 402, 36, 134, 48, 32, 36, 17.5)
        save(f"{name}-{suffix}", 900, 204, b, alt)
        body, y = para(desc, 24, 82, 17, 350, 24, t["soft"])
        b = SEMI.text(title, 24, 50, 28, t["ink"], track=-.4) + body
        b += schematic(cells, hot, kind, t, 24, y + 4, 103, 42, 21.5, 32, 15)
        h = round(y + 4 + 42 * 2 + 32 + 24)
        save(f"{name}-mobile-{suffix}", 400, h, frame(400, h, t) + b, alt)


if __name__ == "__main__":
    (ROOT / "assets").mkdir(exist_ok=True)
    for suffix, theme in THEMES.items():
        header(theme, suffix)
        systems(theme, suffix)
