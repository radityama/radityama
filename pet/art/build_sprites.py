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
    "T": (176, 218, 252, 80),     # translucent lens tint
    "R": (246, 251, 255, 125),    # translucent lens glare
}

GEOMETRY = {
    "pix": 6,
    "stand_h": 192,
    "cat": [234, 240],
    "tail": [0, 48, 60, 138],
    "tail_root": [51, 171],
    "ear-l": [42, 0, 48, 60],
    "ear-l-base": [66, 54],
    "ear-r": [150, 0, 48, 60],
    "ear-r-base": [174, 54],
    "paw": [126, 138, 54, 54],
    "paw-base": [153, 150],
    "glasses": [69, 36, 102, 42],
    "lenses": [75, 42, 90, 30],
    "eyes": [75, 42, 90, 30],
    "talk": [96, 90, 48, 24],
    "happy": [75, 54, 90, 12],
    "blink": [75, 54, 90, 12],
    "mouth": [120, 99],
    "top": [120, 0],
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
    spans = [(3, 15, 24), (4, 13, 26), (5, 12, 27), (6, 11, 28), (7, 10, 29),
             (8, 9, 30), (9, 8, 31), (10, 7, 32)]
    spans += [(r, 7, 32) for r in range(11, 17)]
    spans += [(17, 8, 31), (18, 9, 30), (19, 11, 28), (20, 12, 27), (21, 12, 27),
              (22, 11, 28), (23, 10, 29)]
    spans += [(r, 9, 30) for r in range(24, 30)]
    spans += [(30, 10, 29), (31, 11, 28)]
    for r, a, b in spans:
        g.paint(r, a, b, "O")

    # cream muzzle, chin and chest bib
    for r, a, b in [(12, 16, 23), (13, 14, 25), (14, 13, 26), (15, 13, 26),
                    (16, 13, 26), (17, 14, 25), (18, 15, 24), (19, 16, 23),
                    (20, 15, 24), (21, 14, 25)]:
        g.paint(r, a, b, "C")
    for r in range(22, 27):
        g.paint(r, 14, 25, "C")
    for r in range(27, 31):
        g.paint(r, 13, 26, "C")

    # forehead M, cheek and flank stripes
    for r, a, b in [(4, 17, 18), (4, 21, 22),
                    (5, 15, 16), (5, 19, 20), (5, 23, 24),
                    (6, 14, 15), (6, 24, 25)]:
        g.paint(r, a, b, "D")
    for r, a, b in [(12, 10, 11), (12, 28, 29), (14, 9, 10), (14, 29, 30),
                    (16, 10, 11), (16, 28, 29)]:
        g.paint(r, a, b, "D")
    for r, a, b in [(23, 11, 12), (23, 27, 28), (25, 12, 13), (25, 26, 27),
                    (27, 10, 11), (27, 28, 29), (29, 11, 12), (29, 27, 28)]:
        g.paint(r, a, b, "D")

    # pink nose, philtrum and a tiny closed smile
    g.paint(13, 18, 21, "P")
    g.paint(14, 19, 20, "P")
    g.paint(15, 19, 20, "K")
    g.put(16, 18, "K")
    g.put(16, 21, "K")
    g.paint(17, 19, 20, "K")

    # stationary left front paw; the right one is a separate moving sprite
    for r in range(27, 30):
        g.put(r, 12, "K")
        g.put(r, 18, "K")
    for c, ch in enumerate("KCKCKCK", start=12):
        g.put(30, c, ch)

    g.outline("K")
    return ["".join(row) for row in g.cells]


def draw_tail():
    g = Grid(10, 23)
    spans = [(0, 4, 6), (1, 3, 7), (2, 2, 7), (3, 2, 6), (4, 1, 5), (5, 1, 5),
             (6, 1, 5), (7, 1, 5), (8, 1, 5), (9, 1, 5), (10, 1, 5), (11, 1, 5),
             (12, 1, 6), (13, 1, 6), (14, 2, 7), (15, 2, 7), (16, 2, 8),
             (17, 3, 8), (18, 3, 9), (19, 4, 9), (20, 5, 9), (21, 6, 9),
             (22, 7, 9)]
    for r, a, b in spans:
        g.paint(r, a, b, "O")
    for r in (0, 1, 2):
        for c in range(10):
            if g.cells[r][c] == "O":
                g.cells[r][c] = "C"
    for r in (4, 5, 8, 9, 12, 13, 16, 17):
        for c in range(10):
            if g.cells[r][c] == "O":
                g.cells[r][c] = "D"
    g.outline("K")
    return ["".join(row) for row in g.cells]


def draw_ear():
    g = Grid(8, 10)
    spans = [(0, 3, 4), (1, 2, 5), (2, 1, 6), (3, 1, 7), (4, 0, 7), (5, 0, 7),
             (6, 0, 7), (7, 0, 7), (8, 0, 7), (9, 2, 7)]
    for r, a, b in spans:
        g.paint(r, a, b, "O")
    for r, c in [(2, 4), (3, 3), (3, 4), (4, 3), (4, 4), (4, 5),
                 (5, 2), (5, 3), (5, 4), (6, 2), (6, 3)]:
        g.put(r, c, "P")
    g.outline("K")
    return ["".join(row) for row in g.cells]


def draw_paw():
    g = Grid(9, 9)
    for r, a, b in [(0, 3, 5), (1, 2, 6), (2, 2, 6), (3, 2, 6), (4, 1, 7),
                    (5, 1, 7), (6, 1, 7), (7, 1, 7), (8, 2, 6)]:
        g.paint(r, a, b, "O" if r <= 4 else "C")
    g.paint(3, 2, 6, "D")
    g.outline("K")
    g.put(7, 4, "K")                                                # split the cream paw into two toes
    return ["".join(row) for row in g.cells]


def overlay_grid(rows, width, height):
    assert len(rows) == height, (len(rows), height)
    for row in rows:
        assert len(row) == width, (len(row), width, row)
    return rows


def draw_overlays():
    gap = "   "
    eye = [" #### ", "#WWGG#", "#WEEG#", "#GEEG#", " #### "]
    eyes = overlay_grid([a + gap + b for a, b in zip(eye, eye)], 15, 5)
    happy = overlay_grid([" #### " + gap + " #### ", "#    #" + gap + "#    #"], 15, 2)
    blink = overlay_grid(["#    #" + gap + "#    #", " #### " + gap + " #### "], 15, 2)
    left = [
        " ###### ",
        "#      #",
        "#      #",
        "#      #",
        "#      #",
        "#      #",
        " ###### ",
    ]
    glasses = overlay_grid([a + " " + b for a, b in zip(left, left)], 17, 7)
    glasses = list(glasses)
    glasses[2] = glasses[2][:8] + "#" + glasses[2][9:]             # nose bridge
    lens = ["RRTTTT", "RTTTTT", "TTTTTT", "TTTTTT", "TTTTTR"]
    lenses = overlay_grid([row + "   " + row for row in lens], 15, 5)
    # cream backdrop hides the closed mouth underneath while the cat talks
    talk = overlay_grid([
        "C######C",
        "C#HHHH#C",
        "C#HPPH#C",
        "C######C",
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
        "T": PALETTE["T"], "R": PALETTE["R"],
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
