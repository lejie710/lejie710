"""Check the profile page after a change. Run from the repository root:

    python tools/check_tiles.py

It fails (exit code 1) when a tile is not valid XML, when README.md points at a
file that does not exist, when a tile or picture is no longer used, or when an
image's alt text differs from the label inside its tile. Standard library only.
"""
import html
import re
import sys
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
readme = (ROOT / "README.md").read_text(encoding="utf-8")
script = (ROOT / "tools" / "build_tiles.py").read_text(encoding="utf-8")
problems = []

labels = {}
for tile in sorted((ROOT / "assets" / "tiles").glob("*.svg")):
    name = "assets/tiles/" + tile.name
    try:
        labels[name] = xml.dom.minidom.parse(str(tile)).documentElement.getAttribute("aria-label")
    except Exception as error:
        problems.append(f"{name} is not valid XML: {error}")

refs = set(re.findall(r"assets/[\w/.-]+", readme))
for ref in sorted(refs):
    if not (ROOT / ref).exists():
        problems.append(f"README.md points at {ref}, which does not exist")
for name in labels:
    if name not in refs:
        problems.append(f"{name} is not used in README.md")
for picture in sorted((ROOT / "assets" / "pictures").glob("*")):
    if picture.name not in script:
        problems.append(f"assets/pictures/{picture.name} is not used in build_tiles.py")

for src, alt in re.findall(r'<img src="(assets/tiles/[\w.-]+)" alt="([^"]*)"', readme):
    if src in labels and html.unescape(alt) != labels[src]:
        problems.append(f"alt text differs from the tile label for {src}\n    alt  : {html.unescape(alt)}\n    label: {labels[src]}")

cards = readme.count('width="49%"')
print(f"{len(labels)} tiles, {len(refs)} files referenced, {cards} cards")
for problem in problems:
    print("PROBLEM:", problem)
print("OK" if not problems else f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
