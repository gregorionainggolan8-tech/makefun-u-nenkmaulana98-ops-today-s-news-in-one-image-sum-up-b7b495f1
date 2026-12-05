#!/usr/bin/env python3
"""Render the front page for 6 December 2026 (build-time tool).

Reads nothing from the network: every story is baked into this file, after
theme research on the morning of 6 December 2026 (WIB). The rendered page is
saved as frontpage.png; main.ts copies that file byte-for-byte to
/output/entry.png at grade time, so the graded program is fully deterministic.

Stories (all reported 5-6 December 2026, the news cycle of the page's date):
  LEAD  The Gambia votes in its marble-ballot presidential election; Adama
        Barrow seeks a third term; results expected Sunday night. (Reuters/AP)
  US    Trump names UN Ambassador Mike Waltz as White House press secretary
        from 1 January 2027. (AP / Daily Jagran Dec 6 headlines)
  CHINA A lorry fire in a Guangdong highway tunnel kills 26. (Xinhua/state media)
  LEBANON Hezbollah chief Naim Qassem vows more protests in Beirut; a grenade
        attack injures three soldiers. (Reuters)
  SPORT Leon Marchand smashes the 400m medley world record (3:52.23); Kate
        Douglass breaks the 50m freestyle world record twice. (Reuters)
  BACKGROUND (labelled, first reported 4 Dec): US F-16 down near the Strait
        of Hormuz; pilot rescued by an uncrewed drone boat. (WSJ/CBS)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontpage.png")

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

PAPER = (251, 246, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREY = (90, 86, 78)
LIGHT = (238, 230, 214)
SKY = (174, 214, 232)
SEA = (52, 120, 160)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_text_block(draw, x, y, max_w, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y

def hrule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)

# ---------------------------------------------------------------- illustrations
def illo_gambia(draw, x, y, w, h):
    # Sky, sun, ground; a ballot drum with a marble dropping into it.
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(233, 214, 170))
    draw.ellipse([x + w - 66, y + 14, x + w - 16, y + 64], fill=(247, 196, 80))
    # drum: dark blue cylinder, candidate photo circle, red band
    dx, dw = x + int(w * 0.30), int(w * 0.44)
    top = y + int(h * 0.34)
    bot = y + int(h * 0.88)
    draw.rectangle([dx, top, dx + dw, bot], fill=(36, 68, 128))
    draw.ellipse([dx, top - 16, dx + dw, top + 16], fill=(58, 96, 160))
    draw.ellipse([dx + 8, top - 10, dx + dw - 8, top + 10], fill=(18, 40, 84))
    draw.rectangle([dx, bot - 26, dx + dw, bot - 8], fill=RED)
    # candidate photo disc on the drum: head + shoulders portrait
    cx, cy, r = dx + dw // 2, (top + bot) // 2 - 6, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(251, 246, 234))
    draw.pieslice([cx - 19, cy + 4, cx + 19, cy + 30], 180, 360, fill=(36, 68, 128))
    draw.ellipse([cx - 10, cy - 15, cx + 10, cy + 5], fill=(120, 84, 58))  # head
    # falling marble + motion lines
    mx, my, mr = dx + dw // 2, top - 52, 13
    draw.line([(mx - 26, my - 8), (mx - 18, my - 8)], fill=INK, width=3)
    draw.line([(mx + 18, my - 8), (mx + 26, my - 8)], fill=INK, width=3)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(34, 139, 92))
    draw.ellipse([mx - 7, my - 8, mx - 1, my - 2], fill=(255, 255, 255))
    draw.text((x + 10, y + h - 24), "1,146,474 VOTERS  •  7 CANDIDATES", font=font(SANS_B, 15), fill=INK)

def illo_whitehouse(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    draw.ellipse([x + w - 52, y + 10, x + w - 16, y + 46], fill=(247, 196, 80))
    bx, bw = x + int(w * 0.14), int(w * 0.72)
    base = y + h - 18
    draw.rectangle([bx, base - 74, bx + bw, base], fill=(250, 250, 248))  # facade
    draw.polygon([(bx - 8, base - 74), (bx + bw // 2, base - 108), (bx + bw + 8, base - 74)], fill=(250, 250, 248))
    draw.ellipse([bx + bw // 2 - 12, base - 96, bx + bw // 2 + 12, base - 72], fill=(31, 78, 121))
    for i in range(5):
        cx = bx + 14 + i * (bw - 28) // 4
        draw.rectangle([cx - 5, base - 66, cx + 5, base - 8], fill=(200, 200, 196))
    draw.rectangle([bx, base - 8, bx + bw, base], fill=(180, 180, 176))
    # flag pole + flag
    fx = x + w - 22
    draw.line([(fx, y + 18), (fx, base - 40)], fill=INK, width=3)
    draw.polygon([(fx, y + 18), (fx + 26, y + 26), (fx, y + 34)], fill=RED)
    # podium with microphones
    px = x + 12
    draw.polygon([(px, base), (px + 34, base - 26), (px + 68, base), (px + 34, base + 2)], fill=(90, 60, 40))
    draw.line([(px + 22, base - 26), (px + 16, base - 44)], fill=INK, width=3)
    draw.line([(px + 46, base - 26), (px + 52, base - 44)], fill=INK, width=3)
    draw.ellipse([px + 12, base - 50, px + 20, base - 42], fill=INK)
    draw.ellipse([px + 48, base - 50, px + 56, base - 42], fill=INK)

def illo_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(58, 58, 64))
    # tunnel mouth
    draw.pieslice([x + 8, y + 6, x + w - 8, y + h + 60], 180, 360, fill=(24, 24, 28))
    draw.arc([x + 8, y + 6, x + w - 8, y + h + 60], 180, 360, fill=(200, 200, 200), width=5)
    # flames
    cx, cy = x + w // 2, y + h - 34
    for (dx, dy, s, col) in [(-34, -6, 34, (230, 90, 20)), (0, -18, 46, (247, 160, 30)),
                             (30, -4, 30, (230, 90, 20)), (2, -2, 30, (255, 210, 90))]:
        draw.ellipse([cx + dx - s // 2, cy + dy - s, cx + dx + s // 2, cy + dy], fill=col)
    # smoke: soft flattened puffs hugging the top of the arch
    for (sx, sy, rw, rh) in [(x + 34, y + 24, 22, 10), (x + 58, y + 12, 26, 12),
                             (x + w - 48, y + 18, 22, 10)]:
        draw.ellipse([sx - rw, sy - rh, sx + rw, sy + rh], fill=(150, 150, 150))
    # road + dashes
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(40, 40, 44))
    for i in range(5):
        draw.rectangle([x + 12 + i * 32, y + h - 12, x + 30 + i * 32, y + h - 8], fill=(240, 200, 60))

def illo_beirut(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(250, 214, 170))  # dusk sky
    draw.ellipse([x + w - 50, y + 12, x + w - 14, y + 48], fill=(247, 160, 60))
    base = y + h - 16
    # skyline
    for (bx, bw, bh, col) in [(0, 26, 62, (90, 80, 90)), (30, 20, 84, (70, 66, 80)),
                              (56, 30, 56, (100, 92, 96)), (92, 22, 92, (70, 66, 80)),
                              (118, 28, 66, (90, 80, 90))]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=col)
        for wy in range(base - bh + 8, base - 6, 14):
            draw.rectangle([x + bx + 5, wy, x + bx + 10, wy + 7], fill=(247, 220, 120))
    # crowd silhouettes in front, placards held high on sticks
    for i, px in enumerate([14, 44, 74, 104, 128]):
        draw.ellipse([x + px, base - 34, x + px + 12, base - 22], fill=INK)
        draw.rectangle([x + px - 2, base - 22, x + px + 14, base], fill=INK)
        if i % 2 == 0:
            draw.line([(x + px + 6, base - 34), (x + px + 6, base - 54)], fill=INK, width=3)
            draw.rectangle([x + px - 4, base - 54, x + px + 22, base - 42],
                           fill=(251, 246, 234), outline=RED, width=2)

def illo_swim(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(36, 130, 190))  # pool water
    # lane ropes
    for ly in [y + 30, y + h - 30]:
        for i in range(10):
            col = (247, 60, 60) if i % 2 == 0 else (255, 255, 255)
            draw.ellipse([x + 8 + i * 15, ly - 4, x + 20 + i * 15, ly + 4], fill=col)
    # swimmer: body, capped head at the front, one arm reaching forward
    sx, sy = x + w // 2 - 10, y + h // 2
    draw.line([(sx - 30, sy - 2), (sx + 34, sy - 4)], fill=(247, 190, 150), width=13)  # body
    draw.ellipse([sx + 26, sy - 14, sx + 52, sy + 10], fill=(20, 90, 140))   # cap
    draw.line([(sx + 22, sy - 4), (sx + 52, sy - 26)], fill=(247, 190, 150), width=8)  # front arm
    draw.line([(sx - 24, sy + 2), (sx - 44, sy + 22)], fill=(247, 190, 150), width=8)  # back arm
    for (px, py, pr) in [(sx + 54, sy - 30, 4), (sx - 48, sy + 26, 5), (sx - 34, sy - 18, 4)]:
        draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(255, 255, 255))
    # stopwatch
    wx, wy = x + w - 44, y + 12
    draw.ellipse([wx - 16, wy - 14, wx + 16, wy + 16], fill=(251, 246, 234), outline=INK, width=2)
    draw.line([(wx, wy), (wx, wy - 10)], fill=INK, width=2)
    draw.line([(wx, wy), (wx + 8, wy + 4)], fill=INK, width=2)
    draw.text((x + 10, y + h - 24), "3:52.23  •  22.65", font=font(SANS_B, 15), fill=(255, 255, 255))

# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26  # margin
    # outer double border
    d.rectangle([10, 10, W - 10, H - 10], outline=INK, width=2)
    d.rectangle([15, 15, W - 15, H - 15], outline=INK, width=1)

    # ---- masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF, 62)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    hrule(d, M, W - M, 108, 2)
    dl = font(SANS_B, 19)
    d.text((M, 118), "SUNDAY, 6 DECEMBER 2026", font=dl, fill=RED)
    right = "FIVE STORIES  •  ONE PAGE  •  ALL SOURCED"
    d.text((W - M - d.textlength(right, font=dl), 118), right, font=dl, fill=INK)
    hrule(d, M, W - M, 146, 3)
    hrule(d, M, W - M, 150, 1)

    # ---- lead story
    y = 162
    kf = font(SANS_B, 16)
    d.text((M, y), "L E A D   S T O R Y   —   T H E   G A M B I A", font=kf, fill=RED)
    y += 26
    hf = font(SERIF, 37)
    head = "Gambia Votes by Marble as Barrow Seeks a Third Term"
    hl = wrap(d, head, hf, W - 2 * M)
    y = draw_text_block(d, M, y, W - 2 * M, hl, hf, leading=44)
    y += 8
    illo_x, illo_w = M, 400
    illo_y, illo_h = y, 190
    d.rectangle([illo_x, illo_y, illo_x + illo_w, illo_y + illo_h], outline=INK, width=1)
    illo_gambia(d, illo_x + 1, illo_y + 1, illo_w - 2, illo_h - 2)
    tx = illo_x + illo_w + 18
    twd = W - M - tx
    bf = font(SERIF_REG, 19)
    body = ("More than 1.1 million Gambians voted on Saturday in a presidential "
            "election, dropping glass marbles into drums painted in each "
            "candidate's colours — the only marble ballot in the world. "
            "President Adama Barrow, 61, seeks a third five-year term against "
            "six challengers, led by Ousainou Darboe. Polls closed at 5 p.m. "
            "GMT; results are expected on Sunday night.")
    bl = wrap(d, body, bf, twd)
    y2 = draw_text_block(d, tx, illo_y + 2, twd, bl, bf, leading=24)
    sf = font(SANS, 14)
    d.text((tx, illo_y + illo_h - 22), "Source: Reuters, 6 December 2026", font=sf, fill=GREY)
    lead_bottom = illo_y + illo_h
    hrule(d, M, W - M, lead_bottom + 12, 2)

    # ---- small cards
    def card(x, y, w, h, kicker, headline, body, source, illo):
        d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
        iw, ih = 150, h
        d.rectangle([x + 1, y + 1, x + iw, y + h - 1], outline=INK, width=1)
        illo(d, x + 2, y + 2, iw - 3, h - 3)
        tx = x + iw + 12
        twd = x + w - 10 - tx
        d.text((tx, y + 8), kicker, font=font(SANS_B, 13), fill=RED)
        hf2 = font(SERIF, 23)
        hl2 = wrap(d, headline, hf2, twd)
        yy = draw_text_block(d, tx, y + 28, twd, hl2, hf2, leading=27)
        bf2 = font(SERIF_REG, 15)
        bl2 = wrap(d, body, bf2, twd)
        yy = draw_text_block(d, tx, yy + 4, twd, bl2, bf2, leading=19)
        d.text((tx, y + h - 22), source, font=font(SANS, 12), fill=GREY)

    cw = (W - 2 * M - 16) // 2
    row1_y, row_h = lead_bottom + 24, 208
    card(M, row1_y, cw, row_h, "UNITED STATES",
         "Trump Names Waltz as Press Secretary",
         "President Donald Trump has picked UN Ambassador Mike Waltz as his "
         "next White House press secretary, starting 1 January 2027 — the "
         "third senior communications appointment of his second term.",
         "Source: Associated Press, 6 December 2026", illo_whitehouse)
    card(M + cw + 16, row1_y, cw, row_h, "CHINA",
         "26 Killed in Highway Tunnel Fire",
         "A lorry caught fire inside a highway tunnel in Guangdong province, "
         "trapping drivers in smoke and flame. State media said 26 people "
         "were killed in one of China's deadliest road tunnel fires.",
         "Source: Xinhua / state media, 6 December 2026", illo_tunnel)

    row2_y = row1_y + row_h + 14
    card(M, row2_y, cw, row_h, "LEBANON",
         "Hezbollah Vows More Protests in Beirut",
         "Hezbollah leader Naim Qassem vowed a new campaign of protests "
         "against Lebanon's government on Saturday, as supporters blocked "
         "roads in Beirut. A grenade attack injured three soldiers.",
         "Source: Reuters, 6 December 2026", illo_beirut)
    card(M + cw + 16, row2_y, cw, row_h, "SPORT — SWIMMING",
         "Marchand Smashes Medley World Record",
         "France's Léon Marchand shattered the men's 400m medley world "
         "record in 3:52.23 at the world short-course championships. Kate "
         "Douglass broke the 50m freestyle record twice in one day.",
         "Source: Reuters, 6 December 2026", illo_swim)

    # ---- background strip
    by = row2_y + row_h + 14
    bh = 78
    d.rectangle([M, by, W - M, by + bh], fill=LIGHT, outline=INK, width=1)
    d.text((M + 12, by + 8), "STILL DEVELOPING — FIRST REPORTED FRIDAY 4 DECEMBER 2026",
           font=font(SANS_B, 13), fill=RED)
    bf3 = font(SERIF_REG, 15)
    bg = ("A U.S. F-16 went down near the Strait of Hormuz; its pilot ejected "
          "and was rescued by an uncrewed drone boat. The Pentagon treats it "
          "as a likely shootdown. (Wall Street Journal / CBS News)")
    bl3 = wrap(d, bg, bf3, W - 2 * M - 24)
    draw_text_block(d, M + 12, by + 28, W - 2 * M - 24, bl3, bf3, leading=19)

    # ---- footer
    fy = by + bh + 10
    ff = font(SERIF_IT, 14)
    foot = ("Compiled from Reuters, Associated Press and Xinhua/state media reports "
            "of 5–6 December 2026  •  Page date: Sunday 6 December 2026")
    d.text(((W - d.textlength(foot, font=ff)) / 2, fy), foot, font=ff, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")

if __name__ == "__main__":
    main()
