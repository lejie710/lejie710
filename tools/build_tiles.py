"""Draw the tiles shown on the profile page.

Edit HERO and PROJECTS below, then run:  python tools/build_tiles.py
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
    "place": "PENANG, MALAYSIA",
    "name": "Le Jie Tan",
    "line1": "Validation engineer by day.",
    "line2": "I build software in my own time.",
    "facts": ["5 projects", "4 live pages", "Python and TypeScript"],
}

SECTION = {"title": "Selected work", "note": "click a card to open it"}

# tag colour: (on dark, on light)
PROJECTS = [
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
        "chips": ["Python", "pytest", "Selenium"],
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
        "bg0": "#0b1020", "bg1": "#0d1117", "border": "#263043",
        "ink": "#f2f5fa", "soft": "#aab4c5", "faint": "#7a8597",
        "accent": "#f5b04a", "chip": "#161c2b", "chip_border": "#2c3650",
        "line": "#2a344a",
    },
    "light": {
        "bg0": "#fbfaf7", "bg1": "#f1f3f7", "border": "#d5dae3",
        "ink": "#141c2e", "soft": "#4c586b", "faint": "#6b7689",
        "accent": "#b86e00", "chip": "#ffffff", "chip_border": "#d5dae3",
        "line": "#d5dae3",
    },
}


def svg(width, height, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">\n'
        f"{body}\n</svg>\n"
    )


def sky(theme):
    """The right side of the hero: a sun on the horizon by day, a moon after dark."""
    t = THEMES[theme]
    horizon = f'<line x1="700" y1="300" x2="1130" y2="300" stroke="{t["line"]}" stroke-width="2"/>'
    if theme == "light":
        return f"""
  <defs>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#f5b04a" stop-opacity="0.45"/><stop offset="1" stop-color="#f5b04a" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="above"><rect x="640" y="40" width="540" height="260"/></clipPath>
  </defs>
  <g clip-path="url(#above)">
    <circle cx="915" cy="300" r="210" fill="url(#glow)"/>
    <circle cx="915" cy="300" r="86" fill="#f5b04a"/>
  </g>
  {horizon}
  <text x="915" y="342" text-anchor="middle" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{t["faint"]}">BY DAY</text>"""
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dfe6f5" fill-opacity="{o}"/>'
        for x, y, r, o in [
            (735, 95, 1.6, 0.7), (790, 180, 1.2, 0.5), (835, 70, 1.3, 0.6), (880, 235, 1.1, 0.45),
            (1010, 85, 1.5, 0.65), (1055, 200, 1.2, 0.5), (1100, 130, 1.7, 0.7), (1125, 250, 1.1, 0.4),
            (960, 60, 1.0, 0.45), (760, 255, 1.0, 0.4),
        ]
    )
    return f"""
  <defs>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#9db4ff" stop-opacity="0.22"/><stop offset="1" stop-color="#9db4ff" stop-opacity="0"/>
    </radialGradient>
    <mask id="crescent">
      <rect x="640" y="40" width="540" height="300" fill="#fff"/>
      <circle cx="948" cy="150" r="62" fill="#000"/>
    </mask>
  </defs>
  <circle cx="915" cy="165" r="170" fill="url(#glow)"/>
  {stars}
  <circle cx="915" cy="165" r="70" fill="#e4e9f5" mask="url(#crescent)"/>
  {horizon}
  <text x="915" y="342" text-anchor="middle" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{t["faint"]}">IN MY OWN TIME</text>"""


def hero(theme):
    t = THEMES[theme]
    h = HERO
    facts = ""
    x = 64
    for i, fact in enumerate(h["facts"]):
        if i:
            facts += f'<circle cx="{x}" cy="335" r="2.5" fill="{t["faint"]}"/>'
            x += 20
        facts += f'<text x="{x}" y="341" font-family="{MONO}" font-size="17" fill="{t["soft"]}">{escape(fact)}</text>'
        x += int(len(fact) * 10.3) + 20
    body = f"""  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.5" y2="1">
      <stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="418" rx="22" fill="url(#bg)" stroke="{t["border"]}" stroke-width="2"/>
  <text x="64" y="92" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{t["faint"]}">{escape(h["place"])}</text>
  <text x="60" y="178" font-family="{SANS}" font-size="78" font-weight="700" letter-spacing="-1.5" fill="{t["ink"]}">{escape(h["name"])}</text>
  <text x="64" y="232" font-family="{SANS}" font-size="30" fill="{t["soft"]}">{escape(h["line1"])}</text>
  <text x="64" y="274" font-family="{SANS}" font-size="30" font-weight="600" fill="{t["accent"]}">{escape(h["line2"])}</text>
  <line x1="64" y1="304" x2="560" y2="304" stroke="{t["line"]}" stroke-width="2"/>
  {facts}{sky(theme)}"""
    label = f'{h["name"]}. {h["line1"]} {h["line2"]} {h["place"].title()}. ' + ", ".join(h["facts"]) + "."
    return svg(1200, 420, label, body)


def section(theme):
    t = THEMES[theme]
    body = f"""  <text x="4" y="58" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-0.5" fill="{t["ink"]}">{escape(SECTION["title"])}</text>
  <text x="1196" y="56" text-anchor="end" font-family="{MONO}" font-size="16" fill="{t["faint"]}">{escape(SECTION["note"])}</text>
  <line x1="4" y1="82" x2="1196" y2="82" stroke="{t["line"]}" stroke-width="2"/>
  <line x1="4" y1="82" x2="96" y2="82" stroke="{t["accent"]}" stroke-width="4"/>"""
    return svg(1200, 96, f'{SECTION["title"]}: {SECTION["note"]}', body)


def card(project, theme):
    t = THEMES[theme]
    colour = project["colour"][0 if theme == "dark" else 1]
    data = base64.b64encode((PICTURES / project["picture"]).read_bytes()).decode("ascii")
    lines = textwrap.wrap(project["text"], 62)
    if len(lines) > 3:
        raise SystemExit(f'{project["slug"]}: the text needs {len(lines)} lines, 3 fit')
    text = "".join(
        f'<text x="26" y="{392 + 25 * i}" font-family="{SANS}" font-size="17" fill="{t["soft"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    chips, x = "", 26
    for chip in project["chips"]:
        w = int(len(chip) * 7.9) + 24
        chips += (
            f'<rect x="{x}" y="478" width="{w}" height="28" rx="7" fill="{t["chip"]}" stroke="{t["chip_border"]}"/>'
            f'<text x="{x + 12}" y="497" font-family="{MONO}" font-size="13" fill="{t["soft"]}">{escape(chip)}</text>'
        )
        x += w + 8
    body = f"""  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/>
    </linearGradient>
    <clipPath id="pic"><rect x="14" y="14" width="532" height="266" rx="12"/></clipPath>
  </defs>
  <rect x="1" y="1" width="558" height="528" rx="20" fill="url(#bg)" stroke="{t["border"]}" stroke-width="2"/>
  <image x="14" y="14" width="532" height="266" clip-path="url(#pic)" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{data}"/>
  <rect x="14" y="14" width="532" height="266" rx="12" fill="none" stroke="{t["border"]}"/>
  <circle cx="31" cy="315" r="4" fill="{colour}"/>
  <text x="44" y="320" font-family="{MONO}" font-size="13" letter-spacing="2.5" fill="{colour}">{escape(project["tag"])}</text>
  <rect x="500" y="298" width="34" height="34" rx="9" fill="{t["chip"]}" stroke="{t["chip_border"]}"/>
  <path d="M511 321 L523 309 M514 309 H523 V318" fill="none" stroke="{t["ink"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="26" y="360" font-family="{SANS}" font-size="28" font-weight="700" letter-spacing="-0.3" fill="{t["ink"]}">{escape(project["name"])}</text>
  {text}
  {chips}"""
    label = f'{project["name"]}: {project["text"]} Built with {", ".join(project["chips"])}.'
    return svg(560, 530, label, body)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (OUT / f"hero-{theme}.svg").write_text(hero(theme), encoding="utf-8", newline="\n")
        (OUT / f"section-{theme}.svg").write_text(section(theme), encoding="utf-8", newline="\n")
        for project in PROJECTS:
            (OUT / f'{project["slug"]}-{theme}.svg').write_text(card(project, theme), encoding="utf-8", newline="\n")
    for path in sorted(OUT.glob("*.svg")):
        print(f"{path.name:36} {path.stat().st_size // 1024:4} KB")


if __name__ == "__main__":
    main()
