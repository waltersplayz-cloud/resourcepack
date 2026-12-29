#!/usr/bin/env python3
"""Generate the 32x32 pixel-art textures, pack icon and README preview."""
from __future__ import annotations

import json
import math
import random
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

    def poly(self, points: list[tuple[int, int]], color: Color) -> None:
        ImageDraw.Draw(self.img).polygon(points, fill=color)
        self.px = self.img.load()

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
# Mozzarella Sticks
# ---------------------------------------------------------------------------
def thick_line(cv: Canvas, x0: int, y0: int, x1: int, y1: int, width: int, color: Color) -> None:
    ImageDraw.Draw(cv.img).line((x0, y0, x1, y1), fill=color, width=width)
    cv.px = cv.img.load()


def make_mozzarella_sticks() -> Image.Image:
    cv = Canvas()
    OUT = c("#4A2A08")
    CRUMB_DARK = c("#8A5210")
    CRUMB_SPOT = c("#A96A14")
    GOLD_DARK = c("#C8851F")
    GOLD = c("#EDB43A")
    GOLD_LIGHT = c("#FFD866")
    GOLD_HI = c("#FFEFA8")
    MOZZ_OUT = c("#B8A26A")
    MOZZ_SH = c("#E8D9AE")
    MOZZ = c("#FFF6DC")
    MOZZ_HI = c("#FFFFFF")
    SAUCE_OUT = c("#6E1B0E")
    SAUCE_DARK = c("#A32616")
    SAUCE = c("#D23B22")
    SAUCE_LIGHT = c("#F0654A")
    SAUCE_HI = c("#FFB08A")
    HERB = c("#5E9A3A")

    def stick(x0: int, y0: int, x1: int, y1: int) -> None:
        thick_line(cv, x0, y0, x1, y1, 9, OUT)
        thick_line(cv, x0, y0, x1, y1, 7, CRUMB_DARK)
        thick_line(cv, x0, y0, x1, y1, 5, GOLD)
        thick_line(cv, x0 - 1, y0 - 1, x1 - 1, y1 - 1, 2, GOLD_LIGHT)

    # Back stick runs from upper-left to lower-right.
    stick(7, 6, 23, 22)
    # Front stick runs from lower-left to upper-right.
    stick(7, 25, 25, 7)

    # Breadcrumb speckles: swap a deterministic subset of pixels.
    for y in range(32):
        for x in range(32):
            r, g, b, a = cv.px[x, y]
            if a == 0:
                continue
            if (r, g, b) == CRUMB_DARK[:3] and (x * 5 + y * 11) % 4 == 0:
                cv.px[x, y] = GOLD_DARK
            elif (r, g, b) == GOLD[:3] and (x * 7 + y * 3) % 5 == 0:
                cv.px[x, y] = GOLD_HI
            elif (r, g, b) == GOLD[:3] and (x * 3 + y * 7) % 7 == 0:
                cv.px[x, y] = CRUMB_SPOT

    # Mozzarella showing at the broken top end of the front stick.
    cv.ellipse(23, 4, 28, 9, MOZZ_OUT)
    cv.ellipse(24, 5, 27, 8, MOZZ)
    cv.p(24, 5, MOZZ_HI)
    cv.p(24, 6, MOZZ_HI)
    cv.p(26, 8, MOZZ_SH)
    # Soft cheese drip.
    cv.vline(25, 9, 11, MOZZ_OUT)
    cv.vline(26, 9, 12, MOZZ_OUT)
    cv.vline(25, 9, 10, MOZZ)
    cv.vline(26, 9, 11, MOZZ)
    cv.p(25, 11, MOZZ_SH)
    cv.p(26, 12, MOZZ_OUT)

    # Marinara dipping cup at the bottom-right.
    cv.rrect(21, 24, 30, 30, 2, SAUCE_OUT)
    cv.rrect(22, 25, 29, 29, 1, SAUCE_DARK)
    cv.ellipse(21, 23, 29, 27, SAUCE_OUT)
    cv.ellipse(22, 24, 28, 26, SAUCE)
    cv.ellipse(23, 24, 27, 25, SAUCE_LIGHT)
    cv.hline(24, 26, 24, SAUCE_HI)
    cv.p(23, 27, SAUCE_LIGHT)
    cv.p(24, 28, SAUCE_LIGHT)
    cv.p(27, 27, SAUCE)

    # Herb flakes.
    for x, y in [(5, 14), (6, 15), (17, 12), (19, 14), (12, 21)]:
        cv.p(x, y, HERB)
    return cv.img


# ---------------------------------------------------------------------------
# Block of Cheese
# ---------------------------------------------------------------------------
def make_block_of_cheese() -> Image.Image:
    cv = Canvas()
    OUT = c("#5A3A08")
    SHADE = c("#B87812")
    DARK = c("#D99A16")
    MID = c("#F0B92C")
    BASE = c("#FFD446")
    LIGHT = c("#FFE37F")
    HI = c("#FFF5C4")
    HOLE = c("#C98A16")
    HOLE_DARK = c("#A96A0E")
    HOLE_EDGE = c("#FFF0B0")

    # Outline hexagon.
    for points, color in [
        ([(16, 1), (31, 8), (31, 23), (16, 31), (1, 23), (1, 8)], OUT),
        ([(16, 4), (28, 9), (16, 14), (4, 9)], BASE),
        ([(4, 11), (16, 16), (16, 28), (4, 22)], MID),
        ([(16, 16), (28, 11), (28, 22), (16, 28)], DARK),
        # Top face highlight covering the left half.
        ([(16, 4), (22, 6), (10, 11), (4, 9)], LIGHT),
    ]:
        cv.poly(points, color)

    # Top shine.
    cv.hline(13, 17, 5, HI)
    cv.p(12, 6, HI)
    cv.p(18, 6, HI)
    # Edge lights on the side faces.
    cv.vline(5, 12, 21, LIGHT)
    cv.vline(6, 13, 20, LIGHT)
    cv.p(5, 12, HI)
    cv.p(6, 13, HI)
    cv.vline(28, 12, 20, SHADE)
    cv.vline(27, 12, 20, SHADE)
    cv.p(16, 16, LIGHT)
    cv.p(17, 16, LIGHT)
    cv.hline(5, 15, 22, SHADE)
    cv.hline(17, 27, 22, SHADE)

    # Holes on the top face.
    for x0, y0, x1, y1 in [(8, 8, 11, 10), (18, 7, 21, 9), (13, 11, 15, 12)]:
        cv.ellipse(x0, y0, x1, y1, HOLE)
        cv.p(x0, y0, HOLE_DARK)
        cv.p(x1, y1, HOLE_EDGE)
    # Holes on the left face.
    for x0, y0, x1, y1 in [(7, 14, 10, 17), (10, 19, 12, 21), (6, 19, 7, 20)]:
        cv.ellipse(x0, y0, x1, y1, HOLE)
        cv.p(x0, y0, HOLE_DARK)
        cv.p(x1, y1, LIGHT)
    # Holes on the right face.
    for x0, y0, x1, y1 in [(19, 14, 22, 17), (21, 19, 24, 21), (18, 23, 20, 24)]:
        cv.ellipse(x0, y0, x1, y1, HOLE_DARK)
        cv.p(x0, y0, HOLE)
        cv.p(x1, y1, MID)
    return cv.img


# ---------------------------------------------------------------------------
# Cheese Armor item sprites
# ---------------------------------------------------------------------------
CHEESE_OUT = "#5A3A08"
CHEESE_SHADE = "#C98A16"
CHEESE_DARK = "#E0A420"
CHEESE_BASE = "#FFD446"
CHEESE_LIGHT = "#FFE37F"
CHEESE_HI = "#FFF5C4"
CHEESE_HOLE = "#C98A16"
CHEESE_HOLE_DARK = "#A96A0E"
CHEESE_HOLE_LIGHT = "#FFF0B0"


def cheese_colors() -> dict[str, Color]:
    return {
        "out": c(CHEESE_OUT),
        "shade": c(CHEESE_SHADE),
        "dark": c(CHEESE_DARK),
        "base": c(CHEESE_BASE),
        "light": c(CHEESE_LIGHT),
        "hi": c(CHEESE_HI),
        "hole": c(CHEESE_HOLE),
        "hole_dark": c(CHEESE_HOLE_DARK),
        "hole_light": c(CHEESE_HOLE_LIGHT),
    }


def paint_hole(cv: Canvas, x0: int, y0: int, x1: int, y1: int, outline: Color, fill: Color, shine: Color) -> None:
    cv.ellipse(x0, y0, x1, y1, outline)
    if x1 - x0 >= 2 and y1 - y0 >= 2:
        cv.ellipse(x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)
    cv.p(x1, y1, shine)


def make_cheese_helmet() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Outer silhouette: one round dome.
    cv.rrect(4, 4, 27, 25, 10, OUT)
    # Inner shell and lower shading band.
    cv.rrect(5, 5, 26, 24, 9, SHADE)
    # Main cheese fill.
    cv.rrect(6, 6, 25, 22, 8, BASE)
    # Soft top-left shine.
    cv.ellipse(8, 5, 19, 12, LIGHT)
    cv.hline(10, 14, 6, HI)
    cv.p(9, 7, HI)
    cv.p(8, 9, HI)

    # Face opening: a small arched hole low in the dome.
    cv.rrect(11, 16, 20, 26, 3, OUT)
    cv.rrect(12, 18, 19, 30, 2, (0, 0, 0, 0))
    cv.vline(11, 19, 25, OUT)
    cv.vline(20, 19, 25, OUT)
    # Brow highlight just above the opening.
    cv.hline(8, 22, 15, LIGHT)
    cv.p(13, 15, HI)
    cv.p(17, 15, HI)
    # Lower rim shading and cheek highlights.
    cv.hline(6, 10, 24, SHADE)
    cv.hline(21, 25, 24, SHADE)
    cv.hline(5, 10, 23, LIGHT)
    cv.hline(21, 26, 23, LIGHT)
    cv.p(6, 22, HI)
    cv.p(7, 22, HI)
    cv.p(24, 21, DARK)
    # A raised center ridge on the crown.
    cv.vline(13, 6, 11, SHADE)
    cv.vline(18, 6, 11, SHADE)
    cv.p(13, 6, HI)
    cv.p(18, 6, HI)
    cv.hline(14, 17, 6, HI)
    # Shade the right side of the dome.
    for y in range(11, 22):
        if cv.px[24, y][3] and cv.px[24, y] == BASE:
            cv.p(24, y, DARK)
    for y in range(9, 23):
        if cv.px[25, y][3] and cv.px[25, y] == BASE:
            cv.p(25, y, DARK)

    # Cheese holes on the dome.
    for x0, y0, x1, y1 in [(8, 8, 10, 10), (21, 9, 23, 11), (14, 11, 16, 12), (21, 16, 23, 17)]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


def make_cheese_chestplate() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Torso and shoulder pads.
    cv.rrect(8, 6, 23, 27, 5, OUT)
    cv.rrect(9, 7, 22, 26, 4, BASE)
    cv.rrect(2, 9, 11, 19, 4, OUT)
    cv.rrect(20, 9, 29, 19, 4, OUT)
    cv.rrect(3, 10, 10, 18, 3, BASE)
    cv.rrect(21, 10, 28, 18, 3, BASE)

    # Neck collar with a dark rim.
    cv.rrect(12, 4, 19, 10, 4, OUT)
    cv.rrect(13, 6, 18, 11, 3, (0, 0, 0, 0))
    cv.p(12, 4, SHADE)
    cv.p(19, 4, SHADE)

    # Shading and trim.
    cv.hline(10, 21, 24, DARK)
    cv.hline(10, 21, 25, SHADE)
    cv.vline(15, 11, 23, SHADE)
    cv.vline(16, 11, 23, LIGHT)
    cv.hline(4, 8, 11, LIGHT)
    cv.hline(22, 26, 11, LIGHT)
    cv.p(4, 12, HI)
    cv.p(27, 17, DARK)
    cv.hline(9, 11, 19, SHADE)
    cv.hline(20, 22, 19, SHADE)
    cv.hline(21, 23, 9, LIGHT)
    cv.p(12, 8, HI)
    cv.p(13, 8, HI)
    cv.p(14, 9, HI)

    # Cheese holes on the chest and pads.
    for x0, y0, x1, y1 in [
        (11, 12, 14, 14), (18, 13, 20, 15),
        (11, 19, 13, 21), (18, 19, 21, 21),
        (4, 13, 6, 15), (25, 13, 27, 15),
    ]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


def make_cheese_leggings() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Waist and waistband.
    cv.rrect(7, 5, 24, 14, 3, OUT)
    cv.rrect(8, 6, 23, 13, 2, DARK)
    cv.rrect(8, 9, 23, 13, 2, BASE)
    cv.hline(9, 22, 6, LIGHT)
    cv.p(10, 6, HI)
    cv.p(11, 6, HI)
    cv.hline(9, 22, 9, SHADE)
    # Little knot at the center of the waistband.
    cv.rect(14, 6, 17, 9, SHADE)
    cv.rect(15, 6, 16, 8, LIGHT)
    cv.p(15, 6, HI)

    # Left and right legs.
    cv.rrect(7, 12, 14, 28, 3, OUT)
    cv.rrect(17, 12, 24, 28, 3, OUT)
    cv.rrect(8, 13, 13, 27, 2, BASE)
    cv.rrect(18, 13, 23, 27, 2, BASE)
    # Shading at the outer edges and cuffs.
    cv.vline(8, 16, 25, SHADE)
    cv.vline(23, 16, 25, SHADE)
    cv.hline(9, 12, 26, SHADE)
    cv.hline(19, 22, 26, SHADE)
    cv.hline(9, 11, 20, LIGHT)
    cv.hline(20, 22, 20, LIGHT)
    cv.p(9, 19, HI)
    cv.p(20, 19, HI)

    # Cheese holes.
    for x0, y0, x1, y1 in [
        (9, 14, 11, 16), (10, 21, 12, 23),
        (19, 14, 21, 16), (19, 21, 21, 23),
        (18, 6, 20, 8),
    ]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


def make_cheese_boots() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Left boot: shaft and toe.
    cv.rrect(4, 7, 11, 24, 2, OUT)
    cv.rrect(4, 19, 14, 28, 3, OUT)
    cv.rrect(5, 8, 10, 23, 1, BASE)
    cv.rrect(5, 20, 13, 27, 2, BASE)
    # Right boot: shaft and toe.
    cv.rrect(20, 7, 27, 24, 2, OUT)
    cv.rrect(17, 19, 27, 28, 3, OUT)
    cv.rrect(21, 8, 26, 23, 1, BASE)
    cv.rrect(18, 20, 26, 27, 2, BASE)

    # Cuff bands.
    cv.hline(5, 10, 8, LIGHT)
    cv.hline(5, 10, 9, HI)
    cv.hline(5, 10, 11, SHADE)
    cv.hline(21, 26, 8, LIGHT)
    cv.hline(21, 26, 9, HI)
    cv.hline(21, 26, 11, SHADE)
    # Soles and toe shine.
    cv.hline(5, 13, 26, SHADE)
    cv.hline(18, 26, 26, SHADE)
    cv.hline(6, 12, 27, DARK)
    cv.hline(18, 25, 27, DARK)
    cv.hline(10, 12, 21, LIGHT)
    cv.p(11, 21, HI)
    cv.hline(18, 20, 21, LIGHT)
    cv.p(19, 21, HI)
    cv.vline(9, 12, 19, SHADE)
    cv.vline(22, 12, 19, SHADE)

    # Cheese holes.
    for x0, y0, x1, y1 in [
        (6, 13, 8, 15), (22, 13, 24, 15),
        (8, 22, 10, 23), (20, 22, 22, 23),
    ]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


# ---------------------------------------------------------------------------
# Worn Cheese Armor equipment textures (64x32)
# ---------------------------------------------------------------------------
def paint_cheese_face(img: Image.Image, x0: int, y0: int, w: int, h: int, seed: int) -> None:
    rng = random.Random(seed)
    px = img.load()
    base, light, shade, dark = c(CHEESE_BASE), c(CHEESE_LIGHT), c(CHEESE_SHADE), c(CHEESE_DARK)
    hole, hole_dark = c(CHEESE_HOLE), c(CHEESE_HOLE_DARK)
    for y in range(h):
        for x in range(w):
            color = base
            if (x * 5 + y * 3 + seed) % 7 == 0:
                color = dark
            if y == 0 or x == 0:
                color = light
            if y == h - 1 or x == w - 1:
                color = shade
            px[x0 + x, y0 + y] = color

    placed: list[tuple[int, int, int, int]] = []
    for _ in range(3):
        if w >= 8 and h >= 8:
            hw, hh = rng.randint(2, 3), rng.randint(2, 3)
        elif w >= 6 and h >= 6:
            hw, hh = 2, 2
        elif w >= 4 and h >= 8:
            hw, hh = 2, rng.randint(2, 3)
        else:
            continue
        lx = rng.randint(1, max(1, w - hw - 1))
        ly = rng.randint(1, max(1, h - hh - 1))
        rect = (lx, ly, lx + hw, ly + hh)
        if any(not (rect[2] <= p[0] or rect[0] >= p[2] or rect[3] <= p[1] or rect[1] >= p[3]) for p in placed):
            continue
        placed.append(rect)
        for yy in range(ly, ly + hh):
            for xx in range(lx, lx + hw):
                px[x0 + xx, y0 + yy] = hole
        for xx in range(lx, lx + hw):
            px[x0 + xx, y0 + ly + hh - 1] = hole_dark
        px[x0 + lx, y0 + ly] = shade


def make_cheese_worn_textures() -> tuple[Image.Image, Image.Image]:
    humanoid = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    leggings = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    base, light = c(CHEESE_BASE), c(CHEESE_LIGHT)
    # Solid cheese fill under every face so no skin shows through.
    for img, x1, y1 in [(humanoid, 55, 31), (leggings, 39, 31)]:
        px = img.load()
        y_start = 0 if img is humanoid else 16
        for y in range(y_start, y1 + 1):
            for x in range(0, x1 + 1):
                px[x, y] = light if (x * 3 + y * 5) % 11 == 0 else base

    head_faces = [
        (8, 0, 8, 8, 1), (16, 0, 8, 8, 2), (0, 8, 8, 8, 3),
        (8, 8, 8, 8, 4), (16, 8, 8, 8, 5), (24, 8, 8, 8, 6),
    ]
    body_faces = [
        (20, 16, 8, 4, 7), (28, 16, 8, 4, 8), (16, 20, 4, 12, 9),
        (20, 20, 8, 12, 10), (28, 20, 4, 12, 11), (32, 20, 8, 12, 12),
    ]
    arm_faces = [
        (44, 16, 4, 4, 13), (48, 16, 4, 4, 14), (40, 20, 4, 12, 15),
        (44, 20, 4, 12, 16), (48, 20, 4, 12, 17), (52, 20, 4, 12, 18),
    ]
    leg_faces = [
        (4, 16, 4, 4, 19), (8, 16, 4, 4, 20), (0, 20, 4, 12, 21),
        (4, 20, 4, 12, 22), (8, 20, 4, 12, 23), (12, 20, 4, 12, 24),
    ]
    for face in head_faces + body_faces + arm_faces + leg_faces:
        paint_cheese_face(humanoid, *face)
    for face in body_faces + leg_faces:
        paint_cheese_face(leggings, *face)
    return humanoid, leggings


def write_cheese_equipment_json() -> None:
    path = PACK / "assets" / "foodpack" / "equipment" / "cheese.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        '{\n'
        '  "layers": {\n'
        '    "humanoid": [\n'
        '      {\n'
        '        "texture": "foodpack:cheese"\n'
        '      }\n'
        '    ],\n'
        '    "humanoid_leggings": [\n'
        '      {\n'
        '        "texture": "foodpack:cheese"\n'
        '      }\n'
        '    ]\n'
        '  }\n'
        '}\n',
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# Custom menu tiles (16x16) for the /customfoods chest menu
# ---------------------------------------------------------------------------
MENU_TILES = ["bg", "border_tl", "border_t", "border_tr", "border_l", "border_r", "border_bl", "border_b", "border_br", "accent"]


def make_menu_tiles() -> dict[str, Image.Image]:
    """Dark chocolate tiles with a gold cheese-rind frame for the custom chest menu."""
    INK = c("#120A06")
    OUTER = c("#4A2E1C")
    BG_A = c("#271710")
    BG_B = c("#2D1B13")
    SHADE = c("#1B0F0A")
    GOLD_D = c("#8F5A16")
    GOLD = c("#E9A62B")
    GOLD_L = c("#FFCB4F")
    GOLD_HI = c("#FFF3B0")
    STUD = c("#6E4212")

    def base() -> Canvas:
        cv = Canvas(16, 16)
        for y in range(16):
            for x in range(16):
                cv.p(x, y, BG_A if ((x // 4) + (y // 4)) % 2 == 0 else BG_B)
        cv.hline(0, 15, 0, INK)
        cv.hline(0, 15, 15, INK)
        cv.vline(0, 0, 15, INK)
        cv.vline(15, 0, 15, INK)
        cv.hline(1, 14, 1, OUTER)
        cv.vline(1, 1, 14, OUTER)
        cv.hline(1, 14, 14, SHADE)
        cv.vline(14, 1, 14, SHADE)
        for x, y in [(2, 2), (13, 2), (2, 13), (13, 13)]:
            cv.p(x, y, STUD)
        return cv

    tiles: dict[str, Image.Image] = {}
    tiles["bg"] = base().img

    # Top border: a gold cheese-rind bar inlaid in the chocolate tile.
    top = base()
    for x in range(1, 15):
        top.p(x, 1, GOLD_HI if x % 5 == 2 else GOLD_L)
        top.p(x, 2, GOLD_D if x % 5 == 0 else GOLD)
        top.p(x, 3, GOLD_D)
    top.p(2, 2, GOLD_HI)
    top.p(7, 2, GOLD_HI)
    top.p(12, 2, GOLD_HI)
    for x in (4, 9, 14):
        top.p(x, 4, STUD)
    tiles["border_t"] = top.img

    # Top-left corner: the gold bar meets a round corner stud with a cheese gem.
    tl = base()
    for x in range(5, 15):
        tl.p(x, 1, GOLD_HI if x % 5 == 2 else GOLD_L)
        tl.p(x, 2, GOLD_D if x % 5 == 0 else GOLD)
        tl.p(x, 3, GOLD_D)
    for y in range(5, 15):
        tl.p(1, y, GOLD_HI if y % 5 == 2 else GOLD_L)
        tl.p(2, y, GOLD_D if y % 5 == 0 else GOLD)
        tl.p(3, y, GOLD_D)
    tl.rect(1, 1, 5, 5, GOLD_D)
    tl.rect(2, 2, 4, 4, GOLD_L)
    tl.rect(2, 2, 3, 3, GOLD_HI)
    tl.p(4, 3, GOLD)
    tl.p(3, 4, GOLD)
    tl.p(4, 4, GOLD)
    tl.p(6, 1, GOLD_L)
    tl.p(1, 6, GOLD_L)
    tiles["border_tl"] = tl.img
    tiles["border_tr"] = tl.img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    tiles["border_bl"] = tl.img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    tiles["border_br"] = tl.img.transpose(Image.Transpose.ROTATE_180)
    tiles["border_b"] = top.img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    left = top.img.transpose(Image.Transpose.TRANSPOSE)
    tiles["border_l"] = left
    tiles["border_r"] = left.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    # Accent: a four-point cheese-gold sparkle on the dark tile.
    acc = base()
    for y in range(4, 7):
        acc.p(7, y, GOLD_L)
        acc.p(8, y, GOLD_L)
    for y in range(9, 12):
        acc.p(7, y, GOLD_L)
        acc.p(8, y, GOLD_L)
    for x in range(4, 7):
        acc.p(x, 7, GOLD_L)
        acc.p(x, 8, GOLD_L)
    for x in range(9, 12):
        acc.p(x, 7, GOLD_L)
        acc.p(x, 8, GOLD_L)
    acc.p(7, 3, GOLD)
    acc.p(8, 3, GOLD)
    acc.p(7, 12, GOLD)
    acc.p(8, 12, GOLD)
    acc.p(3, 7, GOLD)
    acc.p(3, 8, GOLD)
    acc.p(12, 7, GOLD)
    acc.p(12, 8, GOLD)
    acc.rect(7, 7, 8, 8, GOLD_HI)
    for x, y in [(5, 5), (10, 5), (5, 10), (10, 10)]:
        acc.p(x, y, GOLD_D)
    for x, y in [(4, 4), (11, 4), (4, 11), (11, 11)]:
        acc.p(x, y, STUD)
    tiles["accent"] = acc.img
    return tiles


def write_menu_tiles(tiles: dict[str, Image.Image]) -> None:
    """Saves the menu tile textures plus their item model definitions."""
    items_dir = PACK / "assets" / "foodpack" / "items" / "menu"
    models_dir = PACK / "assets" / "foodpack" / "models" / "item" / "menu"
    tex_dir = ITEM_DIR / "menu"
    items_dir.mkdir(parents=True, exist_ok=True)
    models_dir.mkdir(parents=True, exist_ok=True)
    tex_dir.mkdir(parents=True, exist_ok=True)
    for name, img in tiles.items():
        img.save(tex_dir / f"{name}.png")
        model = f"foodpack:item/menu/{name}"
        (items_dir / f"{name}.json").write_text(
            json.dumps({"model": {"type": "minecraft:model", "model": model}}, indent=2) + "\n",
            encoding="utf-8",
        )
        (models_dir / f"{name}.json").write_text(
            json.dumps({"parent": "minecraft:item/generated", "textures": {"layer0": model}}, indent=2) + "\n",
            encoding="utf-8",
        )


def make_gui_preview(tiles: dict[str, Image.Image], sprites: dict[str, Image.Image]) -> Image.Image:
    """Renders a mock-up of the 54-slot /customfoods chest menu for the README."""
    scale = 4
    slot = 16 * scale
    cell = 18 * scale
    cols, rows = 9, 6
    pad = 30
    header = 70
    caption_h = 66
    grid_w = cols * cell
    width = grid_w + pad * 2 + 20
    height = header + rows * cell + pad * 2 + caption_h

    img = Image.new("RGBA", (width, height), c("#101F21"))
    d = ImageDraw.Draw(img)
    for y in range(height):
        tt = y / height
        d.line((0, y, width, y), fill=(int(13 + 10 * tt), int(26 + 18 * tt), int(28 + 16 * tt), 255))
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, height, 30):
        for x in range(0, width, 30):
            if (x // 30 + y // 30) % 2 == 0:
                od.rectangle((x, y, x + 29, y + 29), fill=(255, 255, 255, 7))
    img = Image.alpha_composite(img, overlay)
    d = ImageDraw.Draw(img)

    # Chest window frame.
    wx0, wy0 = pad - 12, 14
    wx1, wy1 = width - pad + 12, 14 + header + rows * cell + 16
    d.rounded_rectangle((wx0, wy0 + 5, wx1, wy1 + 5), radius=12, fill=(3, 10, 11, 120))
    d.rounded_rectangle((wx0, wy0, wx1, wy1), radius=12, fill=c("#C6C6C6"), outline=c("#0E0E0E"), width=4)
    d.line((wx0 + 6, wy0 + 5, wx1 - 6, wy0 + 5), fill=c("#FFFFFF"), width=3)
    d.line((wx0 + 5, wy0 + 6, wx0 + 5, wy1 - 6), fill=c("#FFFFFF"), width=3)
    d.line((wx0 + 6, wy1 - 5, wx1 - 6, wy1 - 5), fill=c("#5A5A5A"), width=3)
    d.line((wx1 - 5, wy0 + 6, wx1 - 5, wy1 - 6), fill=c("#5A5A5A"), width=3)

    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        title_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 17)
        small_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 30)
    except OSError:
        title_font = small_font = ImageFont.load_default()

    # Gradient title.
    title = "TASTY TREATS"
    tb = d.textbbox((0, 0), title, font=title_font)
    tw = tb[2] - tb[0]
    family = "Menu"
    mb = d.textbbox((0, 0), family, font=title_font)
    mw = mb[2] - mb[0]
    gap = 26
    star = 22
    total = star + 14 + tw + 14 + star + gap + mw
    tx = (width - total) // 2
    ty = wy0 + 26
    gold_stops = [(0.0, (255, 230, 109)), (0.5, (255, 181, 46)), (1.0, (255, 138, 31))]

    def grad_color(frac: float) -> Color:
        for (a, ca), (b, cb) in zip(gold_stops, gold_stops[1:]):
            if frac <= b:
                k = (frac - a) / (b - a)
                return (int(ca[0] + (cb[0] - ca[0]) * k), int(ca[1] + (cb[1] - ca[1]) * k), int(ca[2] + (cb[2] - ca[2]) * k), 255)
        last = gold_stops[-1][1]
        return (last[0], last[1], last[2], 255)

    def draw_star(cx: int, cy: int, r: int, color: Color) -> None:
        d.polygon([(cx, cy - r), (cx + r // 4, cy - r // 4), (cx + r, cy), (cx + r // 4, cy + r // 4),
                   (cx, cy + r), (cx - r // 4, cy + r // 4), (cx - r, cy), (cx - r // 4, cy - r // 4)], fill=color)

    draw_star(tx + star // 2, ty + 10, star // 2 + 2, c("#FFD45C"))
    draw_star(tx + star + 14 + tw + 14 + star // 2, ty + 10, star // 2 + 2, c("#FFD45C"))
    x_cursor = tx + star + 14
    for i, ch in enumerate(title):
        cw = d.textlength(ch, font=title_font)
        d.text((x_cursor, ty), ch, font=title_font, fill=grad_color(i / max(1, len(title) - 1)))
        x_cursor += cw
    d.text((x_cursor + 14 + star + gap, ty), family, font=title_font, fill=c("#FFE9A8"))

    x0 = pad + (grid_w - cols * cell) // 2 + cell // 18 * 0 - 0
    x0 = (width - cols * cell) // 2
    y0 = wy0 + header - 4

    food_layout = {11: "burger", 12: "orange_juice", 13: "grilled_cheese", 14: "mozzarella_sticks", 15: "block_of_cheese"}
    armor_layout = {28: "cheese_helmet", 30: "cheese_chestplate", 32: "cheese_leggings", 34: "cheese_boots"}

    def tile_for(row: int, col: int) -> str:
        if row == 0 and col == 0:
            return "border_tl"
        if row == 0 and col == 8:
            return "border_tr"
        if row == 5 and col == 0:
            return "border_bl"
        if row == 5 and col == 8:
            return "border_br"
        if row == 0:
            return "border_t"
        if row == 5:
            return "border_b"
        if col == 0:
            return "border_l"
        if col == 8:
            return "border_r"
        if row * 9 + col in (22, 40):
            return "accent"
        return "bg"

    for row in range(rows):
        for col in range(cols):
            sx = x0 + col * cell
            sy = y0 + row * cell
            d.rectangle((sx, sy, sx + cell - 1, sy + cell - 1), fill=c("#8B8B8B"))
            d.line((sx, sy, sx + cell - 1, sy), fill=c("#373737"), width=scale // 2)
            d.line((sx, sy, sx, sy + cell - 1), fill=c("#373737"), width=scale // 2)
            d.line((sx, sy + cell - 2, sx + cell - 1, sy + cell - 2), fill=c("#FFFFFF"), width=scale // 2)
            d.line((sx + cell - 2, sy, sx + cell - 2, sy + cell - 1), fill=c("#FFFFFF"), width=scale // 2)
            slot_index = row * 9 + col
            tile_img = tiles[tile_for(row, col)].resize((slot, slot), Image.Resampling.NEAREST)
            img.alpha_composite(tile_img, (sx + scale, sy + scale))
            sprite_name = food_layout.get(slot_index) or armor_layout.get(slot_index)
            if sprite_name:
                sprite = sprites[sprite_name].resize((slot, slot), Image.Resampling.NEAREST)
                img.alpha_composite(sprite, (sx + scale, sy + scale))

    d = ImageDraw.Draw(img)
    captions = [
        "Mock-up of the /customfoods chest menu  -  every item shows its recipe on hover",
        "Click a food: stack of 16   -   Shift-click a food: 1   -   Click armor: one piece",
    ]
    caption_font = small_font
    caption_step = 26
    vt323 = font_dir / "VT323-Regular.ttf"
    if vt323.exists():
        for size in (27, 25, 23, 21, 19, 17):
            candidate = ImageFont.truetype(str(vt323), size)
            widest = max(d.textbbox((0, 0), line, font=candidate)[2] - d.textbbox((0, 0), line, font=candidate)[0] for line in captions)
            if widest <= width - 44:
                caption_font = candidate
                caption_step = size + 1
                break
    for i, caption in enumerate(captions):
        cb = d.textbbox((0, 0), caption, font=caption_font)
        d.text(((width - (cb[2] - cb[0])) // 2, wy1 + 12 + i * caption_step), caption, font=caption_font, fill=c("#8FB3AD"))
    return img


# ---------------------------------------------------------------------------
# Pack icon and README preview
# ---------------------------------------------------------------------------
def make_icon(sprites: dict[str, Image.Image]) -> Image.Image:
    size = 128
    icon = Image.new("RGBA", (size, size), c("#152A2B"))
    px = icon.load()
    for y in range(size):
        for x in range(size):
            px[x, y] = c("#1B3535") if ((x // 8) + (y // 8)) % 2 == 0 else c("#173030")
    d = ImageDraw.Draw(icon)
    d.rounded_rectangle((5, 5, 122, 122), radius=14, fill=c("#21423E"), outline=c("#E3A53A"), width=3)
    d.rounded_rectangle((10, 10, 117, 117), radius=10, outline=c("#8C5B22"), width=1)
    for x, y in [(17, 17), (110, 19), (19, 105), (108, 108), (64, 15)]:
        d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=c("#FFD66B"))

    def place(name: str, box: int, x: int, y: int) -> None:
        sprite = sprites[name].resize((box, box), Image.Resampling.NEAREST)
        icon.alpha_composite(sprite, (x, y))

    place("burger", 60, 12, 14)
    place("orange_juice", 50, 74, 14)
    place("grilled_cheese", 50, 14, 70)
    place("cheese_helmet", 50, 72, 70)
    return icon


def make_preview(sprites: dict[str, Image.Image]) -> Image.Image:
    width, height = 1200, 960
    base = Image.new("RGBA", (width, height), c("#101F21"))
    d = ImageDraw.Draw(base)
    for y in range(height):
        t = y / height
        d.line((0, y, width, y), fill=(int(13 + 10 * t), int(26 + 18 * t), int(28 + 16 * t), 255))
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, height, 40):
        for x in range(0, width, 40):
            if (x // 40 + y // 40) % 2 == 0:
                od.rectangle((x, y, x + 39, y + 39), fill=(255, 255, 255, 7))
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((100, 30, 1100, 930), fill=(49, 131, 119, 28))
    img = Image.alpha_composite(Image.alpha_composite(base, overlay), glow)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, width, 8), fill=c("#E3A53A"))
    d.rectangle((0, height - 8, width, height), fill=c("#2E7D74"))

    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        title_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 34)
        sub_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 34)
        card_title = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 16)
        card_title_small = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 13)
        badge_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 11)
        card_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 27)
        small_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 25)
        footer_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 27)
    except OSError:
        title_font = sub_font = card_title = card_title_small = badge_font = card_font = small_font = footer_font = ImageFont.load_default()

    d.text((46, 30), "TASTY TREATS", font=title_font, fill=c("#FFF4D6"))
    d.text((48, 80), "Minecraft Java 26.2  /  Paper 26.2 + Java 25  /  Resource Pack + Plugin", font=sub_font, fill=c("#A9CCC5"))
    badge_text = "5 FOODS + CHEESE ARMOR"
    bb = d.textbbox((0, 0), badge_text, font=badge_font)
    bw = bb[2] - bb[0]
    bx1 = 1154
    bx0 = bx1 - bw - 36
    d.rounded_rectangle((bx0, 38, bx1, 76), radius=8, fill=c("#1A3334"), outline=c("#3A6763"), width=2)
    d.text((bx0 + 18, 50), badge_text, font=badge_font, fill=c("#FFD66B"))

    card_w, card_h, gap = 356, 350, 22
    start_x = (width - (card_w * 3 + gap * 2)) // 2
    rows = [130, 498]
    cards = [
        (0, "burger", "Burger", "#FFB347", ["+35% size", "-25% movement speed", "+8 max health (4 hearts)"], "Big, tough, and slow for 3:00", "3:00"),
        (0, "orange_juice", "Orange Juice", "#FF9F43", ["-30% size", "+35% movement speed", "Drinkable bottle"], "Small, quick, and zesty for 3:00", "3:00"),
        (0, "grilled_cheese", "Grilled Cheese", "#FFD66B", ["-35% movement speed", "Regeneration I"], "Slow and healing for 3:00", "3:00"),
        (1, "mozzarella_sticks", "Mozzarella Sticks", "#FFC85A", ["+20% movement speed", "+4 max health (2 hearts)"], "Crisp, melty, and quick for 3:00", "3:00"),
        (1, "block_of_cheese", "Block of Cheese", "#FFD83D", ["-40% movement speed", "+12 max health (6 hearts)"], "A heavy cheese feast for 3:00", "3:00"),
        (1, "cheese_armor", "Cheese Armor", "#FFE066", ["+30 armor, +20 toughness", "Protection IV on every piece", "Set: Resistance II, Fire Res."], "The best armor in the world", "SET"),
    ]
    row_index = {0: 0, 1: 0}
    for row, key, name, accent, lines, blurb, pill in cards:
        index = row_index[row]
        row_index[row] += 1
        x0 = start_x + index * (card_w + gap)
        top = rows[row]
        d.rounded_rectangle((x0 + 4, top + 6, x0 + card_w + 4, top + card_h + 6), radius=20, fill=(3, 10, 11, 110))
        d.rounded_rectangle((x0, top, x0 + card_w, top + card_h), radius=20, fill=c("#183032"), outline=c("#37605D"), width=2)
        d.rounded_rectangle((x0 + 2, top + 2, x0 + card_w - 2, top + 60), radius=18, fill=c("#203D3E"))
        d.rectangle((x0 + 2, top + 40, x0 + card_w - 2, top + 60), fill=c("#203D3E"))
        d.line((x0 + 2, top + 60, x0 + card_w - 2, top + 60), fill=c("#3D6A66"), width=2)
        d.rectangle((x0 + 20, top + 20, x0 + 25, top + 42), fill=c(accent))
        name_font = card_title_small if len(name) > 11 else card_title
        d.text((x0 + 34, top + (25 if len(name) > 11 else 22)), name, font=name_font, fill=c(accent))
        tb = d.textbbox((0, 0), pill, font=badge_font)
        pw = tb[2] - tb[0] + 18
        d.rounded_rectangle((x0 + card_w - pw - 14, top + 18, x0 + card_w - 14, top + 44), radius=9, fill=c("#152A2B"), outline=c("#3D6A66"), width=1)
        d.text((x0 + card_w - pw - 5, top + 26), pill, font=badge_font, fill=c("#A9CCC5"))

        if key == "cheese_armor":
            pieces = ["cheese_helmet", "cheese_chestplate", "cheese_leggings", "cheese_boots"]
            cell, cell_gap = 68, 8
            gx = x0 + (card_w - (cell * 2 + cell_gap)) // 2
            gy = top + 66
            for i, piece in enumerate(pieces):
                px0 = gx + (i % 2) * (cell + cell_gap)
                py0 = gy + (i // 2) * (cell + cell_gap)
                sprite = sprites[piece].resize((cell, cell), Image.Resampling.NEAREST)
                img.alpha_composite(sprite, (px0, py0))
            d = ImageDraw.Draw(img)
            line_y = top + 228
        else:
            sprite = sprites[key].resize((160, 160), Image.Resampling.NEAREST)
            shadow = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
            shadow.putalpha(sprite.getchannel("A").point(lambda a: int(a * 0.35)))
            sx = x0 + (card_w - 160) // 2
            sy = top + 68
            img.alpha_composite(shadow, (sx + 5, sy + 7))
            img.alpha_composite(sprite, (sx, sy))
            d = ImageDraw.Draw(img)
            line_y = top + 236

        for line in lines:
            col = c("#FF8A6B") if line.startswith("-") else c("#9FE07A")
            d.ellipse((x0 + 24, line_y + 9, x0 + 30, line_y + 15), fill=col)
            d.text((x0 + 39, line_y), line, font=card_font, fill=c("#E6F1EE"))
            line_y += 26
        d.line((x0 + 22, top + 314, x0 + card_w - 22, top + 314), fill=c("#2D504E"), width=1)
        d.text((x0 + 22, top + 320), blurb, font=small_font, fill=c("#8FB3AD"))

    d = ImageDraw.Draw(img)
    hints = [
        "Menu:  /customfoods  -  click for a stack, shift-click for one  -  every item shows its recipe",
        "Craft:  all 5 foods + 4 armor pieces   -   /customfoods give and /customfoods armor still work",
    ]
    for i, hint in enumerate(hints):
        tb = d.textbbox((0, 0), hint, font=footer_font)
        d.text(((width - (tb[2] - tb[0])) // 2, 868 + i * 30), hint, font=footer_font, fill=c("#7EA29C"))
    return img


def main() -> None:
    ITEM_DIR.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    sprites = {
        "burger": make_burger(),
        "orange_juice": make_orange_juice(),
        "grilled_cheese": make_grilled_cheese(),
        "mozzarella_sticks": make_mozzarella_sticks(),
        "block_of_cheese": make_block_of_cheese(),
        "cheese_helmet": make_cheese_helmet(),
        "cheese_chestplate": make_cheese_chestplate(),
        "cheese_leggings": make_cheese_leggings(),
        "cheese_boots": make_cheese_boots(),
    }
    for name, sprite in sprites.items():
        sprite.save(ITEM_DIR / f"{name}.png")
    humanoid, leggings = make_cheese_worn_textures()
    EQUIP_DIR = PACK / "assets" / "foodpack" / "textures" / "entity" / "equipment"
    (EQUIP_DIR / "humanoid").mkdir(parents=True, exist_ok=True)
    (EQUIP_DIR / "humanoid_leggings").mkdir(parents=True, exist_ok=True)
    humanoid.save(EQUIP_DIR / "humanoid" / "cheese.png")
    leggings.save(EQUIP_DIR / "humanoid_leggings" / "cheese.png")
    write_cheese_equipment_json()
    tiles = make_menu_tiles()
    write_menu_tiles(tiles)
    icon = make_icon(sprites)
    icon.save(PACK / "pack.png")
    preview = make_preview(sprites)
    preview.save(DOCS / "preview.png")
    gui_preview = make_gui_preview(tiles, sprites)
    gui_preview.save(DOCS / "gui_preview.png")
    print("Wrote textures, worn armor layers, equipment asset, menu tiles, pack icon, preview and GUI mock-up.")


if __name__ == "__main__":
    main()
