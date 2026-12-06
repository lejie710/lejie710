"""Draw the tiles shown on the profile page.

Edit HERO, HERO_LABEL, CODE, TERMINAL, SECTIONS, TOOLBOX and PROJECTS below, then run:
    python tools/build_tiles.py
It writes assets/tiles/*.svg, one light and one dark version of each tile.
A project picture is a 880 x 440 JPEG in assets/pictures/.
Standard library only. Nothing is fetched and nothing runs on a schedule.
"""

import base64
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
PICTURES = ROOT / "assets" / "pictures"
OUT = ROOT / "assets" / "tiles"

HERO = {
    "pill": "PENANG, MALAYSIA",
    "name": "Tan Le Jie",
    "facts": ["6 projects", "5 live pages"],
}

# The window in the hero. Each line is a list of (text, colour key).
CODE = [
    [("class ", "kw"), ("LeJie", "fn"), (":", "op")],
    [("    day_job  ", "id"), ("= ", "op"), ('"validation engineer"', "str")],
    [("    based_in ", "id"), ("= ", "op"), ('"Penang, Malaysia"', "str")],
    [("    degree   ", "id"), ("= ", "op"), ('"Information Systems (Hons)"', "str")],
    [("    grade    ", "id"), ("= ", "op"), ('"Distinction"', "str")],
    [("    school   ", "id"), ("= ", "op"), ('"UTAR"', "str")],
    [("    speaks   ", "id"), ("= ", "op"), ('["zh", "en", "ms"]', "str")],
    [],
    [("    def ", "kw"), ("say_hi", "fn"), ("(self):", "op")],
    [("        return ", "kw"), ('"Thanks for dropping by"', "str")],
]
# What a screen reader hears for the hero; keep it in step with HERO and CODE.
HERO_LABEL = ("Tan Le Jie. Penang, Malaysia. 6 projects, 5 live pages. A code window describes him as a short Python class: "
              "validation engineer by day, based in Penang, degree in Information Systems with Distinction at UTAR, "
              "speaks Chinese, English and Malay. It ends: Thanks for dropping by.")
TERMINAL = [
    [(">>> ", "ok"), ("LeJie().say_hi()", "id")],
    [("'Thanks for dropping by'", "str")],
    [(">>> ", "ok")],
]

SECTIONS = {
    "work": {"number": "01", "title": "Selected work", "note": "click a card to open it"},
    "toolbox": {"number": "02", "title": "Toolbox", "note": "what the projects are built with"},
}

# One row per group. Each item is (name, dot colour).
TOOLBOX = [
    ("Languages", [("Python", "#3572a5"), ("TypeScript", "#3178c6"), ("JavaScript", "#e3b341"), ("SQL", "#8b949e")]),
    ("Front-end", [("React", "#58c4dc"), ("React Native", "#58c4dc"), ("Expo", "#8b949e"), ("Vite", "#a855f7"),
                   ("three.js", "#8b949e"), ("HTML & CSS", "#e34c26")]),
    ("Back-end", [("FastAPI", "#059669"), ("Flask", "#8b949e"), ("REST APIs", "#38bdf8")]),
    ("Data and ML", [("SQLite", "#0f80cc"), ("Firebase", "#f59e0b"), ("pandas", "#6366f1"), ("Prophet", "#3b82f6"),
                   ("Transformers.js", "#f5b04a")]),
    ("Testing", [("pytest", "#0a9edc"), ("Playwright", "#2ead33"), ("Selenium", "#43b02a"), ("Vitest", "#a3be3c"),
                 ("Locust", "#16a34a")]),
    ("Tools", [("Git", "#f05133"), ("GitHub Actions", "#2f81f7"), ("GitHub Pages", "#8b949e"), ("Docker", "#2496ed"),
               ("ESLint", "#4b32c3"), ("Prettier", "#c596c7")]),
]

# tag colour: (on dark, on light)
PROJECTS = [
    {
        "slug": "constellation",
        "picture": "constellation.jpg",
        "tag": "LIVE MAP",
        "colour": ("#f5c451", "#8f6400"),
        "name": "Constellation",
        "text": "What is over Penang right now? Your browser works out where "
                "29,401 objects in Earth orbit are this second, and whose they are.",
        "chips": ["TypeScript", "three.js", "Python"],
    },
    {
        "slug": "nox",
        "picture": "nox.jpg",
        "tag": "EXPLAINER",
        "colour": ("#9db4ff", "#3a55c4"),
        "name": "Nox",
        "text": "How a PC sleeps and wakes: one laptop through one night, "
                "then six chapters. Every statement traces to one of 67 public sources.",
        "chips": ["TypeScript", "React", "Vitest"],
    },
    {
        "slug": "lux",
        "picture": "lux.jpg",
        "tag": "EXPLAINER",
        "colour": ("#f5b04a", "#a86400"),
        "name": "Lux",
        "text": "One UEFI boot recorded in a virtual machine, from reset to the "
                "handoff, then experiments that each change one thing.",
        "chips": ["Python", "TypeScript", "React"],
    },
    {
        "slug": "ticket-drop",
        "picture": "ticket-drop.jpg",
        "tag": "WEB APP",
        "colour": ("#ff7aa5", "#c2255c"),
        "name": "Ticket Drop",
        "text": "A concert ticket sale built to be tested. 50 parallel requests "
                "for one seat: 1 hold, 49 refused. 197 automated tests.",
        "chips": ["Python", "FastAPI", "SQLite", "Playwright"],
    },
    {
        "slug": "object-lens",
        "picture": "object-lens.jpg",
        "tag": "WEB APP",
        "colour": ("#6ea8ff", "#1f5fd6"),
        "name": "Object Lens",
        "text": "Object detection that runs in your browser, with a 116-test "
                "suite for stale results, slow downloads and broken model output.",
        "chips": ["JavaScript", "Transformers.js", "pytest", "Selenium"],
    },
    {
        "slug": "my-money-management",
        "picture": "my-money-management.jpg",
        "tag": "MOBILE APP",
        "colour": ("#5fd3a0", "#17805a"),
        "name": "My Money Management",
        "text": "A personal finance app for Android from my 2024 final-year "
                "project, reworked in 2026: expenses, budgets and forecasts.",
        "chips": ["React Native", "Expo", "TypeScript"],
    },
]

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'Cascadia Mono', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": {
        "bg0": "#161b22", "bg1": "#0d1117", "border": "#30363d", "grid": "#ffffff", "grid_o": "0.04",
        "ink": "#f0f6fc", "mid": "#c9d1d9", "soft": "#8b949e",
        "acc": "#7dd3fc", "glow0": "#3b82f6", "glow1": "#14b8a6", "glow_o": "0.20",
        "chip": "#21262d",
        "win": "#010409", "bar": "#161b22",
        "kw": "#ff7b72", "fn": "#d2a8ff", "id": "#e6edf3", "str": "#a5d6ff", "op": "#8b949e",
        "ok": "#3fb950", "gutter": "#484f58",
    },
    "light": {
        "bg0": "#ffffff", "bg1": "#f6f8fa", "border": "#d0d7de", "grid": "#1f2328", "grid_o": "0.05",
        "ink": "#1f2328", "mid": "#424a53", "soft": "#59636e",
        "acc": "#0969da", "glow0": "#3b82f6", "glow1": "#14b8a6", "glow_o": "0.12",
        "chip": "#f6f8fa",
        "win": "#ffffff", "bar": "#f6f8fa",
        "kw": "#cf222e", "fn": "#8250df", "id": "#1f2328", "str": "#0a3069", "op": "#59636e",
        "ok": "#1a7f37", "gutter": "#6e7781",
    },
}


def svg(width, height, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">\n'
        f"{body}\n</svg>\n"
    )


def panel(t, w, h, glows=()):
    """The shared tile background: soft gradient, a faint grid, coloured glows, a hairline border."""
    glow_defs = "".join(
        f'<radialGradient id="glow{i}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{c}" stop-opacity="{t["glow_o"]}"/>'
        f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
        for i, (c, _, _, _) in enumerate(glows)
    )
    glow_marks = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#glow{i})"/>' for i, (_, x, y, r) in enumerate(glows))
    return f"""  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{t["grid"]}" stroke-opacity="{t["grid_o"]}"/></pattern>
    <radialGradient id="fade" cx="0.75" cy="0.35" r="0.75"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
    <mask id="gridmask"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
    <clipPath id="tile"><rect width="{w}" height="{h}" rx="20"/></clipPath>
    {glow_defs}
  </defs>
  <g clip-path="url(#tile)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gridmask)"/>
    {glow_marks}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="19.5" fill="none" stroke="{t["border"]}"/>"""


def code_lines(lines, x, y, step, size, t):
    out = ""
    for i, parts in enumerate(lines):
        if not parts:
            continue
        spans = "".join(f'<tspan fill="{t[key]}">{escape(text)}</tspan>' for text, key in parts)
        out += f'<text x="{x}" y="{y + i * step}" font-family="{MONO}" font-size="{size}" xml:space="preserve">{spans}</text>'
    return out


def window(t):
    """An editor window with the class in it and a Python prompt underneath."""
    x, y, w, h = 596, 40, 556, 420
    numbers = "".join(
        f'<text x="{x + 34}" y="{y + 74 + i * 23}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["gutter"]}">{i + 1}</text>'
        for i in range(len(CODE))
    )
    split = y + 74 + len(CODE) * 23 - 2
    return f"""  <defs><clipPath id="win"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath></defs>
  <g clip-path="url(#win)">
    <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{t["win"]}"/>
    <rect x="{x}" y="{y}" width="{w}" height="42" fill="{t["bar"]}"/>
    <rect x="{x + 84}" y="{y + 8}" width="110" height="34" rx="8" fill="{t["win"]}"/>
    <rect x="{x}" y="{split}" width="{w}" height="{y + h - split}" fill="{t["bar"]}" opacity="0.55"/>
  </g>
  <rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="13.5" fill="none" stroke="{t["border"]}"/>
  <rect x="{x}" y="{y + 42}" width="{w}" height="1" fill="{t["border"]}"/>
  <rect x="{x}" y="{split}" width="{w}" height="1" fill="{t["border"]}"/>
  <circle cx="{x + 22}" cy="{y + 21}" r="5.5" fill="#ff5f57"/><circle cx="{x + 40}" cy="{y + 21}" r="5.5" fill="#febc2e"/><circle cx="{x + 58}" cy="{y + 21}" r="5.5" fill="#28c840"/>
  <text x="{x + 100}" y="{y + 30}" font-family="{MONO}" font-size="13" fill="{t["mid"]}">lejie.py</text>
  {numbers}
  {code_lines(CODE, x + 52, y + 74, 23, 14, t)}
  <text x="{x + 20}" y="{split + 24}" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{t["soft"]}">PYTHON</text>
  {code_lines(TERMINAL, x + 20, split + 48, 23, 14, t)}
  <rect x="{x + 20 + 4 * 0.603 * 14:.1f}" y="{split + 48 + 2 * 23 - 13}" width="8" height="16" fill="{t["ok"]}">
    <animate attributeName="opacity" values="1;1;0;0" dur="1.2s" repeatCount="indefinite"/>
  </rect>"""


def hero(theme):
    t = THEMES[theme]
    h = HERO
    pill_w = int(len(h["pill"]) * 9.1) + 52
    facts, x = "", 64
    for fact in h["facts"]:
        w = int(len(fact) * 9.1) + 30
        facts += (f'<rect x="{x}" y="332" width="{w}" height="34" rx="9" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                  f'<text x="{x + 15}" y="354" font-family="{MONO}" font-size="15" fill="{t["mid"]}">{escape(fact)}</text>')
        x += w + 10
    body = f"""{panel(t, 1200, 500, [(t["glow0"], 900, 230, 420), (t["glow1"], 40, 540, 260)])}
  <rect x="64" y="146" width="{pill_w}" height="34" rx="17" fill="{t["ok"]}" fill-opacity="0.1" stroke="{t["ok"]}" stroke-opacity="0.4"/>
  <circle cx="85" cy="163" r="4.5" fill="{t["ok"]}"/>
  <circle cx="85" cy="163" r="4.5" fill="none" stroke="{t["ok"]}" stroke-width="2">
    <animate attributeName="r" values="4.5;11" dur="1.8s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.7;0" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="100" y="168" font-family="{MONO}" font-size="13" font-weight="600" letter-spacing="1.2" fill="{t["ok"]}">{escape(h["pill"])}</text>
  <text x="60" y="268" font-family="{SANS}" font-size="76" font-weight="800" letter-spacing="-2.4" fill="{t["ink"]}">{escape(h["name"])}</text>
  <rect x="64" y="306" width="440" height="1" fill="{t["border"]}"/>
  {facts}
{window(t)}"""
    return svg(1200, 500, HERO_LABEL, body)


def section(key, theme):
    t = THEMES[theme]
    s = SECTIONS[key]
    body = f"""  <text x="2" y="58" font-family="{MONO}" font-size="16" font-weight="600" letter-spacing="1" fill="{t["acc"]}">{escape(s["number"])}</text>
  <text x="40" y="60" font-family="{SANS}" font-size="36" font-weight="800" letter-spacing="-0.9" fill="{t["ink"]}">{escape(s["title"])}</text>
  <text x="1198" y="58" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t["soft"]}">{escape(s["note"])}</text>
  <rect x="0" y="82" width="1200" height="1" fill="{t["border"]}"/>
  <rect x="0" y="81" width="72" height="3" rx="1.5" fill="{t["acc"]}"/>"""
    return svg(1200, 100, f'{s["number"]}. {s["title"]}: {s["note"]}', body)


def toolbox(theme):
    """One row per group: a small label, then chips with a coloured dot."""
    t = THEMES[theme]
    row, top = 56, 22
    height = top * 2 + row * len(TOOLBOX)
    body = panel(t, 1200, height)
    for i, (title, items) in enumerate(TOOLBOX):
        y = top + i * row
        if i:
            body += f'\n  <rect x="36" y="{y}" width="1128" height="1" fill="{t["border"]}"/>'
        body += (f'\n  <text x="40" y="{y + 33}" font-family="{MONO}" font-size="13" font-weight="600" '
                 f'letter-spacing="2" fill="{t["soft"]}">{escape(title.upper().replace(" AND ", " & "))}</text>')
        x = 200
        for name, dot in items:
            w = int(len(name) * 8.6) + 46
            body += (f'\n  <rect x="{x}" y="{y + 11}" width="{w}" height="34" rx="9" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                     f'<rect x="{x + 14}" y="{y + 24}" width="8" height="8" rx="2" fill="{dot}"/>'
                     f'<text x="{x + 30}" y="{y + 33.5}" font-family="{SANS}" font-size="15" fill="{t["ink"]}">{escape(name)}</text>')
            x += w + 10
    label = "Toolbox. " + " ".join(f'{title}: {", ".join(n for n, _ in items)}.' for title, items in TOOLBOX)
    return svg(1200, height, label, body)


def card(project, theme):
    t = THEMES[theme]
    colour = project["colour"][0 if theme == "dark" else 1]
    data = base64.b64encode((PICTURES / project["picture"]).read_bytes()).decode("ascii")
    lines = textwrap.wrap(project["text"], 58)
    if len(lines) > 3:
        raise SystemExit(f'{project["slug"]}: the text needs {len(lines)} lines, 3 fit')
    text = "".join(
        f'<text x="30" y="{402 + 26 * i}" font-family="{SANS}" font-size="18" fill="{t["soft"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    chips, x = "", 30
    for chip in project["chips"]:
        w = int(len(chip) * 7.9) + 22
        chips += (
            f'<rect x="{x}" y="492" width="{w}" height="28" rx="7" fill="{t["chip"]}" stroke="{t["border"]}"/>'
            f'<text x="{x + 11}" y="510.5" font-family="{MONO}" font-size="13" fill="{t["mid"]}">{escape(chip)}</text>'
        )
        x += w + 8
    body = f"""{panel(t, 560, 544, [(colour, 520, 584, 240)])}
  <defs><clipPath id="pic"><rect x="14" y="14" width="532" height="266" rx="12"/></clipPath></defs>
  <image x="14" y="14" width="532" height="266" clip-path="url(#pic)" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{data}"/>
  <rect x="14.5" y="14.5" width="531" height="265" rx="11.5" fill="none" stroke="{t["border"]}"/>
  <circle cx="34" cy="318" r="4" fill="{colour}"/>
  <text x="46" y="323" font-family="{MONO}" font-size="13" font-weight="600" letter-spacing="1.4" fill="{colour}">{escape(project["tag"])}</text>
  <rect x="496" y="300" width="36" height="36" rx="10" fill="{t["chip"]}" stroke="{t["border"]}"/>
  <path d="M508 324 L520 312 M511 312 H520 V321" fill="none" stroke="{t["ink"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="28" y="368" font-family="{SANS}" font-size="31" font-weight="800" letter-spacing="-0.8" fill="{t["ink"]}">{escape(project["name"])}</text>
  {text}
  {chips}"""
    label = f'{project["name"]}: {project["text"]} Built with {", ".join(project["chips"])}.'
    return svg(560, 544, label, body)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (OUT / f"hero-{theme}.svg").write_text(hero(theme), encoding="utf-8", newline="\n")
        for key in SECTIONS:
            (OUT / f"section-{key}-{theme}.svg").write_text(section(key, theme), encoding="utf-8", newline="\n")
        (OUT / f"toolbox-{theme}.svg").write_text(toolbox(theme), encoding="utf-8", newline="\n")
        for project in PROJECTS:
            (OUT / f'{project["slug"]}-{theme}.svg').write_text(card(project, theme), encoding="utf-8", newline="\n")
    for path in sorted(OUT.glob("*.svg")):
        print(f"{path.name:36} {path.stat().st_size // 1024:4} KB")


if __name__ == "__main__":
    main()
