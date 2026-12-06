# Maintaining this page

The profile page is `README.md` at the repository root. Every picture on it is an SVG tile in `assets/tiles/`, drawn by `tools/build_tiles.py`. Never edit a tile by hand: change the data at the top of the script and run it again.

## How it fits together

| Piece | What it is |
|---|---|
| `tools/build_tiles.py` | All the content (`HERO`, `CODE`, `TERMINAL`, `SECTIONS`, `TOOLBOX`, `PROJECTS`) and the drawing code. Python standard library only |
| `assets/pictures/*.jpg` | One 880 x 440 JPEG per project. The script embeds it inside the card, so the tile needs no other file |
| `assets/tiles/*.svg` | Output. Each tile exists twice, `-light` and `-dark` |
| `README.md` | Places the tiles. Each one is a `<picture>` that serves the dark file to visitors on a dark theme |
| `tools/check_tiles.py` | Checks the result. Run it before every commit |

## After any change

```
python tools/build_tiles.py
python tools/check_tiles.py
```

The check must end with `OK`.

## Add a project

1. Save a 880 x 440 JPEG as `assets/pictures/<slug>.jpg`.
2. Add an entry to `PROJECTS` in `build_tiles.py`. The order there does not matter; the order on the page is set in `README.md`.
3. Add anything the project uses that is not yet in `TOOLBOX`.
4. Run the build. It lists every tile it wrote; the two new ones are `<slug>-light.svg` and `<slug>-dark.svg`.
5. In `README.md`, add one card (copy an existing `<a>…</a>` line) and one link in the `Code:` row. Cards sit two per `<p>`, each `width="49%"`.
6. Copy the tile's `aria-label` into the card's `alt`. The check tells you the exact text when they differ.
7. Run the check.

To remove a project, reverse the steps and delete its picture and both tiles.

## Rules that keep the page working

- **Alt text equals the tile label.** A screen reader gets the alt, not the SVG. When you change `HERO_LABEL`, a section title, a toolbox row or a card text, rebuild and copy the new label into `README.md`.
- **Nothing external.** No web fonts, no linked images, no badge or stats services. GitHub strips or proxies them, and a service that goes offline leaves a broken picture. Tiles use system fonts and embedded pictures only.
- **Both themes.** A new colour goes into both `dark` and `light` in `THEMES`. Look at both before committing.
- **Numbers on a card come from that project's own README.** When the project's number changes, change the card.
- **An odd number of cards** leaves one card alone in the last `<p>`; that is fine, keep `width="49%"`.

## Looking at it before it is live

Open a tile from `assets/tiles/` in a browser: each SVG is complete by itself, so what you see is what GitHub will show. After a merge, GitHub can keep showing the old tile for a few minutes; a hard refresh (Ctrl+Shift+R) or a private window shows the new one.

## What is not in this repository

These are set in the browser on github.com and no commit changes them: display name, bio, location, profile picture, the six pinned repositories and their order, and each repository's About box (description, website, topics).

## Changes

Work on a branch named `<type>/<short-description>`, such as `feat/add-project-card`, and merge it into `main` with a pull request. Commit subjects follow Conventional Commits.
