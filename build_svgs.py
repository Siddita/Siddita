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


def panel(name, h, inner, css="", w=W):
    for tname, t in THEMES.items():
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<style>{BASE_CSS}{css}</style>
<defs><clipPath id="clip"><rect width="{w}" height="{h}" rx="18"/></clipPath></defs>
<g clip-path="url(#clip)"><rect width="{w}" height="{h}" fill="{t['card']}"/>{inner(t)}</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="18" fill="none" stroke="{t['line']}"/>
</svg>"""
        with open(os.path.join(OUT, f"{name}-{tname}.svg"), "w", encoding="utf-8") as f:
            f.write(svg)
    print("built", name)


def header(t, title, sub, pad=PAD, sub_size=20):
    return (f'<circle cx="{pad+6}" cy="58" r="6" fill="{t["accent"]}"/>'
            f'<text x="{pad+24}" y="68" font-size="32" font-family="{SERIF}" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text x="{pad}" y="104" font-size="{sub_size}" fill="{t["muted"]}">{esc(sub)}</text>')


def edge_fades(t, y, h, w=W):
    return (f'<defs><linearGradient id="fl"><stop offset="0" stop-color="{t["card"]}"/><stop offset="1" stop-color="{t["card"]}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="fr" x1="1" x2="0"><stop offset="0" stop-color="{t["card"]}"/><stop offset="1" stop-color="{t["card"]}" stop-opacity="0"/></linearGradient></defs>'
            f'<rect y="{y}" width="80" height="{h}" fill="url(#fl)"/><rect x="{w-80}" y="{y}" width="80" height="{h}" fill="url(#fr)"/>')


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
    H, gy, cell, gap = 500, 318, 22, 3
    css = """
.tw { animation: tw 6s ease-in-out infinite; }
@keyframes tw { 0%,100% { opacity: 1 } 45% { opacity: .2 } 60% { opacity: 1 } }
.trip { animation: trip 25s ease-in-out infinite; }
@keyframes trip { 0.00% { transform: translate(0px,140px); opacity: 0 } 0.80% { transform: translate(0px,140px); opacity: 1 } 4.00% { transform: translate(0px,0px) } 6.60% { transform: translate(0px,-40px) } 9.20% { transform: translate(0px,0px) } 11.80% { transform: translate(0px,-40px) } 14.40% { transform: translate(0px,0px) } 18.00% { transform: translate(0px,140px); opacity: 1 } 19.20% { transform: translate(0px,140px); opacity: 0 } 20.00% { transform: translate(-900px,140px); opacity: 0 } 20.80% { transform: translate(-900px,140px); opacity: 1 } 24.00% { transform: translate(-900px,0px) } 26.60% { transform: translate(-900px,-40px) } 29.20% { transform: translate(-900px,0px) } 31.80% { transform: translate(-900px,-40px) } 34.40% { transform: translate(-900px,0px) } 38.00% { transform: translate(-900px,140px); opacity: 1 } 39.20% { transform: translate(-900px,140px); opacity: 0 } 40.00% { transform: translate(-330px,140px); opacity: 0 } 40.80% { transform: translate(-330px,140px); opacity: 1 } 44.00% { transform: translate(-330px,0px) } 46.60% { transform: translate(-330px,-40px) } 49.20% { transform: translate(-330px,0px) } 51.80% { transform: translate(-330px,-40px) } 54.40% { transform: translate(-330px,0px) } 58.00% { transform: translate(-330px,140px); opacity: 1 } 59.20% { transform: translate(-330px,140px); opacity: 0 } 60.00% { transform: translate(-720px,140px); opacity: 0 } 60.80% { transform: translate(-720px,140px); opacity: 1 } 64.00% { transform: translate(-720px,0px) } 66.60% { transform: translate(-720px,-40px) } 69.20% { transform: translate(-720px,0px) } 71.80% { transform: translate(-720px,-40px) } 74.40% { transform: translate(-720px,0px) } 78.00% { transform: translate(-720px,140px); opacity: 1 } 79.20% { transform: translate(-720px,140px); opacity: 0 } 80.00% { transform: translate(-520px,140px); opacity: 0 } 80.80% { transform: translate(-520px,140px); opacity: 1 } 84.00% { transform: translate(-520px,0px) } 86.60% { transform: translate(-520px,-40px) } 89.20% { transform: translate(-520px,0px) } 91.80% { transform: translate(-520px,-40px) } 94.40% { transform: translate(-520px,0px) } 98.00% { transform: translate(-520px,140px); opacity: 1 } 99.20% { transform: translate(-520px,140px); opacity: 0 } 100% { transform: translate(0px,140px); opacity: 0 } }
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
</defs>
<g><g class="in">
<text x="{PAD}" y="76" font-size="22" fill="{t['muted']}">Hi, I'm Siddita Varma</text>
<text x="{PAD}" y="130" font-size="36" font-family="{SERIF}" fill="{t['ink']}">{esc("Business Analyst | Software Analyst & Developer")}</text>
<text x="{PAD}" y="180" font-size="36" font-family="{SERIF}" fill="{t['ink']}">{esc("SQL, Python & AI Automation | Event Host & Judge")}</text>
<text x="{PAD}" y="232" font-size="36" font-family="{SERIF}" font-style="italic" fill="{t['accent']}">Founder, Siddita Labs</text>
<text x="{PAD}" y="272" font-size="22" fill="{t['muted']}">Digital products to help students learn AI for free · Tech creator with 400K+ views</text>
</g>
</g>{''.join(cells)}<g class="trip"><g class="waddle">{owl(1000, gy + 50, 0.72, t['owl'])}</g></g>"""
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


# 3. How I work: a business-analysis process ----------------------------
STEPS = [  # (title, desktop lines, phone line)
    ("Listen", ["Stakeholder interviews", "and workshops to find", "the real problem"], "Stakeholder interviews and workshops"),
    ("Map", ["As-is and to-be process", "maps that show where", "time and money leak"], "As-is and to-be process maps"),
    ("Define", ["Requirements, user", "stories and acceptance", "criteria teams can build"], "User stories and acceptance criteria"),
    ("Measure", ["SQL and KPIs to prove", "the change worked,", "then UAT and adoption"], "SQL, KPIs, UAT and adoption"),
]
WORK_SUB = "Business analysis, from first conversation to measured result"


def work_css(n_words):
    """Loops: the quote re-lights every 12 s; a spotlight walks steps 1-4 every 8 s."""
    return """.w { animation: lit 12s ease-out infinite both; }
@keyframes lit { 0% { opacity: .15 } 4%,88% { opacity: 1 } 94%,100% { opacity: .15 } }
.step { animation: step .6s ease-out both; }
@keyframes step { from { opacity: 0; transform: translateY(14px) } to { opacity: 1; transform: none } }
.flow { stroke-dasharray: 6 8; animation: flow 1.2s linear infinite; }
@keyframes flow { to { stroke-dashoffset: -14 } }
.lift { animation: lift 8s ease-in-out infinite both; }
@keyframes lift { 0%,27%,100% { transform: none } 4%,22% { transform: translateY(-6px) } }
.hi { animation: hi 8s ease-in-out infinite both; }
@keyframes hi { 0%,27%,100% { opacity: 0 } 4%,22% { opacity: 1 } }
.ring { transform-box: fill-box; transform-origin: center; animation: ring 8s ease-in-out infinite both; }
@keyframes ring { 0%,14%,100% { transform: scale(1) } 6% { transform: scale(1.2) } }"""


def quote_lines(t, lines, x, y0, step, size):
    """Words light up one by one; the closing words are in the accent colour."""
    k, out = 0, []
    for li, line in enumerate(lines):
        spans = []
        for word in line.split():
            col = t["accent"] if word in ("act", "on.") else t["ink"]
            spans.append(f'<tspan class="w" fill="{col}" style="animation-delay:{0.3+k*0.12:.2f}s">{esc(word)} </tspan>')
            k += 1
        out.append(f'<text x="{x}" y="{y0+li*step}" font-size="{size}" font-family="{SERIF}" font-style="italic">{"".join(spans)}</text>')
    return "".join(out), k


def quote():
    lines = ["I find what's actually broken in a process,", "and turn it into requirements people can act on."]
    g = 24
    cw = (W - 2 * PAD - 3 * g) // 4
    H = 130 + 150 + 28 + 206 + PAD
    def inner(t):
        q, n = quote_lines(t, lines, PAD + 36, 192, 50, 36)
        out = [header(t, "How I work", WORK_SUB),
               f'<rect x="{PAD}" y="130" width="{W-2*PAD}" height="150" rx="14" fill="{t["tint"]}"/>', q]
        y = 308
        for i, (title, desc, _) in enumerate(STEPS):
            x, d = PAD + i * (cw + g), 0.9 + i * 0.35
            if i:
                out.append(f'<path class="flow" d="M{x-g+2} {y+60} h{g-4}" stroke="{t["accent"]}" stroke-width="3"/>')
            sd = f'style="animation-delay:{1.5+i*2:.2f}s"'
            out.append(f'<g class="step" style="animation-delay:{d:.2f}s"><g class="lift" {sd}><rect x="{x}" y="{y}" width="{cw}" height="206" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>'
                       f'<rect class="hi" {sd} x="{x}" y="{y}" width="{cw}" height="206" rx="14" fill="none" stroke="{t["accent"]}" stroke-width="2.5"/>'
                       f'<g class="ring" {sd}><circle cx="{x+44}" cy="{y+60}" r="22" fill="{t["accent"]}"/></g>'
                       f'<text x="{x+44}" y="{y+68}" text-anchor="middle" font-size="22" font-weight="700" fill="{t["on_accent"]}">{i+1}</text>'
                       f'<text x="{x+80}" y="{y+70}" font-size="28" font-family="{SERIF}" fill="{t["ink"]}">{title}</text>'
                       + "".join(f'<text x="{x+24}" y="{y+128+j*30}" font-size="20" fill="{t["muted"]}">{esc(l)}</text>' for j, l in enumerate(desc))
                       + '</g></g>')
        return "".join(out)
    panel("quote", H, inner, work_css(sum(len(l.split()) for l in lines)))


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
        return header(t, "Selected work", "Analysis that shipped, and things I built · Click for my full portfolio →") + "".join(out)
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


def journey_loop_css(length, bloom_delay):
    """Experience plays on a 12 s loop: draw, pop, bloom, hold, then unwind in order."""
    return f""".draw {{ stroke-dasharray: {length}; stroke-dashoffset: {length}; animation: draw 12s ease-in-out .2s infinite both; }}
@keyframes draw {{ 0% {{ stroke-dashoffset: {length} }} 26%,74% {{ stroke-dashoffset: 0 }} 86%,100% {{ stroke-dashoffset: {length} }} }}
.pop {{ transform-box: fill-box; transform-origin: center; animation: pop 12s cubic-bezier(.3,1.6,.5,1) infinite both; }}
@keyframes pop {{ 0% {{ transform: scale(0) }} 4%,72% {{ transform: scale(1) }} 76%,100% {{ transform: scale(0) }} }}
.lab {{ animation: lab 12s ease-out infinite both; }}
@keyframes lab {{ 0% {{ opacity: 0 }} 6%,72% {{ opacity: 1 }} 76%,100% {{ opacity: 0 }} }}
.bloom {{ transform-box: fill-box; transform-origin: center; animation: bloom 12s cubic-bezier(.3,1.5,.5,1) {bloom_delay}s infinite both; }}
@keyframes bloom {{ 0% {{ transform: scale(0) rotate(-60deg) }} 8%,52% {{ transform: scale(1) rotate(0) }} 58%,100% {{ transform: scale(0) rotate(-60deg) }} }}
.sway {{ transform-box: fill-box; transform-origin: center; animation: sway 4s ease-in-out infinite alternate; }}
@keyframes sway {{ from {{ transform: rotate(-6deg) }} to {{ transform: rotate(6deg) }} }}"""


def experience():
    H = 590
    n = len(STOPS)
    css = journey_loop_css(1340, 3.3)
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
                out.append(f'<g class="bloom"><g class="sway">{petals}<circle cx="{x}" cy="{y}" r="8" fill="{t["accent"]}"/></g></g>')
            else:
                out.append(f'<g class="pop" style="animation-delay:{delay:.2f}s"><circle cx="{x}" cy="{y}" r="10" fill="{t["card"]}" stroke="{t["accent"]}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="4" fill="{t["accent"]}"/></g>')
            tx = x + (16 if anchor == "start" else -24 if k == n - 1 else -16)
            base = y + 44 if side == "below" else y - 84
            out.append(f'<g class="lab" style="animation-delay:{delay+0.15:.2f}s" text-anchor="{anchor}">'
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
                f'<text x="{PAD+140}" y="228" font-size="21" fill="{t["muted"]}">Business Analyst | Software Analyst &amp; Developer</text>'
                f'<g class="pulse"><rect x="{W-PAD-310}" y="171" width="310" height="58" rx="29" fill="{t["linkedin"]}"/>'
                f'<text x="{W-PAD-155}" y="208" text-anchor="middle" font-size="22" font-weight="700" fill="#FFFFFF">Connect on LinkedIn →</text></g>')
    panel("connect", H, inner, css)


# 7. Siddita Labs -------------------------------------------------------
LABS_TAGS = ["AI, explained simply", "Free resources", "Built for students"]
LABS_CSS = """.pulse { transform-box: fill-box; transform-origin: center; animation: pulse 2.4s ease-in-out infinite; }
@keyframes pulse { 0%,100% { transform: scale(1) } 50% { transform: scale(1.04) } }
.spark { transform-box: fill-box; transform-origin: center; animation: spark 3s ease-in-out infinite both; }
@keyframes spark { 0%,100% { transform: scale(.4) rotate(0); opacity: .3 } 50% { transform: scale(1) rotate(45deg); opacity: 1 } }"""


def sparkle(x, y, r, col, delay):
    d = f"M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r} Z"
    return f'<path class="spark" style="animation-delay:{delay}s" d="{d}" fill="{col}"/>'


def labs():
    H = 300
    def inner(t):
        return (header(t, "Siddita Labs", "My website, where I talk about AI and share free resources") +
                sparkle(PAD + 236, 46, 12, t["accent"], 0) + sparkle(PAD + 262, 68, 7, t["accent"], 1) +
                f'<text x="{PAD}" y="162" font-size="26" font-family="{SERIF}" fill="{t["ink"]}">Digital products to help students learn AI for free.</text>'
                + pills(t, PAD, 194, LABS_TAGS) +
                f'<g class="pulse"><rect x="{W-PAD-300}" y="176" width="300" height="58" rx="29" fill="{t["accent"]}"/>'
                f'<text x="{W-PAD-150}" y="213" text-anchor="middle" font-size="22" font-weight="700" fill="{t["on_accent"]}">Visit Siddita Labs →</text></g>')
    panel("labs", H, inner, LABS_CSS)


# Phone layouts ---------------------------------------------------------
# On a phone GitHub draws the README about 280-300px wide (inside its bordered box).
# These are 480 wide, so 20px type lands near 12-13px and headings near 17-18px.
# README picks them with <source media="(min-width: 700px)"> for desktop, phone otherwise.
import textwrap
MW, MP = 480, 24
PHONE_STEPS = [["Stakeholder interviews", "and workshops"], ["As-is and to-be", "process maps"],
               ["User stories and", "acceptance criteria"], ["SQL, KPIs, UAT", "and adoption"]]


def mheader(t, title, sub):
    return header(t, title, sub, pad=MP, sub_size=20)


def hero_m():
    H, gy, cell, gap, s = 560, 388, 22, 3, 0.7
    ox = 362
    css = f"""
.tw {{ animation: tw 6s ease-in-out infinite; }}
@keyframes tw {{ 0%,100% {{ opacity: 1 }} 45% {{ opacity: .2 }} 60% {{ opacity: 1 }} }}
.trip {{ animation: trip 22s ease-in-out infinite; }}
@keyframes trip {{ 0.00% {{ transform: translate(0px,130px); opacity: 0 }} 0.80% {{ transform: translate(0px,130px); opacity: 1 }} 4.00% {{ transform: translate(0px,0px) }} 6.60% {{ transform: translate(0px,-46px) }} 9.20% {{ transform: translate(0px,0px) }} 11.80% {{ transform: translate(0px,-46px) }} 14.40% {{ transform: translate(0px,0px) }} 18.00% {{ transform: translate(0px,130px); opacity: 1 }} 19.20% {{ transform: translate(0px,130px); opacity: 0 }} 20.00% {{ transform: translate(-320px,130px); opacity: 0 }} 20.80% {{ transform: translate(-320px,130px); opacity: 1 }} 24.00% {{ transform: translate(-320px,0px) }} 26.60% {{ transform: translate(-320px,-46px) }} 29.20% {{ transform: translate(-320px,0px) }} 31.80% {{ transform: translate(-320px,-46px) }} 34.40% {{ transform: translate(-320px,0px) }} 38.00% {{ transform: translate(-320px,130px); opacity: 1 }} 39.20% {{ transform: translate(-320px,130px); opacity: 0 }} 40.00% {{ transform: translate(-120px,130px); opacity: 0 }} 40.80% {{ transform: translate(-120px,130px); opacity: 1 }} 44.00% {{ transform: translate(-120px,0px) }} 46.60% {{ transform: translate(-120px,-46px) }} 49.20% {{ transform: translate(-120px,0px) }} 51.80% {{ transform: translate(-120px,-46px) }} 54.40% {{ transform: translate(-120px,0px) }} 58.00% {{ transform: translate(-120px,130px); opacity: 1 }} 59.20% {{ transform: translate(-120px,130px); opacity: 0 }} 60.00% {{ transform: translate(-260px,130px); opacity: 0 }} 60.80% {{ transform: translate(-260px,130px); opacity: 1 }} 64.00% {{ transform: translate(-260px,0px) }} 66.60% {{ transform: translate(-260px,-46px) }} 69.20% {{ transform: translate(-260px,0px) }} 71.80% {{ transform: translate(-260px,-46px) }} 74.40% {{ transform: translate(-260px,0px) }} 78.00% {{ transform: translate(-260px,130px); opacity: 1 }} 79.20% {{ transform: translate(-260px,130px); opacity: 0 }} 80.00% {{ transform: translate(-60px,130px); opacity: 0 }} 80.80% {{ transform: translate(-60px,130px); opacity: 1 }} 84.00% {{ transform: translate(-60px,0px) }} 86.60% {{ transform: translate(-60px,-46px) }} 89.20% {{ transform: translate(-60px,0px) }} 91.80% {{ transform: translate(-60px,-46px) }} 94.40% {{ transform: translate(-60px,0px) }} 98.00% {{ transform: translate(-60px,130px); opacity: 1 }} 99.20% {{ transform: translate(-60px,130px); opacity: 0 }} 100% {{ transform: translate(0px,130px); opacity: 0 }} }}
  25% {{ transform: translate(-6px,-178px) }} 52%,60% {{ transform: translate(-318px,-178px) }}
  84% {{ transform: translate(-6px,-178px) }} 91% {{ transform: translate(0,0) }} 97%,100% {{ transform: translate(0,170px) }} }}
.waddle {{ transform-box: fill-box; transform-origin: 50% 100%; animation: waddle .6s ease-in-out infinite alternate; }}
@keyframes waddle {{ from {{ transform: rotate(-5deg) }} to {{ transform: rotate(5deg) }} }}
.lids {{ transform-box: fill-box; transform-origin: center top; transform: scaleY(0); animation: blink 3.5s infinite; }}
@keyframes blink {{ 0%,90%,100% {{ transform: scaleY(0) }} 94% {{ transform: scaleY(1) }} }}
"""
    lines = [("Business Analyst", "ink", ""), ("Software Analyst & Developer", "ink", ""),
             ("SQL, Python & AI Automation", "ink", ""), ("Event Host & Judge", "ink", ""),
             ("Founder, Siddita Labs", "accent", "italic")]
    sub = ["Digital products to help students", "learn AI for free · 400K+ views"]
    def inner(t):
        random.seed(7)
        cells = []
        for c in range(20):
            for r in range(7):
                x, y, roll = c * (cell + gap) + 2, gy + r * (cell + gap), random.random()
                if roll < 0.15:
                    cells.append(f'<rect class="tw" style="animation-delay:{random.uniform(0,6):.2f}s" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{random.choice(t["grid"])}"/>')
                elif roll < 0.6:
                    cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{random.choice(t["greys"])}"/>')
        cx, cy = ox + 80 * s, gy + 4 + 92 * s
        text = "".join(f'<text x="{MP}" y="{110+i*40+(10 if i >= 4 else 0)}" font-size="29" font-family="{SERIF}" font-style="{st or "normal"}" fill="{t[col]}">{esc(l)}</text>'
                       for i, (l, col, st) in enumerate(lines))
        text += "".join(f'<text x="{MP}" y="{318+j*28}" font-size="20" fill="{t["muted"]}">{esc(l)}</text>' for j, l in enumerate(sub))
        return f"""<defs><radialGradient id="soft"><stop offset=".7" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>
<g><g class="in"><text x="{MP}" y="62" font-size="21" fill="{t['muted']}">Hi, I'm Siddita Varma</text>{text}</g></g>
{''.join(cells)}<g class="trip"><g class="waddle">{owl(ox, gy + 58, 0.6, t['owl'])}</g></g>"""
    panel("hero-m", H, inner, css, MW)


def impact_m():
    H, cw, g = 300, 280, 16
    span = len(STATS) * (cw + g)
    css = f""".slide {{ animation: slide 30s linear infinite; }}
@keyframes slide {{ from {{ transform: translateX({MP}px) }} to {{ transform: translateX({MP - span}px) }} }}"""
    def inner(t):
        cards = "".join(
            f'<g transform="translate({i*(cw+g)} 126)"><rect width="{cw}" height="150" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>'
            f'<text x="20" y="56" font-size="38" font-weight="700" fill="{t["accent"]}">{esc(a)}</text>'
            f'<text x="20" y="94" font-size="22" fill="{t["ink"]}">{esc(b)}</text>'
            f'<text x="20" y="124" font-size="20" fill="{t["muted"]}">{esc(c)}</text></g>'
            for i, (a, b, c) in enumerate(STATS + STATS))
        return mheader(t, "Impact", "Numbers from my work so far") + f'<g class="slide">{cards}</g>' + edge_fades(t, 116, 170, MW)
    panel("impact-m", H, inner, css, MW)


def quote_m():
    lines = ["I find what's actually broken", "in a process, and turn it into", "requirements people can act on."]
    rh, y0 = 116, 312
    H = y0 + len(STEPS) * rh + 6
    def inner(t):
        q, n = quote_lines(t, lines, MP + 20, 174, 36, 26)
        out = [mheader(t, "How I work", "From first conversation to measured result"),
               f'<rect x="{MP}" y="130" width="{MW-2*MP}" height="152" rx="14" fill="{t["tint"]}"/>', q]
        out.append(f'<path class="flow" d="M{MP+26} {y0+26} V{y0+(len(STEPS)-1)*rh+26}" stroke="{t["accent"]}" stroke-width="3"/>')
        for i, ((title, _, _), desc) in enumerate(zip(STEPS, PHONE_STEPS)):
            y, d = y0 + i * rh, 0.9 + i * 0.35
            sd = f'style="animation-delay:{1.5+i*2:.2f}s"'
            out.append(f'<rect class="hi" {sd} x="{MP+60}" y="{y-8}" width="{MW-2*MP-60}" height="104" rx="14" fill="{t["tint"]}" stroke="{t["accent"]}" stroke-width="2"/>')
            out.append(f'<g class="step" style="animation-delay:{d:.2f}s">'
                       f'<g class="ring" {sd}><circle cx="{MP+26}" cy="{y+26}" r="22" fill="{t["accent"]}"/></g>'
                       f'<text x="{MP+26}" y="{y+34}" text-anchor="middle" font-size="22" font-weight="700" fill="{t["on_accent"]}">{i+1}</text>'
                       f'<text x="{MP+76}" y="{y+26}" font-size="27" font-family="{SERIF}" fill="{t["ink"]}">{title}</text>'
                       + "".join(f'<text x="{MP+76}" y="{y+58+j*27}" font-size="21" fill="{t["muted"]}">{esc(l)}</text>' for j, l in enumerate(desc))
                       + '</g>')
        return "".join(out)
    panel("quote-m", H, inner, work_css(sum(len(l.split()) for l in lines)), MW)


def projects_m():
    g, cw = 16, MW - 2 * MP
    cards = [(title, tag, textwrap.wrap(" ".join(desc), 34), stack) for title, tag, desc, stack in PROJECTS]
    heights = [110 + len(d) * 28 + 40 for _, _, d, _ in cards]
    H = 126 + sum(heights) + g * (len(cards) - 1) + MP
    def inner(t):
        out, y = [], 126
        for i, ((title, tag, desc, stack), ch) in enumerate(zip(cards, heights)):
            tw = 24 + len(tag) * 10
            out.append(f"""<g class="in" style="animation-delay:{i*0.15:.2f}s" transform="translate({MP} {y})">
<rect width="{cw}" height="{ch}" rx="14" fill="{t['tile']}" stroke="{t['line']}"/>
<text x="20" y="44" font-size="25" font-family="{SERIF}" fill="{t['ink']}">{esc(title)}</text>
<rect x="20" y="60" width="{tw}" height="30" rx="15" fill="{t['tint']}"/>
<text x="{20+tw/2}" y="81" text-anchor="middle" font-size="18" font-weight="600" fill="{t['accent']}">{esc(tag)}</text>
{''.join(f'<text x="20" y="{124+j*28}" font-size="21" fill="{t["muted"]}">{esc(l)}</text>' for j, l in enumerate(desc))}
<text x="20" y="{ch-18}" font-size="20" font-weight="600" fill="{t['ink']}">{esc(stack)}</text></g>""")
            y += ch + g
        return mheader(t, "Selected work", "Tap to open my full portfolio →") + "".join(out)
    panel("projects-m", H, inner, "", MW)


def experience_m():
    # The same journey, turned vertical: scribble at the top, stops going down, flower last.
    ys = [290, 440, 590]
    also = ["Also: Secretary, IEEE & Rotaract", "Meta PyTorch OpenEnv finalist",
            "Inceptrix judge · Riavo Avenue co-founder", "20+ events hosted"]
    H = 840
    x0 = MP + 26
    css = journey_loop_css(690, 3.1)
    def inner(t):
        pts = []
        for k in range(0, 121):
            tt = k / 120 * 3 * 2 * math.pi
            pts.append((x0 + 13 * math.cos(tt) - 13, 130 + 2.3 * tt - 11 * math.sin(tt)))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        prev = pts[-1]
        for y in ys:
            my = (prev[1] + y) / 2
            d += f" C{prev[0]+26:.1f} {my:.1f} {x0-26} {my:.1f} {x0} {y}"
            prev = (x0, y)
        out = [mheader(t, "Experience", "From messy workflows to working solutions"),
               f'<path class="draw" d="{d}" fill="none" stroke="{t["ink"]}" stroke-width="2.5" stroke-linecap="round"/>',
               f'<text x="{x0+30}" y="172" font-size="19" font-style="italic" font-family="{SERIF}" fill="{t["muted"]}">messy workflow</text>']
        n = len(STOPS)
        for k, ((_, _, date, role, org, _, _), y) in enumerate(zip(STOPS, ys)):
            delay = 0.6 + k * 0.6
            out.append(f'<g class="pop" style="animation-delay:{delay-0.2:.2f}s"><ellipse cx="{x0+20}" cy="{y-66}" rx="11" ry="5.5" transform="rotate(-35 {x0+20} {y-66})" fill="{t["leaf"]}"/></g>')
            if k == n - 1:
                petals = "".join(f'<ellipse cx="{x0}" cy="{y-16}" rx="9" ry="17" transform="rotate({a} {x0} {y})" fill="{t["petal"]}" stroke="{t["accent"]}" stroke-width="2"/>' for a in range(0, 360, 60))
                out.append(f'<g class="bloom"><g class="sway">{petals}<circle cx="{x0}" cy="{y}" r="8" fill="{t["accent"]}"/></g></g>')
            else:
                out.append(f'<g class="pop" style="animation-delay:{delay:.2f}s"><circle cx="{x0}" cy="{y}" r="10" fill="{t["card"]}" stroke="{t["accent"]}" stroke-width="3"/><circle cx="{x0}" cy="{y}" r="4" fill="{t["accent"]}"/></g>')
            tx = x0 + 44
            out.append(f'<g class="lab" style="animation-delay:{delay+0.15:.2f}s">'
                       f'<text x="{tx}" y="{y-32}" font-size="19" fill="{t["accent"]}">{esc(date)}</text>'
                       f'<text x="{tx}" y="{y+2}" font-size="23" font-family="{SERIF}" fill="{t["ink"]}">{esc(role)}</text>'
                       f'<text x="{tx}" y="{y+32}" font-size="20" fill="{t["muted"]}">{esc(org)}</text></g>')
        top = H - 40 - len(also) * 30
        out.append(f'<line x1="{MP}" x2="{MW-MP}" y1="{top-14}" y2="{top-14}" stroke="{t["line"]}"/>')
        for j, l in enumerate(also):
            out.append(f'<text x="{MP}" y="{top+22+j*30}" font-size="20" fill="{t["muted"]}">{esc(l)}</text>')
        return "".join(out)
    panel("experience-m", H, inner, css, MW)


def connect_m():
    H = 366
    css = """.pulse { transform-box: fill-box; transform-origin: center; animation: pulse 2.4s ease-in-out infinite; }
@keyframes pulse { 0%,100% { transform: scale(1) } 50% { transform: scale(1.03) } }"""
    def inner(t):
        return (mheader(t, "Let's connect", "Open to Business Analyst roles in Bengaluru") +
                f'<circle cx="{MP+44}" cy="190" r="44" fill="{t["accent"]}"/>'
                f'<text x="{MP+44}" y="202" text-anchor="middle" font-size="32" font-weight="700" fill="{t["on_accent"]}">SV</text>'
                f'<text x="{MP+106}" y="176" font-size="28" font-family="{SERIF}" fill="{t["ink"]}">Siddita Varma</text>'
                f'<text x="{MP+106}" y="206" font-size="20" fill="{t["muted"]}">Business Analyst</text>'
                f'<text x="{MP+106}" y="232" font-size="20" fill="{t["muted"]}">Software Analyst &amp; Developer</text>'
                f'<g class="pulse"><rect x="{MP}" y="270" width="{MW-2*MP}" height="64" rx="32" fill="{t["linkedin"]}"/>'
                f'<text x="{MW/2}" y="311" text-anchor="middle" font-size="24" font-weight="700" fill="#FFFFFF">Connect on LinkedIn →</text></g>')
    panel("connect-m", H, inner, css, MW)


def labs_m():
    H = 430
    def inner(t):
        x, y, out = MP, 222, []
        for n in LABS_TAGS:            # tags wrap onto a second row
            w = len(n) * 10 + 30
            if x + w > MW - MP:
                x, y = MP, y + 44
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="none" stroke="{t["muted"]}"/>'
                       f'<text x="{x+w/2}" y="{y+23}" text-anchor="middle" font-size="17" fill="{t["ink"]}">{esc(n)}</text>')
            x += w + 10
        return (mheader(t, "Siddita Labs", "I talk about AI and share free resources") +
                sparkle(MP + 236, 46, 12, t["accent"], 0) + sparkle(MP + 262, 68, 7, t["accent"], 1) +
                f'<text x="{MP}" y="160" font-size="24" font-family="{SERIF}" fill="{t["ink"]}">Digital products to help</text>'
                f'<text x="{MP}" y="194" font-size="24" font-family="{SERIF}" fill="{t["ink"]}">students learn AI for free.</text>'
                + "".join(out) +
                f'<g class="pulse"><rect x="{MP}" y="{H-104}" width="{MW-2*MP}" height="64" rx="32" fill="{t["accent"]}"/>'
                f'<text x="{MW/2}" y="{H-63}" text-anchor="middle" font-size="24" font-weight="700" fill="{t["on_accent"]}">Visit Siddita Labs →</text></g>')
    panel("labs-m", H, inner, LABS_CSS, MW)


if __name__ == "__main__":
    for old in os.listdir(OUT):
        if old.endswith(".svg"):
            os.remove(os.path.join(OUT, old))
    hero(); impact(); quote(); projects(); experience(); connect(); labs()
    hero_m(); impact_m(); quote_m(); projects_m(); experience_m(); connect_m(); labs_m()
