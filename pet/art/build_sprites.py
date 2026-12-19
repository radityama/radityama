#!/usr/bin/env python3
"""Draw the orange tabby cat sprites and geometry used by pet/pet.py.

Development-time only: pet.py and the GitHub Action need just the committed PNGs
and geometry.json. Run `python3 pet/art/build_sprites.py` after changing a grid.
"""
import json, os
from PIL import Image, ImageDraw

ART = os.path.dirname(os.path.abspath(__file__))
CELL = 12

PALETTE = {
    "K": (10, 27, 85, 255),       # outline navy, same as the banner ink
    "O": (242, 138, 46, 255),     # orange tabby fur
    "D": (199, 92, 14, 255),      # dark orange stripes
    "C": (255, 226, 184, 255),    # cream muzzle, chest and paws
    "P": (246, 169, 160, 255),    # pink nose, inner ear and tongue
    "G": (159, 211, 86, 255),     # green iris
    "E": (84, 134, 48, 255),      # dark green pupil
    "W": (246, 251, 255, 255),    # eye highlight and lens white
    "L": (176, 218, 252, 255),    # light blue lens tint
    "H": (168, 65, 75, 255),      # open mouth interior
}

GEOMETRY = {
    "pix": 6,
    "stand_h": 192,
    "cat": [234, 240],
    "tail": [0, 108, 72, 90],
    "tail_root": [60, 66],
    "ear-l": [60, 0, 36, 36],
    "ear-l-base": [78, 30],
    "ear-r": [144, 0, 36, 36],
    "ear-r-base": [162, 30],
    "paw": [120, 156, 42, 36],
    "paw-base": [141, 156],
    "glasses": [48, 18, 138, 48],
    "lenses": [72, 24, 90, 36],
    "eyes": [78, 30, 78, 24],
    "talk": [90, 102, 48, 24],
    "happy": [78, 36, 78, 12],
    "blink": [78, 36, 78, 12],
    "mouth": [114, 111],
    "top": [111, 0],
}


class Grid:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.cells = [[" "] * w for _ in range(h)]

    def put(self, r, c, ch):
        if 0 <= r < self.h and 0 <= c < self.w:
            self.cells[r][c] = ch

    def paint(self, r, c0, c1, ch):
        for c in range(c0, c1 + 1):
            self.put(r, c, ch)

    def outline(self, ch="K"):
        inside = {(r, c) for r in range(self.h) for c in range(self.w) if self.cells[r][c] != " "}
        edge = set()
        for r, c in inside:
            if any((r + dr, c + dc) not in inside for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                edge.add((r, c))
        for r, c in edge:
            self.cells[r][c] = ch


def draw_cat():
    g = Grid(39, 40)
    spans = [(3, 15, 24), (4, 13, 26), (5, 12, 27), (6, 11, 28), (7, 10, 29), (8, 9, 30)]
    spans += [(r, 8, 31) for r in range(9, 21)]
    spans += [(21, 9, 30)]
    spans += [(r, 10, 29) for r in range(22, 31)]
    spans += [(31, 11, 28)]
    for r, a, b in spans:
        g.paint(r, a, b, "O")

    # cream face mask and chest bib
    for r, a, b in [(8, 14, 25), (9, 13, 26), (10, 13, 26), (11, 12, 27)]:
        g.paint(r, a, b, "C")
    for r in range(12, 20):
        g.paint(r, 12, 27, "C")
    g.paint(20, 13, 26, "C")
    g.paint(21, 14, 25, "C")
    g.paint(22, 15, 24, "C")
    for r in range(23, 31):
        g.paint(r, 14, 25, "C")

    # forehead M, cheek and flank stripes
    for r, a, b in [(4, 16, 17), (4, 22, 23), (5, 15, 16), (5, 19, 20), (5, 23, 24),
                    (6, 14, 15), (6, 24, 25)]:
        g.paint(r, a, b, "D")
    for r, a, b in [(11, 10, 11), (11, 28, 29), (12, 9, 10), (12, 29, 30),
                    (13, 9, 10), (13, 29, 30), (14, 10, 11), (14, 28, 29)]:
        g.paint(r, a, b, "D")
    for r, a, b in [(23, 11, 12), (23, 27, 28), (25, 12, 13), (25, 26, 27),
                    (27, 11, 12), (27, 27, 28), (29, 12, 13), (29, 26, 27)]:
        g.paint(r, a, b, "D")

    # pink nose, philtrum and closed smile
    g.paint(14, 18, 21, "P")
    g.paint(15, 19, 20, "P")
    g.paint(16, 19, 20, "K")
    g.paint(17, 18, 21, "K")
    g.paint(18, 17, 17, "K")
    g.paint(18, 22, 22, "K")

    # stationary left front leg and paw
    for r in range(26, 29):
        g.put(r, 14, "K")
        g.put(r, 18, "K")
    for r in (29, 30):
        g.put(r, 13, "K")
        g.put(r, 19, "K")
    g.put(30, 15, "K")
    g.put(30, 17, "K")

    g.outline("K")
    return ["".join(row) for row in g.cells]


def draw_tail():
    g = Grid(12, 15)
    spans = [(0, 4, 6), (1, 3, 7), (2, 2, 7), (3, 1, 6), (4, 1, 6), (5, 1, 5),
             (6, 0, 4), (7, 0, 4), (8, 0, 4), (9, 0, 5), (10, 1, 7),
             (11, 3, 9), (12, 5, 10), (13, 6, 10), (14, 7, 10)]
    for r, a, b in spans:
        g.paint(r, a, b, "O")
    for r in (0, 1):
        for c in range(12):
            if g.cells[r][c] == "O":
                g.cells[r][c] = "C"
    for r in (5, 6, 10, 11):
        for c in range(12):
            if g.cells[r][c] == "O":
                g.cells[r][c] = "D"
    g.outline("K")
    return ["".join(row) for row in g.cells]


def draw_ear():
    g = Grid(6, 6)
    spans = [(0, 2, 3), (1, 1, 4), (2, 1, 5), (3, 0, 5), (4, 0, 5), (5, 0, 5)]
    for r, a, b in spans:
        g.paint(r, a, b, "O")
    for r in (2, 3, 4):
        g.paint(r, 2, 3, "P")
    g.outline("K")
    return ["".join(row) for row in g.cells]


def draw_paw():
    g = Grid(7, 6)
    for r in range(4):
        g.paint(r, 1, 5, "C")
    g.paint(4, 0, 6, "C")
    g.paint(5, 0, 6, "C")
    # navy sides and toe splits; the bottom edge is hidden by the ground clip
    for r in range(4):
        g.put(r, 1, "K")
        g.put(r, 5, "K")
    g.put(4, 0, "K")
    g.put(4, 2, "K")
    g.put(4, 4, "K")
    g.put(4, 6, "K")
    g.paint(5, 0, 6, "K")
    return ["".join(row) for row in g.cells]


def overlay_grid(rows, width, height):
    assert len(rows) == height, (len(rows), height)
    for row in rows:
        assert len(row) == width, (len(row), width, row)
    return rows


def draw_overlays():
    k_open = [" ## ", "#WG#", "#GE#", " ## "]
    gap = "     "
    eyes = overlay_grid([a + gap + b for a, b in zip(k_open, k_open)], 13, 4)
    happy = overlay_grid([" .. " + gap + " .. ", ".  ." + gap + ".  ."], 13, 2)
    blink = overlay_grid([".  ." + gap + ".  .", " .. " + gap + " .. "], 13, 2)
    glasses = overlay_grid([
        " .......... .......... ",
        ".  .      ...      .  .",
        "   .      . .      .   ",
        "   .      . .      .   ",
        "   .      . .      .   ",
        "   .      . .      .   ",
        "   .      . .      .   ",
        "   ........ ........   ",
    ], 23, 8)
    lenses = overlay_grid([
        "WWWWWL   WWWWWL",
        "WWWWWW   WWWWWW",
        "WWWWWW   WWWWWW",
        "WWWWWW   WWWWWW",
        "WWWWWW   WWWWWW",
        "WWWWWW   WWWWWW",
    ], 15, 6)
    # cream backdrop hides the closed mouth underneath while the cat talks
    talk = overlay_grid([
        "CC######",
        "CC#HHHH#",
        "CC#HPPH#",
        "CC######",
    ], 8, 4)
    return {"eyes": eyes, "happy": happy, "blink": blink, "glasses": glasses,
            "lenses": lenses, "talk": talk}


def draw_grid_png(name, rows, legend):
    h, w = len(rows), len(rows[0])
    img = Image.new("RGBA", (w * CELL, h * CELL), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == " ":
                continue
            draw.rectangle([c * CELL, r * CELL, (c + 1) * CELL - 1, (r + 1) * CELL - 1], fill=legend[ch])
    img.save(os.path.join(ART, name + ".png"))


def main():
    cat = draw_cat()
    tail = draw_tail()
    ear = draw_ear()
    paw = draw_paw()
    overlays = draw_overlays()
    cat_legend = dict(PALETTE)
    overlay_legend = {
        "K": PALETTE["K"], ".": PALETTE["K"], "#": PALETTE["K"],
        "W": PALETTE["W"], "G": PALETTE["G"], "E": PALETTE["E"],
        "L": PALETTE["L"], "H": PALETTE["H"], "P": PALETTE["P"], "C": PALETTE["C"],
    }
    draw_grid_png("cat", cat, cat_legend)
    draw_grid_png("tail", tail, cat_legend)
    draw_grid_png("ear-l", ear, cat_legend)
    draw_grid_png("ear-r", [row[::-1] for row in ear], cat_legend)
    draw_grid_png("paw", paw, cat_legend)
    for name, rows in overlays.items():
        draw_grid_png(name, rows, overlay_legend)
    with open(os.path.join(ART, "geometry.json"), "w", encoding="utf-8") as f:
        json.dump(GEOMETRY, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
