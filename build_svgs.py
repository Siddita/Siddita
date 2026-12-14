"""Builds the animated, theme-aware panels for the GitHub profile README (github.com/Siddita).
Run:  python build_svgs.py   -> assets/<panel>-light.svg and assets/<panel>-dark.svg
Every panel shares one width, padding, header style and palette. README picks light/dark with <picture>.
GitHub README images allow CSS animation inside the SVG, but no JS and no web fonts.
"""
import os, random
from xml.sax.saxutils import escape as esc

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
FONT = "'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
W, PAD = 1200, 48

SERIF = "Georgia, 'Times New Roman', serif"
THEMES = {  # taken from the LinkedIn banner: warm stone, charcoal serif, cornflower blue line-art
    "light": dict(card="#F4F1EC", line="#DCD5CA", tile="#FBF9F6", ink="#26231F", muted="#5E584F",
                  accent="#3F5FC4", tint="#ECE7E0", greys=["#ECE7E0", "#E6E0D7", "#DFD8CD"],
                  grid=["#D3DBF3", "#A9B8EA", "#7590DD", "#3F5FC4"], linkedin="#0A66C2", on_accent="#FFFFFF",
                  leaf="#7D8B6A", petal="#DCE3F8",
                  owl=dict(body="#3A3632", shade="#2E2B28", ear="#26231F", belly="#F4F1EC", fluff="#D6CEC2")),
    "dark": dict(card="#1E1C19", line="#3A3631", tile="#26231F", ink="#EFEAE3", muted="#B3AA9E",
                 accent="#93A9F2", tint="#2A2824", greys=["#26231F", "#2C2925", "#33302B"],
                 grid=["#2A3150", "#3B4A82", "#5872CC", "#93A9F2"], linkedin="#2F81F7", on_accent="#14130F",
                 leaf="#A3B08E", petal="#33406B",
                 owl=dict(body="#857C70", shade="#766E63", ear="#5E574E", belly="#F4F1EC", fluff="#D6CEC2")),
}

BASE_CSS = """
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
.in { animation: in .9s ease-out both; }
@keyframes in { from { opacity: 0 } to { opacity: 1 } }
"""


def panel(name, h, inner, css=""):
    for tname, t in THEMES.items():
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" font-family="{FONT}">
<style>{BASE_CSS}{css}</style>
<defs><clipPath id="clip"><rect width="{W}" height="{h}" rx="18"/></clipPath></defs>
<g clip-path="url(#clip)"><rect width="{W}" height="{h}" fill="{t['card']}"/>{inner(t)}</g>
<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="18" fill="none" stroke="{t['line']}"/>
</svg>"""
        with open(os.path.join(OUT, f"{name}-{tname}.svg"), "w", encoding="utf-8") as f:
            f.write(svg)
    print("built", name)


def header(t, title, sub):
    return (f'<circle cx="{PAD+6}" cy="58" r="6" fill="{t["accent"]}"/>'
            f'<text x="{PAD+24}" y="68" font-size="32" font-family="{SERIF}" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text x="{PAD}" y="104" font-size="20" fill="{t["muted"]}">{esc(sub)}</text>')


def edge_fades(t, y, h):
    return (f'<defs><linearGradient id="fl"><stop offset="0" stop-color="{t["card"]}"/><stop offset="1" stop-color="{t["card"]}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="fr" x1="1" x2="0"><stop offset="0" stop-color="{t["card"]}"/><stop offset="1" stop-color="{t["card"]}" stop-opacity="0"/></linearGradient></defs>'
            f'<rect y="{y}" width="80" height="{h}" fill="url(#fl)"/><rect x="{W-80}" y="{y}" width="80" height="{h}" fill="url(#fr)"/>')


def owl(x, y, s, o):
    """Original mascot: a small analyst owl in round glasses."""
    ink = "#1E1330"
    return f"""<g transform="translate({x} {y}) scale({s})">
<path d="M30 34 L22 4 L52 24 Z" fill="{o['ear']}"/><path d="M130 34 L138 4 L108 24 Z" fill="{o['ear']}"/>
<circle cx="80" cy="92" r="66" fill="{o['body']}"/><path d="M80 26 A66 66 0 0 1 80 158 Z" fill="{o['shade']}"/>
<ellipse cx="80" cy="112" rx="40" ry="44" fill="{o['belly']}"/>
<path d="M58 104 q6 5 12 0 M76 118 q6 5 12 0 M92 104 q6 5 12 0" stroke="{o['fluff']}" stroke-width="3" fill="none" stroke-linecap="round"/>
<circle cx="56" cy="66" r="24" fill="#FFFFFF"/><circle cx="104" cy="66" r="24" fill="#FFFFFF"/>
<g class="pupils"><circle cx="58" cy="68" r="10" fill="{ink}"/><circle cx="106" cy="68" r="10" fill="{ink}"/>
<circle cx="61" cy="64" r="3.5" fill="#FFFFFF"/><circle cx="109" cy="64" r="3.5" fill="#FFFFFF"/></g>
<g class="lids"><rect x="30" y="40" width="52" height="52" rx="26" fill="{o['body']}"/><rect x="78" y="40" width="52" height="52" rx="26" fill="{o['shade']}"/></g>
<circle cx="56" cy="66" r="26" fill="none" stroke="{ink}" stroke-width="5"/><circle cx="104" cy="66" r="26" fill="none" stroke="{ink}" stroke-width="5"/>
<path d="M82 66 h-4" stroke="{ink}" stroke-width="5"/><path d="M72 88 L88 88 L80 100 Z" fill="#FFB547"/>
</g>"""


def pills(t, x, y, names):
    out = []
    for n in names:
        w = len(n) * 10 + 30
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="none" stroke="{t["muted"]}"/>'
                   f'<text x="{x+w/2}" y="{y+23}" text-anchor="middle" font-size="17" fill="{t["ink"]}">{esc(n)}</text>')
        x += w + 10
    return "".join(out)


# 1. Hero ---------------------------------------------------------------
def hero():
    H, gy, cell, gap = 470, 290, 22, 3
    css = """
.tw { animation: tw 6s ease-in-out infinite; }
@keyframes tw { 0%,100% { opacity: 1 } 45% { opacity: .2 } 60% { opacity: 1 } }
.trip { animation: trip 16s ease-in-out infinite; }
@keyframes trip {
  0%,5% { transform: translate(0,190px) } 12%,18% { transform: translate(0,0) }
  25% { transform: translate(-40px,-214px) } 52%,60% { transform: translate(-830px,-214px) }
  84% { transform: translate(-40px,-214px) } 91% { transform: translate(0,0) } 97%,100% { transform: translate(0,190px) } }
.waddle { transform-box: fill-box; transform-origin: 50% 100%; animation: waddle .6s ease-in-out infinite alternate; }
@keyframes waddle { from { transform: rotate(-5deg) } to { transform: rotate(5deg) } }
.lids { transform-box: fill-box; transform-origin: center top; transform: scaleY(0); animation: blink 3.5s infinite; }
@keyframes blink { 0%,90%,100% { transform: scaleY(0) } 94% { transform: scaleY(1) } }
.pupils { animation: look 7s ease-in-out infinite; }
@keyframes look { 0%,30% { transform: none } 40%,60% { transform: translateX(-7px) } 70%,100% { transform: translateX(3px) } }
"""
    def inner(t):
        random.seed(7)
        cells = []
        for c in range(48):
            for r in range(7):
                x, y, roll = c * (cell + gap) + 2, gy + r * (cell + gap), random.random()
                if roll < 0.15:
                    cells.append(f'<rect class="tw" style="animation-delay:{random.uniform(0,6):.2f}s" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{random.choice(t["grid"])}"/>')
                elif roll < 0.6:
                    cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{random.choice(t["greys"])}"/>')
        cx, cy = 900 + 80, gy + 6 + 92
        return f"""<defs><radialGradient id="soft"><stop offset=".7" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<mask id="hole" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>
<circle class="trip" cx="{cx}" cy="{cy}" r="118" fill="url(#soft)"/></mask></defs>
<g mask="url(#hole)"><g class="in">
<text x="{PAD}" y="76" font-size="22" fill="{t['muted']}">Hi, I'm Siddita Varma</text>
<text x="{PAD}" y="132" font-size="36" font-family="{SERIF}" fill="{t['ink']}">{esc("Business Analysis | Software Analyst & Developer")}</text>
<text x="{PAD}" y="184" font-size="36" font-family="{SERIF}" fill="{t['ink']}">{esc("SQL, Python & AI Automation | Event Host & Judge")}</text>
<text x="{PAD}" y="236" font-size="36" font-family="{SERIF}" font-style="italic" fill="{t['accent']}">Tech Creator with 400K+ Views across YouTube and Instagram</text>
</g>
</g>{''.join(cells)}<g class="trip"><g class="waddle">{owl(900, gy + 6, 1.0, t['owl'])}</g></g>"""
    panel("hero", H, inner, css)


# 2. Impact slider ------------------------------------------------------
STATS = [("75%", "less manual work", "school workflows · Orion"), ("10M+", "manufacturing logs", "analyzed · Bosch"),
         ("450→180ms", "API latency", "FastAPI · Sttarkel"), ("Top 800", "of 31,000+ teams", "Meta PyTorch OpenEnv"),
         ("400K+", "views", "as a tech creator"), ("20+", "events hosted", "and Inceptrix judge")]


def impact():
    H, cw, g = 330, 300, 20
    span = len(STATS) * (cw + g)
    css = f""".slide {{ animation: slide 30s linear infinite; }}
@keyframes slide {{ from {{ transform: translateX({PAD}px) }} to {{ transform: translateX({PAD - span}px) }} }}"""
    def inner(t):
        cards = "".join(
            f'<g transform="translate({i*(cw+g)} 136)"><rect width="{cw}" height="160" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>'
            f'<text x="24" y="64" font-size="44" font-weight="700" fill="{t["accent"]}">{esc(a)}</text>'
            f'<text x="24" y="104" font-size="22" fill="{t["ink"]}">{esc(b)}</text>'
            f'<text x="24" y="134" font-size="20" fill="{t["muted"]}">{esc(c)}</text></g>'
            for i, (a, b, c) in enumerate(STATS + STATS))
        return header(t, "Impact", "Numbers from my work so far") + f'<g class="slide">{cards}</g>' + edge_fades(t, 126, 180)
    panel("impact", H, inner, css)


# 3. Quote --------------------------------------------------------------
def quote():
    H = 310
    lines = ["I like finding what's actually broken in a workflow,", "then building something that fixes it."]
    n = sum(len(l.split()) for l in lines)
    end = 0.3 + n * 0.14
    css = f""".w {{ animation: lit .5s ease-out both; }}
@keyframes lit {{ from {{ opacity: .15 }} to {{ opacity: 1 }} }}
.u {{ stroke-dasharray: 260; stroke-dashoffset: 260; animation: draw .9s {end:.2f}s ease-out forwards; }}
@keyframes draw {{ to {{ stroke-dashoffset: 0 }} }}"""
    def inner(t):
        k, out = 0, []
        for li, line in enumerate(lines):
            spans = []
            for word in line.split():
                spans.append(f'<tspan class="w" style="animation-delay:{0.3+k*0.14:.2f}s">{esc(word)} </tspan>')
                k += 1
            out.append(f'<text x="{PAD+40}" y="{186+li*54}" font-size="40" font-family="{SERIF}" font-style="italic" fill="{t["ink"]}">{"".join(spans)}</text>')
        return (header(t, "How I work", "The one line that sums me up") +
                f'<rect x="{PAD}" y="130" width="{W-2*PAD}" height="146" rx="14" fill="{t["tint"]}"/>' + "".join(out) +
                f'<path class="u" d="M{PAD+585} 256 C {PAD+640} 250, {PAD+720} 250, {PAD+790} 255" stroke="{t["accent"]}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    panel("quote", H, inner, css)


# 4. Projects -----------------------------------------------------------
PROJECTS = [
    ("Teacher workflow automation", "Work · Orion", ["Mapped teacher and admin workflows, then", "shipped a RAG assistant and AI planner:", "up to 75% less manual work."], "Python · FastAPI · Claude"),
    ("Predictive maintenance assistant", "Work · Bosch", ["Multi-agent chatbot and maintenance", "dashboards over 10M+ manufacturing", "log records."], "Hadoop · LangChain · Next.js"),
    ("AskDocs", "Build", ["RAG + agent assistant that answers", "questions from your own documents,", "with sources."], "Python · RAG · Agents"),
    ("Blackstart City", "Hackathon finalist", ["Reinforcement learning that plans", "power-grid recovery after a blackout.", "Meta PyTorch OpenEnv build."], "Python · RL · PyTorch"),
]


def projects():
    g = 24
    cw, ch = (W - 2 * PAD - g) // 2, 250
    H = 130 + 2 * ch + g + PAD
    def inner(t):
        out = []
        for i, (title, tag, desc, stack) in enumerate(PROJECTS):
            x, y = PAD + (i % 2) * (cw + g), 130 + (i // 2) * (ch + g)
            tw = 24 + len(tag) * 10
            out.append(f"""<g class="in" style="animation-delay:{i*0.15:.2f}s" transform="translate({x} {y})">
<rect width="{cw}" height="{ch}" rx="14" fill="{t['tile']}" stroke="{t['line']}"/>
<text x="28" y="52" font-size="28" font-family="{SERIF}" fill="{t['ink']}">{esc(title)}</text>
<rect x="28" y="70" width="{tw}" height="30" rx="15" fill="{t['tint']}"/>
<text x="{28+tw/2}" y="91" text-anchor="middle" font-size="17" font-weight="600" fill="{t['accent']}">{esc(tag)}</text>
{''.join(f'<text x="28" y="{138+j*28}" font-size="21" fill="{t["muted"]}">{esc(l)}</text>' for j, l in enumerate(desc))}
<text x="28" y="{ch-20}" font-size="19" font-weight="600" fill="{t['ink']}">{esc(stack)}</text></g>""")
        return header(t, "Selected work", "Analysis that shipped, and things I built") + "".join(out)
    panel("projects", H, inner)


# 5. Experience: the LinkedIn banner's path, scribble -> stops -> flower --
import math
STOPS = [  # (x, y, date, role, org, label side, anchor) - jobs only
    (270, 404, "May 2025 – Mar 2026", "AI Intern, dev team lead", "Sttarkel Technologies", "below", "start"),
    (610, 316, "Aug – Oct 2025", "AI Intern, Manufacturing Digital", "Bosch", "above", "end"),
    (1040, 204, "Apr 2026 – now", "Software Analyst & Developer", "Orion STEM", "above", "end"),
]


def journey_path():
    pts = []
    for k in range(0, 161):  # prolate cycloid = the "messy workflow" scribble
        tt = k / 160 * 4 * 2 * math.pi
        pts.append((60 + 2.6 * tt - 15 * math.sin(tt), 440 - 15 * math.cos(tt) + 15))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    nodes = [(pts[-1][0], pts[-1][1])] + [(x, y) for x, y, *_ in STOPS]
    for (x0, y0), (x1, y1) in zip(nodes, nodes[1:]):
        mx = (x0 + x1) / 2
        d += f" C{mx:.1f} {y0:.1f} {mx:.1f} {y1:.1f} {x1} {y1}"
    return d


def experience():
    H = 590
    n = len(STOPS)
    css = """.draw { stroke-dasharray: 1800; stroke-dashoffset: 1800; animation: draw 3.2s ease-in-out .2s forwards; }
@keyframes draw { to { stroke-dashoffset: 0 } }
.pop { transform-box: fill-box; transform-origin: center; animation: pop .5s cubic-bezier(.3,1.6,.5,1) both; }
@keyframes pop { from { transform: scale(0) } to { transform: scale(1) } }
.bloom { transform-box: fill-box; transform-origin: center; animation: bloom 1s cubic-bezier(.3,1.5,.5,1) 3.3s both, sway 4s ease-in-out 4.3s infinite alternate; }
@keyframes bloom { from { transform: scale(0) rotate(-60deg) } to { transform: scale(1) rotate(0) } }
@keyframes sway { from { transform: rotate(-6deg) } to { transform: rotate(6deg) } }"""
    def inner(t):
        out = [header(t, "Experience", "From messy workflows to working solutions, one stop at a time")]
        out.append(f'<path class="draw" d="{journey_path()}" fill="none" stroke="{t["ink"]}" stroke-width="2.5" stroke-linecap="round"/>')
        out.append(f'<text x="56" y="510" font-size="17" font-style="italic" font-family="{SERIF}" fill="{t["muted"]}">messy workflow</text>')
        prev = (125, 440)
        for k, (x, y, date, role, org, side, anchor) in enumerate(STOPS):
            delay = 0.6 + k * 0.6
            lx, ly = (prev[0] + x) / 2, (prev[1] + y) / 2 - 6   # a leaf between stops
            ang = -35 if k % 2 else -145
            out.append(f'<g class="pop" style="animation-delay:{delay-0.2:.2f}s"><ellipse cx="{lx:.0f}" cy="{ly-12:.0f}" rx="13" ry="6" transform="rotate({ang} {lx:.0f} {ly-6:.0f})" fill="{t["leaf"]}"/></g>')
            prev = (x, y)
            if k == n - 1:
                petals = "".join(f'<ellipse cx="{x}" cy="{y-17}" rx="10" ry="18" transform="rotate({a} {x} {y})" fill="{t["petal"]}" stroke="{t["accent"]}" stroke-width="2"/>' for a in range(0, 360, 60))
                out.append(f'<g class="bloom">{petals}<circle cx="{x}" cy="{y}" r="8" fill="{t["accent"]}"/></g>')
            else:
                out.append(f'<g class="pop" style="animation-delay:{delay:.2f}s"><circle cx="{x}" cy="{y}" r="10" fill="{t["card"]}" stroke="{t["accent"]}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="4" fill="{t["accent"]}"/></g>')
            tx = x + (16 if anchor == "start" else -24 if k == n - 1 else -16)
            base = y + 44 if side == "below" else y - 84
            out.append(f'<g class="in" style="animation-delay:{delay+0.15:.2f}s" text-anchor="{anchor}">'
                       f'<text x="{tx}" y="{base}" font-size="17" fill="{t["accent"]}">{esc(date)}</text>'
                       f'<text x="{tx}" y="{base+28}" font-size="23" font-family="{SERIF}" fill="{t["ink"]}">{esc(role)}</text>'
                       f'<text x="{tx}" y="{base+52}" font-size="18" fill="{t["muted"]}">{esc(org)}</text></g>')
        out.append(f'<line x1="{PAD}" x2="{W-PAD}" y1="{H-64}" y2="{H-64}" stroke="{t["line"]}"/>')
        out.append(f'<text x="{PAD}" y="{H-28}" font-size="18" fill="{t["muted"]}">Also: Secretary, IEEE &amp; Rotaract · Meta PyTorch OpenEnv finalist · Inceptrix judge · Riavo Avenue co-founder · 20+ events</text>')
        return "".join(out)
    panel("experience", H, inner, css)


# 6. Connect ------------------------------------------------------------
def connect():
    H = 300
    css = """.pulse { transform-box: fill-box; transform-origin: center; animation: pulse 2.4s ease-in-out infinite; }
@keyframes pulse { 0%,100% { transform: scale(1) } 50% { transform: scale(1.04) } }"""
    def inner(t):
        return (header(t, "Let's connect", "Open to Business Analyst roles in Bengaluru, on-site or hybrid") +
                f'<circle cx="{PAD+56}" cy="200" r="56" fill="{t["accent"]}"/>'
                f'<text x="{PAD+56}" y="215" text-anchor="middle" font-size="40" font-weight="700" fill="{t["on_accent"]}">SV</text>'
                f'<text x="{PAD+140}" y="192" font-size="34" font-family="{SERIF}" fill="{t["ink"]}">Siddita Varma</text>'
                f'<text x="{PAD+140}" y="228" font-size="21" fill="{t["muted"]}">Business Analysis | Software Analyst &amp; Developer</text>'
                f'<g class="pulse"><rect x="{W-PAD-310}" y="171" width="310" height="58" rx="29" fill="{t["linkedin"]}"/>'
                f'<text x="{W-PAD-155}" y="208" text-anchor="middle" font-size="22" font-weight="700" fill="#FFFFFF">Connect on LinkedIn →</text></g>')
    panel("connect", H, inner, css)


if __name__ == "__main__":
    for old in os.listdir(OUT):
        if old.endswith(".svg"):
            os.remove(os.path.join(OUT, old))
    hero(); impact(); quote(); projects(); experience(); connect()
