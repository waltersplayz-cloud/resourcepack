#!/usr/bin/env python3
"""Generate the 32x32 pixel-art textures, pack icon and README preview."""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "resourcepack"
ITEM_DIR = PACK / "assets" / "foodpack" / "textures" / "item"
DOCS = ROOT / "docs"

Color = tuple[int, int, int, int]


def c(hex_code: str) -> Color:
    hex_code = hex_code.lstrip("#")
    return (int(hex_code[0:2], 16), int(hex_code[2:4], 16), int(hex_code[4:6], 16), 255)


class Canvas:
    def __init__(self, width: int = 32, height: int = 32) -> None:
        self.width = width
        self.height = height
        self.img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        self.px = self.img.load()

    def p(self, x: int, y: int, color: Color) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.px[x, y] = color

    def hline(self, x0: int, x1: int, y: int, color: Color) -> None:
        for x in range(x0, x1 + 1):
            self.p(x, y, color)

    def vline(self, x: int, y0: int, y1: int, color: Color) -> None:
        for y in range(y0, y1 + 1):
            self.p(x, y, color)

    def rect(self, x0: int, y0: int, x1: int, y1: int, color: Color) -> None:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.p(x, y, color)

    def rrect(self, x0: int, y0: int, x1: int, y1: int, radius: int, color: Color) -> None:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                dx = max(x0 + radius - x, 0, x - (x1 - radius))
                dy = max(y0 + radius - y, 0, y - (y1 - radius))
                if dx * dx + dy * dy <= radius * radius:
                    self.p(x, y, color)

    def ellipse(self, x0: int, y0: int, x1: int, y1: int, color: Color) -> None:
        cx = (x0 + x1) / 2
        cy = (y0 + y1) / 2
        rx = (x1 - x0) / 2
        ry = (y1 - y0) / 2
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if rx == 0 or ry == 0:
                    continue
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                    self.p(x, y, color)

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.img.save(path)


# ---------------------------------------------------------------------------
# Burger
# ---------------------------------------------------------------------------
def make_burger() -> Image.Image:
    cv = Canvas()
    OUT = c("#4A1E0A")
    BUN_DARK = c("#8E4616")
    BUN_MID = c("#D97B21")
    BUN_LIGHT = c("#F2A13C")
    BUN_HI = c("#FFC96A")
    SESAME = c("#FFF1C9")
    SESAME_SH = c("#E7BE7A")
    LET_DARK = c("#2C651D")
    LET_MID = c("#4F962A")
    LET_LIGHT = c("#8DCE4B")
    LET_HI = c("#BCE56E")
    TOM_DARK = c("#7E1B0E")
    TOM_MID = c("#C8321F")
    TOM_LIGHT = c("#EE5638")
    TOM_HI = c("#FF8A62")
    CHEESE_DARK = c("#C98613")
    CHEESE = c("#FFD23F")
    CHEESE_LIGHT = c("#FFEE9A")
    PATTY_OUT = c("#2D1106")
    PATTY = c("#54250E")
    PATTY_LIGHT = c("#763A17")
    PATTY_CHAR = c("#1E0A03")

    # Bottom bun (behind everything else).
    cv.rrect(3, 24, 28, 29, 3, OUT)
    cv.rrect(4, 24, 27, 28, 2, BUN_DARK)
    cv.rrect(5, 24, 26, 27, 2, BUN_MID)
    cv.hline(7, 24, 24, BUN_LIGHT)
    cv.hline(8, 21, 25, BUN_LIGHT)
    cv.hline(10, 15, 26, BUN_HI)
    cv.p(6, 25, BUN_LIGHT)
    cv.p(25, 25, BUN_LIGHT)
    cv.p(9, 27, BUN_DARK)
    cv.p(16, 27, BUN_DARK)
    cv.p(22, 27, BUN_DARK)
    cv.p(24, 26, BUN_DARK)

    # Beef patty.
    cv.rrect(3, 19, 29, 25, 2, PATTY_OUT)
    cv.rrect(4, 19, 28, 24, 2, PATTY)
    cv.hline(6, 25, 20, PATTY_LIGHT)
    for x, y in [(6, 21), (9, 22), (12, 20), (15, 22), (17, 21), (20, 23), (23, 21), (25, 22), (8, 23), (13, 23), (19, 20), (26, 20)]:
        cv.p(x, y, PATTY_LIGHT)
    for x, y in [(5, 22), (10, 23), (14, 21), (18, 23), (22, 22), (27, 23), (11, 20), (24, 24), (7, 20)]:
        cv.p(x, y, PATTY_CHAR)
    cv.hline(5, 27, 24, PATTY_OUT)

    # Melted cheese with drips over the patty.
    cv.hline(5, 27, 18, CHEESE_DARK)
    cv.hline(6, 26, 17, CHEESE)
    cv.hline(8, 23, 18, CHEESE_LIGHT)
    for x, y0, y1, col in [
        (5, 19, 21, CHEESE), (6, 19, 23, CHEESE), (7, 19, 21, CHEESE_LIGHT),
        (13, 19, 21, CHEESE), (14, 19, 22, CHEESE), (15, 19, 20, CHEESE_LIGHT),
        (23, 19, 22, CHEESE), (24, 19, 24, CHEESE), (25, 19, 21, CHEESE_LIGHT),
    ]:
        cv.vline(x, y0, y1, col)
        cv.p(x, y1 + 1, CHEESE_DARK)
    cv.p(6, 19, CHEESE_LIGHT)
    cv.p(24, 20, CHEESE_LIGHT)

    # Tomato slices.
    cv.rrect(4, 15, 28, 19, 2, TOM_DARK)
    cv.rrect(5, 15, 27, 18, 2, TOM_MID)
    cv.hline(7, 25, 15, TOM_LIGHT)
    cv.hline(15, 23, 15, TOM_HI)
    # Slice seams and shine.
    for x in (10, 16, 22):
        cv.vline(x, 16, 18, TOM_DARK)
    for x, y in [(6, 17), (8, 16), (12, 17), (14, 16), (18, 17), (20, 16), (24, 17), (26, 16)]:
        cv.p(x, y, TOM_LIGHT)
    cv.p(7, 16, TOM_HI)
    cv.p(13, 17, TOM_HI)
    cv.p(19, 16, TOM_HI)
    cv.hline(6, 26, 19, TOM_DARK)

    # Top bun dome (clipped at the lettuce line).
    bun = Canvas()
    bun.ellipse(2, 2, 29, 22, OUT)
    bun.ellipse(3, 3, 28, 21, BUN_DARK)
    bun.ellipse(4, 4, 27, 20, BUN_MID)
    # Lower edge shading.
    for y in range(11, 15):
        for x in range(1, 31):
            if bun.px[x, y][3] and (x + y) % 2 == 0:
                bun.p(x, y, BUN_DARK)
    bun.ellipse(4, 4, 25, 14, BUN_MID)
    bun.ellipse(6, 4, 24, 12, BUN_LIGHT)
    bun.ellipse(8, 4, 19, 9, BUN_HI)
    # Keep only the dome above the bun's base line.
    for y in range(13, 32):
        for x in range(32):
            bun.px[x, y] = (0, 0, 0, 0)
    cv.img.alpha_composite(bun.img)

    # Sesame seeds on the top bun.
    seeds = [(10, 6), (15, 5), (19, 7), (8, 9), (13, 9), (21, 9), (24, 8), (6, 11), (17, 11), (11, 12), (22, 11)]
    for x, y in seeds:
        cv.p(x, y, SESAME_SH)
        cv.p(x + 1, y, SESAME)
        cv.p(x + 1, y - 1, SESAME)
        cv.p(x, y, SESAME)
    cv.p(12, 7, SESAME)
    cv.p(16, 8, SESAME)

    # Lettuce ruffle under the bun, with a couple of leaves on top.
    lettuce = [
        # (x0, y0, x1, y1, radius, colour)
        (2, 13, 7, 17, 2, LET_DARK),
        (25, 13, 30, 17, 2, LET_DARK),
        (6, 13, 12, 17, 2, LET_DARK),
        (13, 13, 19, 17, 2, LET_DARK),
        (20, 13, 26, 17, 2, LET_DARK),
        (3, 14, 6, 16, 1, LET_MID),
        (26, 14, 29, 16, 1, LET_MID),
        (7, 14, 11, 16, 1, LET_MID),
        (14, 14, 18, 16, 1, LET_MID),
        (21, 14, 25, 16, 1, LET_MID),
    ]
    for x0, y0, x1, y1, r, col in lettuce:
        cv.rrect(x0, y0, x1, y1, r, col)
    # Wavy highlights along the leafy edge.
    for x, y, col in [
        (3, 15, LET_LIGHT), (4, 14, LET_LIGHT), (5, 15, LET_HI),
        (8, 15, LET_LIGHT), (9, 14, LET_HI), (10, 15, LET_LIGHT),
        (11, 16, LET_DARK), (13, 16, LET_LIGHT), (15, 15, LET_HI),
        (16, 14, LET_LIGHT), (17, 15, LET_LIGHT), (18, 16, LET_DARK),
        (21, 15, LET_LIGHT), (22, 14, LET_LIGHT), (23, 15, LET_HI),
        (26, 15, LET_LIGHT), (27, 14, LET_LIGHT), (28, 15, LET_LIGHT),
        (6, 16, LET_MID), (14, 16, LET_MID), (20, 16, LET_DARK),
        (25, 16, LET_MID),
        (2, 14, LET_DARK), (29, 16, LET_DARK), (7, 17, LET_DARK),
        (12, 17, LET_MID), (19, 17, LET_DARK), (24, 17, LET_MID),
    ]:
        cv.p(x, y, col)
    # A crisp dark edge under the top bun.
    cv.hline(4, 27, 13, BUN_DARK)
    cv.hline(6, 25, 12, OUT)
    cv.p(5, 12, BUN_DARK)
    cv.p(26, 12, BUN_DARK)

    return cv.img


# ---------------------------------------------------------------------------
# Orange Juice
# ---------------------------------------------------------------------------
def make_orange_juice() -> Image.Image:
    cv = Canvas()
    OUT = c("#5E2C0C")
    JUICE_DARK = c("#C86A17")
    JUICE = c("#F09C27")
    JUICE_LIGHT = c("#FFC247")
    JUICE_HI = c("#FFE18A")
    CAP_OUT = c("#0B2E2B")
    CAP_DARK = c("#14504A")
    CAP_MID = c("#23786C")
    CAP_LIGHT = c("#43AFA0")
    CAP_HI = c("#8CE0CF")
    LABEL_EDGE = c("#D6BE97")
    LABEL_SHADOW = c("#B89B72")
    LABEL = c("#FFF9EA")
    LABEL_SOFT = c("#F4E8D2")
    INK = c("#B6371D")
    FRUIT_OUT = c("#A84A10")
    FRUIT = c("#F28A1C")
    FRUIT_LIGHT = c("#FFB347")
    FRUIT_HI = c("#FFD67A")
    LEAF_OUT = c("#2D641D")
    LEAF = c("#66A83A")

    # Bottle silhouette rows (inclusive x ranges, outer outline colour).
    silhouette = {
        1: (13, 18), 2: (12, 19), 3: (12, 19), 4: (12, 19), 5: (13, 18),
        6: (13, 18), 7: (13, 18), 8: (13, 18), 9: (13, 18),
        10: (12, 19), 11: (11, 20), 12: (10, 21), 13: (9, 22), 14: (8, 23),
        15: (7, 24), 16: (7, 24), 17: (7, 24), 18: (7, 24), 19: (7, 24),
        20: (7, 24), 21: (7, 24), 22: (7, 24), 23: (7, 24), 24: (7, 24),
        25: (7, 24), 26: (7, 24), 27: (7, 24), 28: (7, 24), 29: (8, 23),
        30: (10, 21),
    }
    for y, (x0, x1) in silhouette.items():
        cv.hline(x0, x1, y, OUT)
    # Fill the interior with juice, leaving a one-pixel outline.
    for y, (x0, x1) in silhouette.items():
        if y <= 9:
            continue
        for x in range(x0 + 1, x1):
            cv.p(x, y, JUICE)
    # Neck fill.
    for y in range(6, 10):
        x0, x1 = silhouette[y]
        cv.hline(x0 + 1, x1 - 1, y, JUICE)
    # Shading and shine on the glass.
    for y in range(10, 30):
        x0, x1 = silhouette[y]
        cv.p(x0 + 1, y, JUICE_LIGHT)
        cv.p(x1 - 1, y, JUICE_DARK)
        if x1 - x0 >= 10:
            cv.p(x1 - 2, y, JUICE_DARK if y % 3 == 0 else JUICE)
    for y in range(11, 15):
        x0, x1 = silhouette[y]
        cv.p(x0 + 2, y, JUICE_HI)
    cv.vline(8, 16, 27, JUICE_LIGHT)
    cv.vline(9, 16, 28, JUICE_HI)
    cv.vline(23, 16, 28, JUICE_DARK)
    cv.vline(22, 16, 28, JUICE_LIGHT if False else JUICE)
    # Bottom highlight.
    cv.hline(10, 21, 29, JUICE_LIGHT)
    cv.p(11, 29, JUICE_HI)
    cv.p(12, 29, JUICE_HI)

    # Cap.
    for y in range(1, 6):
        x0, x1 = silhouette[y]
        cv.hline(x0, x1, y, CAP_OUT)
    cv.hline(13, 18, 1, CAP_OUT)
    cv.hline(13, 18, 2, CAP_DARK)
    cv.hline(13, 18, 3, CAP_MID)
    cv.hline(13, 18, 4, CAP_MID)
    cv.hline(14, 17, 5, CAP_DARK)
    cv.hline(13, 15, 2, CAP_LIGHT)
    cv.p(12, 3, CAP_LIGHT)
    cv.hline(12, 14, 3, CAP_LIGHT)
    cv.p(12, 4, CAP_MID)
    cv.p(13, 2, CAP_HI)
    cv.p(14, 2, CAP_HI)
    cv.p(13, 3, CAP_HI)
    # Cap ridges.
    for x in (15, 17, 19):
        cv.vline(x, 2, 4, CAP_DARK)
    cv.p(19, 2, CAP_MID)
    cv.p(19, 3, CAP_MID)
    cv.p(19, 4, CAP_MID)
    cv.hline(13, 18, 5, CAP_OUT)
    cv.p(13, 4, CAP_DARK)
    cv.p(18, 4, CAP_DARK)
    # Cap rim highlight.
    cv.p(14, 4, CAP_LIGHT)
    cv.p(15, 4, CAP_MID)
    # Separation between cap and neck.
    cv.hline(13, 18, 6, OUT)
    cv.p(13, 6, OUT)
    # Neck shine.
    cv.vline(14, 7, 9, JUICE_HI)
    cv.p(17, 8, JUICE_DARK)
    cv.p(17, 9, JUICE_DARK)

    # Label.
    cv.rrect(10, 15, 21, 27, 1, LABEL_SHADOW)
    cv.rrect(10, 15, 21, 26, 1, LABEL_EDGE)
    cv.rrect(11, 16, 20, 26, 1, LABEL)
    cv.hline(12, 19, 16, LABEL_SOFT)
    cv.hline(12, 19, 15, LABEL_EDGE)
    cv.vline(10, 16, 26, LABEL_EDGE)
    cv.p(21, 26, LABEL_SHADOW)
    cv.p(21, 27, LABEL_SHADOW)
    cv.hline(11, 20, 27, LABEL_SHADOW)
    # Little "OJ" mark in warm red.
    letter_o = ["###", "#.#", "#.#", "#.#", "###"]
    letter_j = ["###", "..#", "..#", "..#", "##."]
    for dy, row in enumerate(letter_o):
        for dx, ch in enumerate(row):
            if ch == "#":
                cv.p(12 + dx, 17 + dy, INK)
    for dy, row in enumerate(letter_j):
        for dx, ch in enumerate(row):
            if ch == "#":
                cv.p(16 + dx, 17 + dy, INK)
    # Orange fruit illustration.
    for y in range(22, 27):
        for x in range(12, 19):
            if ((x - 15) ** 2) / 9.0 + ((y - 24) ** 2) / 4.0 <= 1.0:
                cv.p(x, y, FRUIT)
    for x, y, col in [
        (12, 24, FRUIT_OUT), (13, 22, FRUIT_OUT), (14, 22, FRUIT_LIGHT), (15, 22, FRUIT_LIGHT),
        (16, 22, FRUIT_LIGHT), (17, 22, FRUIT_OUT), (18, 24, FRUIT_OUT), (18, 25, FRUIT_OUT),
        (13, 25, FRUIT_OUT), (14, 26, FRUIT_OUT), (15, 26, FRUIT_OUT), (16, 26, FRUIT_OUT),
        (17, 25, FRUIT_OUT), (13, 23, FRUIT_LIGHT), (14, 23, FRUIT_HI), (15, 23, FRUIT_HI),
        (16, 23, FRUIT_LIGHT), (14, 24, FRUIT_HI), (15, 24, FRUIT_LIGHT), (16, 24, FRUIT),
        (12, 24, FRUIT_LIGHT),
    ]:
        cv.p(x, y, col)
    # Leaf.
    cv.p(16, 21, LEAF_OUT)
    cv.p(17, 21, LEAF)
    cv.p(18, 21, LEAF_OUT)
    cv.p(17, 22, LEAF_OUT)
    cv.p(16, 22, FRUIT_LIGHT)
    cv.p(19, 21, LEAF)
    cv.p(18, 22, LEAF)
    # Glass highlight over the label edge.
    cv.p(11, 24, JUICE_HI)
    cv.p(20, 20, JUICE_HI)
    cv.p(20, 24, JUICE_HI)

    return cv.img


# ---------------------------------------------------------------------------
# Grilled Cheese
# ---------------------------------------------------------------------------
def make_grilled_cheese() -> Image.Image:
    cv = Canvas()
    CRUST_OUT = c("#53230C")
    CRUST_DARK = c("#7B3511")
    CRUST = c("#A9551B")
    CRUST_LIGHT = c("#C97727")
    BREAD_DARK = c("#C66B1C")
    BREAD = c("#E78B25")
    BREAD_LIGHT = c("#F9A63A")
    BREAD_HI = c("#FFC55E")
    TOAST = c("#B75A18")
    TOAST_DARK = c("#8F3F12")
    CHEESE_OUT = c("#C78312")
    CHEESE = c("#FFD23F")
    CHEESE_LIGHT = c("#FFE88A")
    CHEESE_HI = c("#FFF4C2")
    CHEESE_PALE = c("#FFF0BE")

    # Bottom slice: visible as a dark crust edge on the right and bottom.
    cv.rrect(6, 11, 30, 27, 4, CRUST_OUT)
    cv.rrect(7, 11, 29, 26, 4, CRUST_DARK)
    cv.rrect(8, 12, 28, 25, 3, CRUST)
    cv.rrect(9, 12, 27, 24, 3, BREAD)
    cv.hline(11, 25, 13, CRUST_LIGHT)
    cv.hline(10, 26, 24, BREAD_DARK)
    # Bottom crust texture.
    for x, y, col in [
        (25, 14, CRUST_LIGHT), (26, 18, CRUST_LIGHT), (25, 22, CRUST_LIGHT),
        (27, 15, CRUST_DARK), (28, 20, CRUST_DARK), (27, 23, CRUST_DARK),
        (11, 25, CRUST_LIGHT), (15, 26, CRUST), (20, 25, CRUST_LIGHT),
        (17, 25, CRUST_DARK), (23, 26, CRUST_DARK), (29, 22, CRUST_OUT),
        (30, 18, CRUST_OUT), (12, 26, CRUST_DARK),
    ]:
        cv.p(x, y, col)

    # Melted cheese layer running between the two slices.
    for x in range(9, 25):
        cv.p(x, 20, CHEESE_OUT)
        cv.p(x, 21, CHEESE if x % 5 else CHEESE_LIGHT)
    for x, y0, y1, col in [
        (8, 21, 24, CHEESE), (9, 21, 23, CHEESE_LIGHT),
        (14, 21, 24, CHEESE), (15, 21, 25, CHEESE_LIGHT), (16, 21, 23, CHEESE),
        (21, 21, 25, CHEESE), (22, 21, 26, CHEESE_LIGHT), (23, 21, 24, CHEESE),
        (24, 20, 23, CHEESE),
    ]:
        for y in range(y0, y1 + 1):
            cv.p(x, y, col)
        cv.p(x, y1 + 1, CHEESE_OUT)
    cv.p(8, 24, CHEESE_OUT)
    cv.p(15, 25, CHEESE_OUT)
    cv.p(22, 26, CHEESE_OUT)

    # Top slice: golden toast with toasted spots and a pale cheesy centre.
    cv.rrect(1, 4, 25, 21, 4, CRUST_OUT)
    cv.rrect(2, 5, 24, 20, 4, CRUST_DARK)
    cv.rrect(3, 5, 23, 19, 3, CRUST)
    cv.rrect(4, 6, 22, 18, 2, BREAD_DARK)
    cv.rrect(4, 6, 22, 17, 2, BREAD)
    # Top-left warmth.
    cv.rrect(5, 6, 20, 13, 2, BREAD_LIGHT)
    cv.hline(7, 17, 6, BREAD_HI)
    cv.hline(6, 12, 7, BREAD_HI)
    cv.hline(8, 10, 8, BREAD_HI)
    # Toasted patches, deliberately irregular like the reference art.
    for x, y, col in [
        (5, 9, TOAST), (6, 9, TOAST), (7, 12, TOAST), (8, 12, TOAST), (8, 13, TOAST),
        (11, 9, BREAD_HI), (12, 9, BREAD_HI), (13, 10, BREAD_HI), (14, 10, BREAD_HI),
        (10, 11, TOAST), (11, 11, TOAST), (15, 8, TOAST), (16, 8, TOAST),
        (18, 8, BREAD_HI), (19, 8, BREAD_HI), (20, 9, BREAD_HI),
        (17, 11, TOAST), (18, 11, TOAST), (19, 12, TOAST), (20, 12, TOAST),
        (5, 15, TOAST), (6, 15, TOAST), (7, 16, TOAST), (9, 16, TOAST),
        (11, 14, CHEESE_PALE), (12, 14, CHEESE_PALE), (13, 14, CHEESE_LIGHT),
        (14, 15, CHEESE_LIGHT), (15, 15, CHEESE), (16, 15, CHEESE_LIGHT),
        (11, 15, CHEESE), (12, 16, CHEESE), (13, 16, CHEESE_LIGHT), (14, 17, CHEESE),
        (15, 17, CHEESE_OUT), (19, 16, TOAST_DARK), (20, 16, TOAST_DARK),
        (5, 17, TOAST_DARK), (6, 17, TOAST), (17, 17, TOAST), (18, 16, TOAST),
        (8, 8, TOAST_DARK), (9, 8, TOAST), (20, 14, TOAST), (21, 11, BREAD_HI),
        (7, 10, TOAST), (10, 7, TOAST), (16, 12, TOAST),
    ]:
        cv.p(x, y, col)
    # Pale melted cheese areas near the top-right, like the reference image.
    for x, y, col in [
        (17, 6, CHEESE_PALE), (18, 6, CHEESE_HI), (19, 7, CHEESE_HI), (20, 7, CHEESE_PALE),
        (18, 7, CHEESE_LIGHT), (19, 6, CHEESE_HI), (21, 8, CHEESE_LIGHT),
        (16, 7, CHEESE_LIGHT), (17, 7, CHEESE_PALE), (20, 8, CHEESE_LIGHT),
        (7, 11, CHEESE_LIGHT), (8, 11, CHEESE_PALE), (6, 12, CHEESE_LIGHT),
        (18, 13, CHEESE_PALE), (19, 13, CHEESE_LIGHT), (20, 13, CHEESE_LIGHT),
        (14, 12, CHEESE_LIGHT), (15, 12, CHEESE_PALE), (16, 13, CHEESE_LIGHT),
        (10, 13, CHEESE_LIGHT), (9, 14, CHEESE), (10, 14, CHEESE_PALE),
    ]:
        cv.p(x, y, col)
    # Diagonal grill marks on the top slice.
    for i in range(4):
        cv.p(6 + i, 10 + i, TOAST_DARK)
        cv.p(7 + i, 10 + i, TOAST)
    for i in range(5):
        cv.p(15 + i, 13 + i, TOAST_DARK if i < 3 else TOAST)
    # Bright edges.
    cv.hline(4, 20, 5, CRUST_LIGHT)
    cv.hline(3, 21, 6, BREAD)
    cv.hline(25, 25, 14, CRUST_OUT)
    cv.vline(1, 8, 17, CRUST_OUT)
    cv.vline(22, 8, 15, CRUST_LIGHT)
    cv.p(23, 10, CRUST_LIGHT)
    cv.p(24, 13, CRUST)
    # Front lip of the top slice.
    cv.hline(4, 23, 19, CRUST_DARK)
    cv.hline(6, 21, 19, CRUST)
    cv.hline(8, 19, 18, BREAD_LIGHT)
    for x, y, col in [
        (6, 18, CHEESE_LIGHT), (7, 18, CHEESE), (8, 18, CHEESE_LIGHT),
        (17, 18, CHEESE_LIGHT), (18, 18, CHEESE), (19, 18, CHEESE_LIGHT),
        (12, 18, BREAD_HI), (13, 18, BREAD_HI),
    ]:
        cv.p(x, y, col)
    # Extra cheese drip over the bottom slice's right corner.
    for x, y, col in [
        (22, 18, CHEESE), (23, 18, CHEESE_LIGHT), (24, 18, CHEESE), (25, 19, CHEESE),
        (24, 19, CHEESE_LIGHT), (25, 20, CHEESE), (26, 20, CHEESE_OUT), (25, 21, CHEESE_OUT),
    ]:
        cv.p(x, y, col)

    return cv.img


# ---------------------------------------------------------------------------
# Pack icon and README preview
# ---------------------------------------------------------------------------
def make_icon(sprites: dict[str, Image.Image]) -> Image.Image:
    size = 128
    icon = Image.new("RGBA", (size, size), c("#152A2B"))
    px = icon.load()
    # Warm radial checker background.
    for y in range(size):
        for x in range(size):
            checker = ((x // 8) + (y // 8)) % 2 == 0
            if checker:
                px[x, y] = c("#1B3535")
            else:
                px[x, y] = c("#173030")
    # Inner panel.
    d = ImageDraw.Draw(icon)
    d.rounded_rectangle((5, 5, 122, 122), radius=14, fill=c("#21423E"), outline=c("#E3A53A"), width=3)
    d.rounded_rectangle((10, 10, 117, 117), radius=10, outline=c("#8C5B22"), width=1)
    # Subtle corner sparkles.
    for x, y in [(17, 17), (110, 19), (19, 105), (108, 108), (64, 15)]:
        d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=c("#FFD66B"))
    # Place the three sprites at different scales (nearest-neighbour for crisp pixels).
    burger = sprites["burger"].resize((80, 80), Image.Resampling.NEAREST)
    juice = sprites["orange_juice"].resize((64, 64), Image.Resampling.NEAREST)
    cheese = sprites["grilled_cheese"].resize((64, 64), Image.Resampling.NEAREST)
    icon.alpha_composite(burger, (3, 20))
    icon.alpha_composite(cheese, (8, 62))
    icon.alpha_composite(juice, (68, 40))
    return icon


def make_preview(sprites: dict[str, Image.Image]) -> Image.Image:
    width, height = 1200, 600
    base = Image.new("RGBA", (width, height), c("#101F21"))
    d = ImageDraw.Draw(base)
    # Background gradient bands.
    for y in range(height):
        t = y / height
        d.line((0, y, width, y), fill=(int(13 + 10 * t), int(26 + 18 * t), int(28 + 16 * t), 255))
    # Soft checker pattern (composited so the background stays opaque).
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, height, 40):
        for x in range(0, width, 40):
            if (x // 40 + y // 40) % 2 == 0:
                od.rectangle((x, y, x + 39, y + 39), fill=(255, 255, 255, 7))
    # Soft glow behind the cards.
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((120, 30, 1080, 590), fill=(49, 131, 119, 28))
    img = Image.alpha_composite(Image.alpha_composite(base, overlay), glow)
    d = ImageDraw.Draw(img)
    # Header and footer accents.
    d.rectangle((0, 0, width, 8), fill=c("#E3A53A"))
    d.rectangle((0, height - 8, width, height), fill=c("#2E7D74"))

    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        title_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 34)
        sub_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 34)
        card_title = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 16)
        badge_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 11)
        card_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 31)
        small_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 26)
    except OSError:
        title_font = sub_font = card_title = badge_font = card_font = small_font = ImageFont.load_default()

    d.text((46, 34), "TASTY TREATS", font=title_font, fill=c("#FFF4D6"))
    d.text((48, 84), "Minecraft Java 26.2  /  Paper 26.2 + Java 25  /  Resource Pack + Plugin", font=sub_font, fill=c("#A9CCC5"))
    # Right-side tag.
    d.rounded_rectangle((906, 40, 1154, 78), radius=8, fill=c("#1A3334"), outline=c("#3A6763"), width=2)
    d.text((928, 52), "3 FOODS  /  3 MINUTES", font=badge_font, fill=c("#FFD66B"))

    cards = [
        ("burger", "Burger", "#FFB347", ["+35% size", "-25% movement speed", "+8 max health (4 hearts)"], "Big, tough, and slow for 3:00"),
        ("orange_juice", "Orange Juice", "#FF9F43", ["-30% size", "+35% movement speed", "Drinkable bottle"], "Small, quick, and zesty for 3:00"),
        ("grilled_cheese", "Grilled Cheese", "#FFD66B", ["-35% movement speed", "Regeneration I"], "Slow and healing for 3:00"),
    ]
    card_w, card_h, gap = 356, 400, 22
    start_x = (width - (card_w * 3 + gap * 2)) // 2
    top = 136
    for i, (key, name, accent, lines, blurb) in enumerate(cards):
        x0 = start_x + i * (card_w + gap)
        # Card shadow and body.
        d.rounded_rectangle((x0 + 4, top + 6, x0 + card_w + 4, top + card_h + 6), radius=20, fill=(3, 10, 11, 110))
        d.rounded_rectangle((x0, top, x0 + card_w, top + card_h), radius=20, fill=c("#183032"), outline=c("#37605D"), width=2)
        # Card header.
        d.rounded_rectangle((x0 + 2, top + 2, x0 + card_w - 2, top + 66), radius=18, fill=c("#203D3E"))
        d.rectangle((x0 + 2, top + 42, x0 + card_w - 2, top + 66), fill=c("#203D3E"))
        d.line((x0 + 2, top + 66, x0 + card_w - 2, top + 66), fill=c("#3D6A66"), width=2)
        d.rectangle((x0 + 22, top + 22, x0 + 27, top + 47), fill=c(accent))
        d.text((x0 + 38, top + 26), name, font=card_title, fill=c(accent))
        # Duration pill.
        pill_text = "3:00"
        tb = d.textbbox((0, 0), pill_text, font=badge_font)
        pw = tb[2] - tb[0] + 18
        d.rounded_rectangle((x0 + card_w - pw - 18, top + 20, x0 + card_w - 18, top + 50), radius=10, fill=c("#152A2B"), outline=c("#3D6A66"), width=1)
        d.text((x0 + card_w - pw - 9, top + 29), pill_text, font=badge_font, fill=c("#A9CCC5"))

        # Sprite with pixel-art drop shadow.
        sprite = sprites[key].resize((192, 192), Image.Resampling.NEAREST)
        shadow = Image.new("RGBA", (192, 192), (0, 0, 0, 0))
        shadow.putalpha(sprite.getchannel("A").point(lambda a: int(a * 0.35)))
        sx = x0 + (card_w - 192) // 2
        sy = top + 82
        img.alpha_composite(shadow, (sx + 5, sy + 7))
        img.alpha_composite(sprite, (sx, sy))
        d = ImageDraw.Draw(img)

        # Effect list.
        ly = top + 286
        for line in lines:
            col = c("#FF8A6B") if line.startswith("-") else c("#9FE07A")
            d.ellipse((x0 + 26, ly + 10, x0 + 32, ly + 16), fill=col)
            d.text((x0 + 42, ly), line, font=card_font, fill=c("#E6F1EE"))
            ly += 27
        d.line((x0 + 24, top + 364, x0 + card_w - 24, top + 364), fill=c("#2D504E"), width=1)
        d.text((x0 + 24, top + 368), blurb, font=small_font, fill=c("#8FB3AD"))
    # Footer hint.
    d = ImageDraw.Draw(img)
    hint = "Give items in game:  /customfoods give <player> <burger|orange_juice|grilled_cheese>"
    tb = d.textbbox((0, 0), hint, font=small_font)
    d.text(((width - (tb[2] - tb[0])) // 2, 556), hint, font=small_font, fill=c("#7EA29C"))
    return img


def main() -> None:
    ITEM_DIR.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    sprites = {
        "burger": make_burger(),
        "orange_juice": make_orange_juice(),
        "grilled_cheese": make_grilled_cheese(),
    }
    for name, sprite in sprites.items():
        sprite.save(ITEM_DIR / f"{name}.png")
    icon = make_icon(sprites)
    icon.save(PACK / "pack.png")
    preview = make_preview(sprites)
    preview.save(DOCS / "preview.png")
    print("Wrote textures, pack icon and preview.")


if __name__ == "__main__":
    main()
