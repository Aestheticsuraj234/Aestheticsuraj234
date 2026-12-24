"""Builds every SVG in assets/. Run: pip install fonttools && python scripts/build_assets.py

Lettering is Routed Gothic (OFL), a revival of the engraved alphabet used on
classic keycaps. It is converted to outlines, so nothing loads from outside.
"""
from pathlib import Path
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
YELLOW, WHITE, CHARCOAL, ORANGE, INK = "#F9E31E", "#F4F3EF", "#46444B", "#F08330", "#1C1B1E"
CAPS = {  # face, wall, legend
    "white": (WHITE, "#C9C7C0", INK),
    "charcoal": (CHARCOAL, "#2A292D", WHITE),
    "orange": (ORANGE, "#B85A14", INK),
    "yellow": (YELLOW, "#C4AF00", INK),
}


class Face:
    def __init__(self, name):
        self.f = TTFont(ROOT / "scripts/fonts" / f"{name}.ttf")
        self.cmap, self.gs = self.f.getBestCmap(), self.f.getGlyphSet()
        self.upm = self.f["head"].unitsPerEm

    def width(self, s, size):
        return sum(self.gs[self.cmap[ord(c)]].width for c in s) * size / self.upm

    def text(self, s, x, y, size, fill, weight=0.0, anchor="start"):
        k = size / self.upm
        if anchor != "start":
            x -= self.width(s, size) / (2 if anchor == "middle" else 1)
        d = []
        for c in s:
            g = self.gs[self.cmap[ord(c)]]
            p = SVGPathPen(self.gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            g.draw(TransformPen(p, (k, 0, 0, -k, x, y)))
            d.append(p.getCommands())
            x += g.width * k
        stroke = f' stroke="{fill}" stroke-width="{weight}" stroke-linejoin="round"' if weight else ""
        return f'<path d="{"".join(d)}" fill="{fill}"{stroke}/>'


REG, WIDE, NARROW = Face("routed-gothic"), Face("routed-gothic-wide"), Face("routed-gothic-narrow")


def svg(path, w, h, body, title, css=""):
    style = f"<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.pulse{{display:none}}}}</style>" if css else ""
    (OUT / path).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{escape(title)}</title>{style}{body}</svg>\n")


def cap(x, y, w, h, color, r=7, lip=5):
    """A keycap from above: wall, then a face set slightly high."""
    face, wall, _ = CAPS[color]
    side = lip * 0.8
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{wall}"/>'
            f'<rect x="{x+side:.1f}" y="{y+lip*.35:.1f}" width="{w-2*side:.1f}" height="{h-lip*1.75:.1f}" rx="{r*.8:.1f}" fill="{face}"/>')


# ---------------------------------------------------------------- header
ROWS = [
    [("esc", 1, "orange")] + [(c, 1, "charcoal") for c in "1234567890-="] + [("back", 2, "white"), ("home", 1, "white")],
    [("tab", 1.5, "white")] + [(c, 1, "charcoal") for c in "QWERTYUIOP[]"] + [("\\", 1.5, "white"), ("pgup", 1, "white")],
    [("caps", 1.75, "white")] + [(c, 1, "charcoal") for c in "ASDFGHJKL;'"] + [("enter", 2.25, "orange"), ("pgdn", 1, "white")],
    [("shift", 2.25, "white")] + [(c, 1, "charcoal") for c in "ZXCVBNM,./"] + [("shift", 1.75, "white"), ("up", 1, "orange"), ("end", 1, "white")],
    [("ctrl", 1.25, "white"), ("opt", 1.25, "white"), ("cmd", 1.25, "white"), ("", 6.25, "charcoal"), ("fn", 1.5, "white"),
     ("ctrl", 1.5, "white"), ("left", 1, "orange"), ("down", 1, "orange"), ("right", 1, "orange")],
]
ARROWS = {"up": 0, "right": 90, "down": 180, "left": 270}


def keyboard(u):
    g, pad = 2.5, 13
    W, H = 16 * u + 2 * pad, 5 * u + 2 * pad
    o = [f'<rect x="-3" y="7" width="{W+6}" height="{H+4}" rx="17" fill="#000" opacity=".2"/>'
         f'<rect width="{W}" height="{H}" rx="14" fill="{WHITE}"/><rect x="{pad-4}" y="{pad-4}" width="{16*u+8}" height="{5*u+8}" rx="8" fill="{INK}"/>']
    for r, row in enumerate(ROWS):
        x = pad
        for name, units, color in row:
            y, w = pad + r * u, units * u
            leg = CAPS[color][2]
            order = "SURAJ".find(name) if len(name) == 1 else -1
            k = cap(x + g / 2, y + g / 2, w - g, u - g, color, 6, 5)
            if name in ARROWS:
                k += f'<path d="M-5 3L0 -4L5 3Z" transform="translate({x+w/2:.1f} {y+u*.44:.1f}) rotate({ARROWS[name]})" fill="{leg}"/>'
            elif len(name) == 1:
                k += REG.text(name, x + 11, y + u * .52, u * .42, leg, .9)
            elif name:
                k += REG.text(name, x + 9, y + u * .5, u * .27, leg, .4)
            o.append(f'<g class="k" style="animation-delay:{1+order*.32:.2f}s">{k}</g>' if order >= 0 else k)
            x += w
    return "".join(o), W, H


TYPING = "@keyframes p{0%,5%,100%{transform:none}2%,3.4%{transform:translateY(4px)}}.k{animation:p 9s ease-out infinite}"


def header():
    board, W, H = keyboard(46)
    lines = ["I rebuild famous", "software to show", "how it works."]
    # Same angle he holds it at in the avatar.
    body = f'<clipPath id="c"><rect width="900" height="400" rx="14"/></clipPath><g clip-path="url(#c)"><rect width="900" height="400" fill="{YELLOW}"/>'
    body += f'<g transform="translate(738 212) rotate(-58) scale(.76) translate({-W/2} {-H/2})">{board}</g>'
    body += REG.text("Suraj Kumar Jha", 44, 70, 27, INK, 1)
    for i, l in enumerate(lines):
        body += REG.text(l, 42, 196 + i * 68, 67, INK, 4.2)
    svg("header.svg", 900, 400, body + "</g>", "Suraj Kumar Jha. I rebuild famous software to show how it works.", TYPING)

    body = f'<clipPath id="c"><rect width="400" height="430" rx="12"/></clipPath><g clip-path="url(#c)"><rect width="400" height="430" fill="{YELLOW}"/>'
    body += f'<g transform="translate(236 345) rotate(-14) scale(.78) translate({-W/2} {-H/2})">{board}</g>'
    body += REG.text("Suraj Kumar Jha", 24, 42, 19, INK, .7)
    for i, l in enumerate(lines):
        body += REG.text(l, 23, 100 + i * 45, 43, INK, 2.8)
    svg("header-mobile.svg", 400, 430, body + "</g>", "Suraj Kumar Jha. I rebuild famous software to show how it works.", TYPING)


# ---------------------------------------------------------------- keys
KEYS = [  # file, width %, colour, legend, repo
    [("chatgpt", 30, "orange", "ChatGPT", "chai-gpt-build"), ("v0", 32, "charcoal", "v0", "chai0-clone-build"), ("perplexity", 38, "charcoal", "Perplexity", "perplexity-clone")],
    [("postman", 36, "white", "Postman", "postman-clone"), ("leetcode", 34, "charcoal", "LeetCode", "leetlab"), ("discord", 30, "charcoal", "Discord", "discord")],
    [("notebooklm", 38, "charcoal", "NotebookLM", "chaibook-llm"), ("lovable", 32, "charcoal", "Lovable", "spring-boot-lovable-clone"), ("elevenlabs", 30, "orange", "ElevenLabs", "elevenlabs-clone")],
    [("web-ide", 30, "white", "Web IDE", "vibecode-playground"), ("pr-reviewer", 34, "charcoal", "PR reviewer", "chaicode-pr-reviewer"), ("google-photos", 36, "white", "Google Photos", "google-photos-springboot-clone")],
]


def fit(face, s, size, room):
    return min(size, size * room / face.width(s, size))


def keys():
    for row in KEYS:
        for name, pct, color, legend, repo in row:
            w, leg = pct * 10, CAPS[color][2]
            b = cap(5, 5, w - 10, 160, color, 20, 17)
            b += REG.text(legend, 40, 70, fit(REG, legend, 43, w - 76), leg, 1.9)
            b += REG.text(repo, 40, 116, fit(REG, repo, 25, w - 76), leg, .5)
            svg(f"keys/{name}.svg", w, 170, b, f"{legend}, rebuilt in {repo}")
            b = cap(4, 4, w - 8, 192, color, 24, 20)
            words = legend.split()
            size = min(fit(REG, t, 60, w - 72) for t in words)
            for i, t in enumerate(words):
                b += REG.text(t, 36, 78 + i * 62, size, leg, 2.6)
            svg(f"keys/{name}-mobile.svg", w, 200, b, f"{legend}, rebuilt in {repo}")
    b = cap(5, 5, 990, 116, "yellow", 20, 15) + REG.text("Every repository", 500, 72, 40, INK, 1.8, "middle")
    svg("keys/all.svg", 1000, 126, b, "Every repository")
    b = cap(4, 4, 992, 162, "yellow", 24, 20) + REG.text("Every repository", 500, 100, 62, INK, 2.8, "middle")
    svg("keys/all-mobile.svg", 1000, 170, b, "Every repository")


# ---------------------------------------------------------------- diagrams
PULSE = "@keyframes f{from{stroke-dashoffset:104}to{stroke-dashoffset:0}}.pulse{animation:f 5s linear infinite}"


def diagram(name, w, h, nodes, wires, notes, title, ts, ss):
    b = f'<rect width="{w}" height="{h}" rx="14" fill="{INK}"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="13" fill="none" stroke="{CHARCOAL}" stroke-width="2"/>'
    for d, live in wires:
        b += f'<path d="{d}" fill="none" stroke="#7A7780" stroke-width="3" stroke-linejoin="round"/>'
        if live:
            b += f'<path class="pulse" d="{d}" pathLength="100" fill="none" stroke="{YELLOW}" stroke-width="5" stroke-linecap="round" stroke-dasharray="4 100"/>'
    for x, y, nw, nh, color, t, s in nodes:
        leg = CAPS[color][2]
        b += cap(x, y, nw, nh, color, 10, 8)
        mid = x + nw / 2
        cy = y + (nh - 10) / 2 + 2
        b += REG.text(t, mid, cy + (ts * .33 if not s else -1), fit(REG, t, ts, nw - 26), leg, .9, "middle")
        if s:
            b += REG.text(s, mid, cy + ss + 3, fit(REG, s, ss, nw - 22), leg, .3, "middle")
    for x, y, t, a in notes:
        b += REG.text(t, x, y, ss + 1, WHITE, .4, a)
    svg(f"{name}.svg", w, h, b, title, PULSE)


def diagrams():
    A = "Arena: a client calls the API, the API queues the job in Redis, a worker runs it in a locked-down container, and the verdict streams back."
    X = [25 + i * 176 for i in range(5)]
    diagram("arena", 900, 270, [
        (X[0], 40, 146, 88, "white", "Client", "Judge0 calls"), (X[1], 40, 146, 88, "charcoal", "API", "Hono"),
        (X[2], 40, 146, 88, "charcoal", "Queue", "BullMQ, Redis"), (X[3], 40, 146, 88, "charcoal", "Workers", "run in parallel"),
        (X[4], 40, 146, 88, "orange", "Sandbox", "one per job")],
        [(f"M{X[0]+146} 84H{X[4]}", True), (f"M{X[4]+73} 128V200H{X[0]+73}V128", True)],
        [(486, 190, "verdict streams back live", "middle"), (875, 243, "No network, read-only, non-root, no capabilities", "end")], A, 25, 18)
    diagram("arena-mobile", 400, 480, [
        (30, 24, 150, 72, "white", "Client", "Judge0 calls"), (220, 24, 150, 72, "charcoal", "API", "Hono"),
        (220, 142, 150, 72, "charcoal", "Queue", "BullMQ, Redis"), (220, 260, 150, 72, "charcoal", "Workers", "run in parallel"),
        (30, 260, 150, 72, "orange", "Sandbox", "one per job")],
        [("M180 60H295V296H180", True), ("M105 260V96", True)],
        [(120, 168, "verdict", "start"), (120, 190, "streams", "start"), (120, 212, "back live", "start"), (30, 384, "Every sandbox has no network,", "start"), (30, 410, "a read-only disk, a non-root user", "start"), (30, 436, "and no capabilities.", "start")], A, 22, 16)

    V = "Vidflow: uploads go straight to storage, then probe, parallel transcodes and packaging produce HLS for the player, with thumbnails and webhooks on the side."
    X = [22 + i * 146.4 for i in range(6)]
    n = lambda i, y, c, t, s=None: (round(X[i], 1), y, 124, 82, c, t, s)
    diagram("vidflow", 900, 300, [
        n(0, 40, "white", "Browser", "uploads"), n(1, 40, "charcoal", "API", "Hono"), n(2, 40, "charcoal", "Probe", "ffprobe"),
        n(3, 40, "orange", "Transcode", "240p to 1080p"), n(4, 40, "charcoal", "Package", "HLS"), n(5, 40, "white", "Player", "from the CDN"),
        n(0, 186, "charcoal", "Storage", "R2 or S3"), n(3, 186, "charcoal", "Thumbnails", "scrub preview"), n(4, 186, "charcoal", "Webhooks", "signed")],
        [(f"M{X[0]+124} 81H{X[5]}", True), (f"M{X[0]+62} 122V186", True), (f"M{X[2]+62} 122V227H{X[3]}", True), (f"M{X[4]+62} 122V186", False)],
        [(X[0] + 76, 160, "file parts, direct", "start")], V, 23, 17)
    diagram("vidflow-mobile", 400, 560, [
        (30, 24, 150, 72, "white", "Browser", "uploads"), (220, 24, 150, 72, "charcoal", "Storage", "R2 or S3"),
        (30, 132, 150, 72, "charcoal", "API", "Hono"), (30, 240, 150, 72, "charcoal", "Probe", "ffprobe"), (220, 240, 150, 72, "charcoal", "Thumbnails", "scrub preview"),
        (30, 348, 150, 72, "orange", "Transcode", "240p to 1080p"), (30, 456, 150, 72, "charcoal", "Package", "HLS"),
        (220, 456, 150, 72, "white", "Player", "from the CDN"), (220, 348, 150, 72, "charcoal", "Webhooks", "signed")],
        [("M105 96V492H220", True), ("M180 60H220", True), ("M180 276H220", True), ("M180 480H200V384H220", False)],
        [(220, 122, "file parts, direct", "start")], V, 22, 16)

    B = "Binary: the web and phone apps talk to a character, which must get your approval before it uses a sandbox, browser, cloud desktop or your computer."
    tgt = ["Cloud sandbox", "Browser", "Cloud desktop", "Your computer"]
    diagram("binary", 900, 310, [
        (25, 56, 150, 76, "white", "Web app", None), (25, 176, 150, 76, "white", "Phone app", None),
        (235, 106, 190, 96, "charcoal", "Character", "model, memory, tools"), (480, 106, 165, 96, "orange", "You approve", "risky steps wait")]
        + [(705, 22 + i * 68, 170, 60, "charcoal", t, None) for i, t in enumerate(tgt)],
        [("M175 94H205V214H175", False), ("M205 154H675", True)] + [(f"M675 154V{52+i*68}H705", False) for i in range(4)],
        [], B, 24, 17)
    diagram("binary-mobile", 400, 500, [
        (30, 24, 150, 62, "white", "Web app", None), (220, 24, 150, 62, "white", "Phone app", None),
        (85, 132, 230, 78, "charcoal", "Character", "model, memory, tools"), (85, 250, 230, 78, "orange", "You approve", "risky steps wait"),
        (30, 372, 160, 50, "charcoal", tgt[0], None), (210, 372, 160, 50, "charcoal", tgt[1], None),
        (30, 430, 160, 50, "charcoal", tgt[2], None), (210, 430, 160, 50, "charcoal", tgt[3], None)],
        [("M105 86V109H295V86", False), ("M200 109V455", True), ("M190 397H210M190 455H210", False)], [], B, 22, 16)

    P = "Payments: the gateway calls the transfer saga, which holds and captures money in the wallet ledger, then events go through Kafka to email. A failed step releases the hold."
    X = [25 + i * 176 for i in range(5)]
    diagram("payments", 900, 250, [
        (X[0], 40, 146, 88, "white", "Gateway", "JWT, rate limits"), (X[1], 40, 146, 88, "orange", "Transfers", "saga"),
        (X[2], 40, 146, 88, "charcoal", "Wallets", "double entry"), (X[3], 40, 146, 88, "charcoal", "Kafka", "via an outbox"),
        (X[4], 40, 146, 88, "charcoal", "Emails", "sent once")],
        [(f"M{X[0]+146} 84H{X[4]}", True), (f"M{X[2]+73} 128V186H{X[1]+73}V128", False)],
        [(362, 218, "if a step fails, the hold is released", "middle")], P, 25, 18)
    diagram("payments-mobile", 400, 420, [
        (30, 24, 150, 72, "white", "Gateway", "JWT, rate limits"), (220, 24, 150, 72, "orange", "Transfers", "saga"),
        (220, 176, 150, 72, "charcoal", "Wallets", "double entry"), (30, 176, 150, 72, "charcoal", "Kafka", "via an outbox"),
        (30, 318, 150, 72, "charcoal", "Emails", "sent once")],
        [("M180 60H270V212H105V318", True), ("M330 176V96", False)],
        [(204, 128, "failed step", "end"), (204, 150, "frees the hold", "end")], P, 22, 16)


if __name__ == "__main__":
    (OUT / "keys").mkdir(parents=True, exist_ok=True)
    header(); keys(); diagrams()
