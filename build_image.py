#!/usr/bin/env python3
"""Front-page renderer for the 5 December 2026 news-image entry.

Draws a 1024x1024 newspaper-style page with Pillow only. Every word and
number on the page comes from NEWS_BRIEF.md next to this file. The four
pictures are flat vector-style scenes painted with polygons and ellipses
in this file; nothing is loaded from disk or the network. The render is
deterministic: fixed geometry, no randomness, no clock.
"""

import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(ROOT, "entry_v2.png")

PAGE = 1024
EDGE = 22
BYTE_CAP = 1048576

INK = (24, 24, 28)
MUTED = (96, 98, 104)
PAPER_BG = (247, 244, 238)
CARD_BG = (238, 234, 225)
HAIRLINE = (209, 204, 193)
MAST = (15, 36, 64)
MAST_DARK = (10, 25, 46)
ACCENT = (168, 30, 20)
GAIN = (64, 199, 110)
LOSS = (255, 107, 94)
PURE = (255, 255, 255)

SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def face(path, pts):
    return ImageFont.truetype(path, pts)


def split_to_fit(painter, words, fnt, width):
    rows = []
    current = ""
    for word in words.split():
        candidate = word if current == "" else current + " " + word
        if painter.textlength(candidate, font=fnt) <= width:
            current = candidate
        else:
            if current:
                rows.append(current)
            current = word
    if current:
        rows.append(current)
    return rows


def paint_rows(painter, x, y, rows, fnt, colour, step):
    for row in rows:
        painter.text((x, y), row, font=fnt, fill=colour)
        y += step
    return y


def letter_spaced(painter, x, y, text, fnt, colour, gap=3):
    cursor = x
    for ch in text:
        painter.text((cursor, y), ch, font=fnt, fill=colour)
        cursor += painter.textlength(ch, font=fnt) + gap
    return cursor - gap - x


def spaced_span(painter, text, fnt, gap=3):
    total = 0
    for ch in text:
        total += painter.textlength(ch, font=fnt) + gap
    return total - gap


def gradient_sky(painter, w, h, top_rgb, base_rgb):
    for row in range(h):
        mix = row / max(h - 1, 1)
        shade = tuple(int(top_rgb[i] + (base_rgb[i] - top_rgb[i]) * mix) for i in range(3))
        painter.line([(0, row), (w, row)], fill=shade)


def flame(painter, cx, base_y, height, outer, inner):
    painter.polygon([(cx - 8, base_y), (cx, base_y - height), (cx + 8, base_y)], fill=outer)
    painter.polygon(
        [(cx - 4, base_y), (cx, base_y - int(height * 0.6)), (cx + 4, base_y)], fill=inner
    )


def smoke_puffs(painter, spots):
    for cx, cy, r in spots:
        painter.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(86, 90, 98))


# --------------------------------------------------------------- pictures

def strait_scene(w, h):
    """Tankers in a narrow strait between rocky headlands, two ablaze."""
    canvas = Image.new("RGB", (w, h), (110, 150, 185))
    p = ImageDraw.Draw(canvas)
    gradient_sky(p, w, h, (92, 132, 172), (196, 214, 230))
    p.ellipse([w - 86, 14, w - 38, 62], fill=(248, 216, 124))
    p.polygon([(0, 30), (86, 74), (116, h), (0, h)], fill=(122, 102, 80))
    p.polygon([(w, 26), (w - 80, 70), (w - 110, h), (w, h)], fill=(112, 94, 72))
    p.rectangle([0, 150, w, h], fill=(48, 98, 146))
    for i in range(7):
        yy = 162 + i * 9
        p.line([(120 + (i % 3) * 30, yy), (w - 130 - (i % 2) * 24, yy)], fill=(92, 146, 190), width=2)
    hull = (38, 44, 56)
    deck = (192, 70, 46)
    cabin = (232, 230, 222)
    ships = [(150, 176, 120), (300, 196, 96), (420, 168, 132), (548, 192, 88), (236, 158, 64)]
    for sx, sy, sw in ships:
        p.polygon([(sx, sy), (sx + sw, sy), (sx + sw - 12, sy + 16), (sx + 12, sy + 16)], fill=hull)
        p.rectangle([sx + 6, sy - 8, sx + sw - 6, sy], fill=deck)
        p.rectangle([sx + sw - 24, sy - 24, sx + sw - 6, sy - 8], fill=cabin)
        p.rectangle([sx + sw - 18, sy - 31, sx + sw - 11, sy - 24], fill=(90, 96, 106))
    flame(p, 196, 168, 34, (232, 110, 40), (248, 190, 70))
    flame(p, 214, 168, 24, (232, 110, 40), (248, 190, 70))
    flame(p, 478, 160, 38, (232, 110, 40), (248, 190, 70))
    smoke_puffs(p, [(206, 112, 14), (224, 94, 18), (484, 98, 15), (504, 78, 19)])
    return canvas


def tunnel_scene(w, h):
    """Highway tunnel mouth with a burning truck and a bus behind it."""
    canvas = Image.new("RGB", (w, h), (70, 78, 88))
    p = ImageDraw.Draw(canvas)
    p.rectangle([0, 0, w, h], fill=(88, 96, 106))
    p.polygon([(0, 0), (w, 0), (w, 26), (0, 44)], fill=(104, 112, 122))
    p.rounded_rectangle([36, 22, w - 36, h - 14], radius=46, fill=(34, 36, 42))
    p.rounded_rectangle([52, 36, w - 52, h - 26], radius=38, fill=(52, 54, 62))
    p.rectangle([0, h - 26, w, h], fill=(60, 62, 68))
    for lx in range(20, w - 30, 44):
        p.rectangle([lx, h - 14, lx + 22, h - 11], fill=(226, 220, 196))
    # bus on the left, truck trailer centre-right
    p.rounded_rectangle([66, h - 74, 168, h - 28], radius=8, fill=(210, 160, 52))
    for wx in range(76, 158, 20):
        p.rectangle([wx, h - 66, wx + 13, h - 50], fill=(70, 84, 102))
    p.ellipse([80, h - 32, 98, h - 16], fill=(26, 26, 30))
    p.ellipse([140, h - 32, 158, h - 16], fill=(26, 26, 30))
    p.rectangle([188, h - 84, 288, h - 30], fill=(196, 188, 172))
    p.rectangle([188, h - 84, 288, h - 74], fill=(150, 58, 40))
    p.ellipse([204, h - 34, 222, h - 16], fill=(26, 26, 30))
    p.ellipse([258, h - 34, 276, h - 16], fill=(26, 26, 30))
    flame(p, 214, h - 84, 40, (232, 110, 40), (248, 190, 70))
    flame(p, 240, h - 84, 52, (232, 110, 40), (248, 190, 70))
    flame(p, 264, h - 84, 34, (232, 110, 40), (248, 190, 70))
    smoke_puffs(p, [(226, 44, 13), (250, 32, 16), (272, 46, 12)])
    return canvas


def mine_scene(w, h):
    """Desert mine camp under bare hills, headframe and haul road."""
    canvas = Image.new("RGB", (w, h), (196, 172, 128))
    p = ImageDraw.Draw(canvas)
    gradient_sky(p, w, h, (150, 170, 196), (222, 208, 172))
    p.polygon([(0, 78), (90, 38), (190, 70), (280, 44), (w, 74), (w, h), (0, h)], fill=(150, 122, 92))
    p.polygon([(0, 104), (120, 78), (250, 100), (w, 108), (w, h), (0, h)], fill=(172, 144, 104))
    p.rectangle([0, h - 34, w, h], fill=(188, 162, 118))
    p.polygon([(0, h), (150, h - 30), (210, h - 30), (w, h)], fill=(140, 118, 88))
    # headframe: two braced legs with a sheave wheel between them
    hx = 206
    steel = (70, 64, 56)
    p.line([(hx, h - 34), (hx + 14, 56)], fill=steel, width=5)
    p.line([(hx + 40, h - 34), (hx + 26, 56)], fill=steel, width=5)
    p.line([(hx + 14, 56), (hx + 26, 56)], fill=steel, width=5)
    p.line([(hx + 5, h - 58), (hx + 35, h - 58)], fill=steel, width=4)
    p.line([(hx + 8, h - 80), (hx + 32, h - 80)], fill=steel, width=4)
    p.line([(hx + 5, h - 58), (hx + 32, h - 80)], fill=steel, width=3)
    p.ellipse([hx + 13, 60, hx + 27, 74], outline=steel, width=3)
    # camp buildings
    for bx, bw, bh in [(36, 52, 26), (98, 40, 20), (262, 48, 24)]:
        p.rectangle([bx, h - 34 - bh, bx + bw, h - 34], fill=(226, 218, 200))
        p.polygon([(bx - 4, h - 34 - bh), (bx + bw // 2, h - 34 - bh - 12), (bx + bw + 4, h - 34 - bh)], fill=(120, 84, 60))
        p.rectangle([bx + bw // 2 - 4, h - 34 - 12, bx + bw // 2 + 4, h - 34], fill=(80, 68, 54))
    # spoil heaps
    p.polygon([(150, h - 34), (176, h - 58), (202, h - 34)], fill=(128, 106, 80))
    p.polygon([(300, h - 34), (318, h - 50), (336, h - 34)], fill=(128, 106, 80))
    return canvas


def dam_scene(w, h):
    """River dam and city skyline under missile trails."""
    canvas = Image.new("RGB", (w, h), (120, 150, 180))
    p = ImageDraw.Draw(canvas)
    gradient_sky(p, w, h, (96, 128, 164), (188, 204, 220))
    for tx, tw, th in [(8, 30, 58), (44, 24, 44), (262, 28, 52), (294, 22, 40)]:
        p.rectangle([tx, 92 - th, tx + tw, 92], fill=(104, 118, 136))
        for wy in range(92 - th + 6, 84, 11):
            for wx in range(tx + 4, tx + tw - 5, 8):
                p.rectangle([wx, wy, wx + 3, wy + 5], fill=(214, 222, 230))
    p.rectangle([0, 92, w, h], fill=(52, 102, 148))
    # dam wall across the middle
    p.rectangle([60, 84, w - 60, 104], fill=(176, 178, 182))
    p.rectangle([60, 84, w - 60, 90], fill=(128, 132, 140))
    for gx in range(84, w - 70, 36):
        p.rectangle([gx, 90, gx + 8, 104], fill=(96, 100, 108))
    for i in range(5):
        yy = 112 + i * 5
        p.line([(70 + (i % 2) * 26, yy), (w - 80 - (i % 3) * 18, yy)], fill=(110, 160, 200), width=2)
    # missile trails arcing in
    p.line([(30, 8), (120, 62)], fill=(240, 240, 238), width=3)
    p.line([(70, 2), (168, 58)], fill=(240, 240, 238), width=3)
    p.line([(300, 6), (222, 54)], fill=(240, 240, 238), width=3)
    flame(p, 124, 70, 18, (232, 110, 40), (248, 190, 70))
    smoke_puffs(p, [(132, 48, 9), (146, 38, 12)])
    return canvas


# --------------------------------------------------------------- page

def build_page():
    page = Image.new("RGB", (PAGE, PAGE), PAPER_BG)
    d = ImageDraw.Draw(page)

    # masthead band
    d.rectangle([0, 0, PAGE, 64], fill=MAST)
    d.text((EDGE, 14), "Saturday 5 December 2026", font=face(SERIF_B, 32), fill=PURE)
    strap = "WORLD NEWS IN ONE IMAGE"
    strap_f = face(SANS_B, 17)
    letter_spaced(d, PAGE - EDGE - spaced_span(d, strap, strap_f), 22, strap, strap_f, (198, 212, 234))
    d.rectangle([0, 64, PAGE, 67], fill=ACCENT)

    main_x = EDGE
    main_w = 690
    side_x = 726
    side_w = PAGE - EDGE - side_x

    # lead picture, headline, deck
    page.paste(strait_scene(main_w, 288), (main_x, 76))
    head_f = face(SANS_B, 36)
    cursor = paint_rows(
        d, main_x, 372,
        split_to_fit(d, "IRAN SAYS 5 TANKERS EXPLODED EAST OF HORMUZ", head_f, main_w),
        head_f, INK, 41,
    )
    deck_f = face(SANS_R, 16)
    deck_text = (
        "Iran's Revolutionary Guards said Saturday five tankers exploded during "
        "ship-to-ship crude transfers east of Hormuz; AP could not verify. UKMTO "
        "separately reported a tanker hit off Fujairah. AP/REUTERS — 5 DEC"
    )
    cursor = paint_rows(d, main_x, cursor + 5, split_to_fit(d, deck_text, deck_f, main_w), deck_f, (52, 52, 56), 21)

    # lead numbers row
    numbers = [
        ("5", "TANKERS CLAIMED"),
        ("18 NM", "EAST OF FUJAIRAH"),
        ("SAFE", "CREW (UKMTO)"),
        ("AP", "UNVERIFIED"),
    ]
    row_y = cursor + 12
    d.rectangle([main_x, row_y, main_x + main_w, row_y + 3], fill=ACCENT)
    big_f = face(SANS_B, 34)
    small_f = face(SANS_B, 12)
    cell = main_w // 4
    for idx, (value, label) in enumerate(numbers):
        cx = main_x + idx * cell
        d.text((cx, row_y + 8), value, font=big_f, fill=ACCENT)
        d.text((cx, row_y + 48), label, font=small_f, fill=MUTED)

    # sidebar of one-line briefs
    panel_top, panel_base = 76, 596
    d.rectangle([side_x, panel_top, side_x + side_w, panel_base], fill=CARD_BG)
    d.rectangle([side_x, panel_top, side_x + side_w, panel_top + 4], fill=MAST)
    letter_spaced(d, side_x + 14, panel_top + 12, "THE DAY IN BRIEF", face(SANS_B, 18), MAST, gap=2)
    d.rectangle([side_x + 14, panel_top + 40, side_x + side_w - 14, panel_top + 41], fill=HAIRLINE)
    brief_lines = [
        "Gambians vote with marbles as President Barrow seeks a third term.",
        "At least 30 killed in Nigeria's Plateau attacks, youth group said Saturday.",
        "China says it used water cannon against a Philippine vessel at sea.",
        "Bitcoin falls 13.8% to $41,399 on Saturday amid encryption fears.",
        "Fort Hood shooter Nidal Hasan executed by firing squad in Texas.",
        "MI6 chief: over 600,000 Russian troops killed in Ukraine since invasion.",
        'Iran\'s foreign minister warns war could go "out of control" at any moment.',
        "England beat Ukraine 3-0 to seal a Women's World Cup place.",
    ]
    brief_f = face(SANS_R, 14)
    by = panel_top + 52
    for item in brief_lines:
        d.rectangle([side_x + 13, by + 5, side_x + 19, by + 11], fill=ACCENT)
        by = paint_rows(d, side_x + 26, by, split_to_fit(d, item, brief_f, side_w - 40), brief_f, INK, 19)
        by += 7

    # three hero cards
    cards = [
        (
            tunnel_scene,
            "TRUCK FIRE IN CHINA TUNNEL KILLS 26",
            "State media said Saturday a truck fire in a Fujian highway tunnel "
            "killed 26, most on a bus behind it. CCTV/XINHUA — 5 DEC",
        ),
        (
            mine_scene,
            "8 HOSTAGES KILLED AT PAKISTAN MINE",
            "Militants killed 8 hostages at Barrick's Reko Diq mine; all 7 "
            "attackers died and operations stopped. AP/CNN — 5 DEC",
        ),
        (
            dam_scene,
            "RUSSIAN STRIKES KILL AT LEAST 12 IN UKRAINE",
            "Missiles targeted Kyiv and the Kaniv dam; Ukraine said all 25 "
            "cruise missiles were shot down. REUTERS — 5 DEC",
        ),
    ]
    cards_y = 610
    card_w = 318
    gutter = (PAGE - 2 * EDGE - 3 * card_w) // 2
    card_head = face(SANS_B, 20)
    card_body = face(SANS_R, 13)
    for idx, (painter_fn, title, blurb) in enumerate(cards):
        cx = EDGE + idx * (card_w + gutter)
        page.paste(painter_fn(card_w, 130), (cx, cards_y))
        ty = cards_y + 138
        ty = paint_rows(d, cx, ty, split_to_fit(d, title, card_head, card_w - 4), card_head, INK, 24)
        paint_rows(d, cx, ty + 3, split_to_fit(d, blurb, card_body, card_w - 4), card_body, (52, 52, 56), 17)

    # markets band
    band_top, band_base = 886, 960
    d.rectangle([0, band_top, PAGE, band_base], fill=MAST_DARK)
    letter_spaced(d, EDGE, band_top + 6, "FRIDAY'S CLOSE", face(SANS_B, 12), (150, 172, 205))
    quotes = [
        ("S&P 500", "7,297.07", "−1.47%", LOSS),
        ("NASDAQ", "24,186.78", "−2.37%", LOSS),
        ("DOW", "50,760.79", "−0.77%", LOSS),
        ("GOLD", "$3,783", "+0.33%", GAIN),
        ("SILVER", "$46.12", "−0.56%", LOSS),
        ("WTI", "$83.15", "−1.43%", LOSS),
        ("BRENT", "$91.63", "−1.41%", LOSS),
        ("BTC (SAT)", "$41,399", "−13.8%", LOSS),
    ]
    name_f = face(SANS_B, 11)
    value_f = face(SANS_B, 15)
    move_f = face(SANS_B, 12)
    col = (PAGE - 2 * EDGE) // 8
    for idx, (name, value, move, colour) in enumerate(quotes):
        cx = EDGE + idx * col
        d.text((cx, band_top + 23), name, font=name_f, fill=(150, 172, 205))
        d.text((cx, band_top + 36), value, font=value_f, fill=PURE)
        d.text((cx, band_top + 54), move, font=move_f, fill=colour)

    # footer line
    d.rectangle([EDGE, 970, PAGE - EDGE, 971], fill=HAIRLINE)
    foot_f = face(SANS_R, 15)
    foot_text = "The world's news of Saturday 5 December 2026."
    foot_w = d.textlength(foot_text, font=foot_f)
    d.text(((PAGE - foot_w) / 2, 978), foot_text, font=foot_f, fill=MUTED)

    page.save(TARGET, format="PNG", optimize=True, compress_level=9)
    if os.path.getsize(TARGET) > BYTE_CAP:
        for palette in (256, 192, 128, 96):
            reduced = page.quantize(colors=palette, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
            reduced.save(TARGET, format="PNG", optimize=True, compress_level=9)
            if os.path.getsize(TARGET) <= BYTE_CAP:
                break
    print("wrote", TARGET, os.path.getsize(TARGET), "bytes", page.size)


if __name__ == "__main__":
    build_page()
