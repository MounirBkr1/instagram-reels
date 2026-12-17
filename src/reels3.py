"""Batch 3: reels 21-30. Usage: python reels3.py N [--preview]"""
import sys, math
from engine import *

def outdoor(d):
    fill_bg(d, (150, 215, 250)); floor(d, 1350, (110, 190, 90))
    ell(d, 900, 640, 80, 80, (255, 230, 90), outline=None)
    for x in (160, 930):
        rect(d, x - 25, 1050, x + 25, 1350, (120, 80, 50)); ell(d, x, 980, 140, 130, (80, 170, 80))

# ---------------- extra props ----------------
def battery(d, cx, cy, sc=1.0, pct=1):
    w, h = 220 * sc, 110 * sc
    rect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, (250, 250, 250), w=8, r=18 * sc)
    rect(d, cx + w / 2, cy - h / 5, cx + w / 2 + 22 * sc, cy + h / 5, INK, outline=None, r=6)
    fw = max(10 * sc, (w - 30 * sc) * pct / 100)
    col = (235, 60, 60) if pct < 20 else (70, 200, 90)
    rect(d, cx - w / 2 + 15 * sc, cy - h / 2 + 15 * sc, cx - w / 2 + 15 * sc + fw, cy + h / 2 - 15 * sc, col, outline=None, r=8)

def outlet(d, x, y):
    rect(d, x - 50, y - 70, x + 50, y + 70, (245, 245, 240), w=6, r=12)
    for dy in (-25, 25):
        rect(d, x - 22, y + dy - 10, x - 12, y + dy + 10, INK, outline=None); rect(d, x + 12, y + dy - 10, x + 22, y + dy + 10, INK, outline=None)

def cake(d, cx, cy, sc=1.0, eaten=0.0):
    rect(d, cx - 200 * sc, cy + 60 * sc, cx + 200 * sc, cy + 90 * sc, (250, 250, 250), w=6, r=12)
    x1 = cx + 170 * sc - eaten * 300 * sc
    rect(d, cx - 170 * sc, cy - 80 * sc, x1, cy + 60 * sc, (150, 90, 60), w=7, r=10)
    rect(d, cx - 170 * sc, cy - 100 * sc, x1, cy - 50 * sc, (255, 170, 200), w=7, r=16)
    if eaten:
        for k in range(4): ell(d, x1 + 20 * sc + k * 35 * sc, cy + 55 * sc - (k % 2) * 10 * sc, 9 * sc, 7 * sc, (130, 75, 45), outline=None)
    else:
        ell(d, cx, cy - 115 * sc, 24 * sc, 24 * sc, (220, 30, 50), w=5)

def crumbs(d, cx, cy, sc=1.0):
    r = 170 * sc
    for (a, b, s) in [(-.35, .5, .07), (.3, .58, .06), (.05, .72, .08), (-.15, .62, .05), (.45, .4, .05)]:
        ell(d, cx + a * r, cy + b * r, s * r, s * r * .8, (130, 75, 45), outline=None)
    ell(d, cx + .28 * r, cy + .35 * r, .12 * r, .08 * r, (255, 170, 200), outline=None)

def fridge_open(d, x0, y0, x1, y1, item=True):
    rect(d, x0, y0, x1, y1, (230, 235, 240), r=20)
    rect(d, x0 + 30, y0 + 30, x1 - 30, y1 - 30, (245, 250, 255), w=5, r=10)
    for k in range(1, 4):
        y = y0 + (y1 - y0) * k / 4; line(d, [(x0 + 30, y), (x1 - 30, y)], (170, 190, 210), 8)
    ell(d, (x0 + x1) / 2, y0 + 60, 50, 14, (255, 250, 200), outline=None)
    if item:  # one lonely ketchup
        bx = (x0 + x1) / 2; by = y0 + (y1 - y0) * 3 / 4 - 10
        rect(d, bx - 30, by - 120, bx + 30, by, (220, 40, 40), w=6, r=14); rect(d, bx - 14, by - 150, bx + 14, by - 118, (250, 250, 250), w=5)
    rect(d, x1, y0, x1 + 90, y1, (215, 220, 230), r=12)  # open door

def chip_bag(d, cx, cy, sc=1.0, wob=0.0):
    poly(d, [(cx - 110 * sc, cy - 150 * sc), (cx + 110 * sc, cy - 150 * sc + wob), (cx + 125 * sc, cy + 150 * sc), (cx - 125 * sc, cy + 150 * sc - wob)], (250, 200, 40), w=7)
    for k in range(6): line(d, [(cx - 110 * sc + k * 44 * sc, cy - 150 * sc), (cx - 105 * sc + k * 44 * sc, cy - 170 * sc)], INK, 5 * sc)
    text_c(d, "CHIPS", cx, cy, int(54 * sc), fill=(230, 50, 40), sw=6)

def suitcase(d, cx, cy, sc=1.0):
    rect(d, cx - 70 * sc, cy - 190 * sc, cx + 70 * sc, cy - 140 * sc, None, w=10, r=16)
    rect(d, cx - 140 * sc, cy - 150 * sc, cx + 140 * sc, cy + 120 * sc, (90, 150, 230), w=8, r=24)
    for sgn in (-1, 1): ell(d, cx + sgn * 90 * sc, cy + 135 * sc, 20 * sc, 20 * sc, INK, outline=None)

def checkout(d, x, y, screen_col, txt, tsz=44):
    rect(d, x - 170, y, x + 170, y + 560, (120, 125, 140), r=20)
    rect(d, x - 210, y + 300, x + 210, y + 360, (90, 95, 110), r=10)
    rect(d, x - 150, y - 300, x + 150, y - 20, (40, 40, 50), r=20)
    rect(d, x - 130, y - 280, x + 130, y - 40, screen_col, outline=None, r=10)
    text_c(d, txt, x, y - 160, tsz, fill=WHITE, sw=5)

def store(d):
    fill_bg(d, (235, 240, 245)); floor(d, 1400, (200, 205, 215))
    for k in range(3):
        y = 480 + k * 230; rect(d, 0, y, W, y + 30, (180, 140, 100), outline=None)
        for i in range(9):
            c = [(230, 80, 80), (80, 160, 230), (250, 200, 60), (120, 200, 120)][(i + k) % 4]
            rect(d, 30 + i * 118, y - 110, 110 + i * 118, y, c, w=5, r=6)

def elevator(d, floor_n):
    fill_bg(d, (185, 190, 200))
    for x in (0, 360, 720): rect(d, x + 20, 380, x + 340, 1380, (200, 205, 215), w=5, r=10)
    floor(d, 1380, (120, 110, 105))
    rect(d, 400, 170, 680, 330, (25, 25, 30), r=16)
    text_c(d, f"{floor_n}", 540, 250, 110, fill=(255, 80, 60), stroke=None)
    rect(d, 960, 700, 1040, 1000, (160, 165, 175), w=5, r=10)
    for k in range(4): ell(d, 1000, 740 + k * 70, 18, 18, (250, 250, 240), w=4)

def kitchen_night(d):
    fill_bg(d, (45, 50, 90)); floor(d, 1350, (35, 30, 55))
    rect(d, 650, 450, 1000, 1350, (70, 80, 110), r=20); line(d, [(650, 800), (1000, 800)], INK, 6)
    ell(d, 950, 170, 55, 55, (250, 245, 190), outline=None)

def video_tiles(d, t, bear_on=True):
    fill_bg(d, (30, 32, 40))
    tiles = [(40, 260, 530, 900), (550, 260, 1040, 900), (40, 920, 530, 1560), (550, 920, 1040, 1560)]
    cols = [(80, 120, 200), (200, 120, 80), (110, 170, 110), (170, 110, 170)]
    names = ["Boss", "Sam", "Lee", "Bear"]
    for i, (x0, y0, x1, y1) in enumerate(tiles):
        if i == 3 and not bear_on:
            rect(d, x0, y0, x1, y1, (15, 15, 20), w=5, r=20); ell(d, (x0 + x1) / 2, (y0 + y1) / 2, 90, 90, (90, 70, 50))
            text_c(d, "B", (x0 + x1) / 2, (y0 + y1) / 2, 90, stroke=None)
        else:
            rect(d, x0, y0, x1, y1, cols[i], w=5, r=20)
            if i == 3:
                head(d, (x0 + x1) / 2, (y0 + y1) / 2 + 40 + 10 * abs(math.sin(t * 5)), .85, "bear", eyes="happy", mouth="grin", t=t)
            else:
                ell(d, (x0 + x1) / 2, (y0 + y1) / 2 - 40, 80, 80, (240, 200, 170)); ell(d, (x0 + x1) / 2, y1 - 40, 170, 110, (60, 60, 70))
        rect(d, x0 + 20, y1 - 80, x0 + 20 + 30 * len(names[i]) + 30, y1 - 20, (0, 0, 0), outline=None, r=10)
        text_c(d, names[i], x0 + 35 + 15 * len(names[i]), y1 - 50, 40, stroke=None)

# ---------------- R21 penguin 1% battery ----------------
def r21(d, img, t):
    if t < 7:
        bedroom(d, night=False)
        char(d, 400, 900, .95, "penguin", eyes="open" if t < 3 else "huge", mouth="flat" if t < 3 else "frown", t=t, look=1)
        phone(d, 820, 1250, .9, glow=False, screen=(250, 250, 250)); battery(d, 820, 1250, .55, 1)
        caption(d, t, "When your phone\nhits 1%", .15, sz=96)
        if t > 3: text_c(d, "LOW BATTERY", 820, 1500, 56, fill=(255, 90, 90), scale=pop(t, 3))
    elif t < 15:
        rays(d, t, (230, 60, 60), (250, 110, 70))
        x = 540 + 280 * math.sin((t - 7) * 3.2)
        speed(d, x + 420, 1050)
        char(d, x, 980, 1.0, "penguin", eyes="huge", mouth="scream", frazzle=1, t=t)
        caption(d, t, "WHERE IS\nMY CHARGER?!", 7.05, y=300, sz=120, fill=YEL)
        return 10 * math.sin(t * 60) * max(0, 1 - (t - 7))
    else:
        bedroom(d, night=t >= 22); outlet(d, 980, 1450)
        line(d, [(980, 1470), (940, 1540), (900, 1560)], INK, 10)
        head(d, 600, 1530, .8, "penguin", eyes="tired" if t < 22 else "happy", mouth="flat" if t < 22 else "smirk", t=t, look=1)
        phone(d, 880, 1680, .55, glow=False, screen=(250, 250, 250)); battery(d, 880, 1680, .35, 1 if t < 22 else 2)
        if t < 22:
            caption(d, t, "Found it.\nCable: 30 cm.", 15.1, y=330, sz=96)
            bubble(d, "This is my\nhome now.", 420, 1060, (560, 1340), sz=64)
        else:
            caption(d, t, "1 hour later:\n2%", 22.05, y=330, sz=110, fill=YEL)
            zzz(d, t, 680, 1330)
        end_card(d, t, "Tag someone always on 1%", 26.5)

def a21(m):
    music(m, 0, 3, .12, bpm=110, style=2)
    m.add(sfx("pop"), .15, .5); m.add(sfx("slide_down", 1.0), 3, .6); m.add(sfx("notify"), 3, .7)
    m.add(sfx("gasp"), 6.6, .7); m.add(sfx("scream", 2), 7.05, .6); music(m, 7, 15, .18, bpm=176, style=0)
    for k in range(10): m.add(sfx("whoosh", .4), 7.3 + k * .78, .6)
    m.add(sfx("bonk"), 15, .7); m.add(sfx("pop"), 15.1, .5); m.add(sfx("sadtrombone"), 17.5, .5)
    m.add(sfx("snore", 3), 22.5, .4); m.add(sfx("ding"), 22.05, .5); m.add(sfx("rimshot"), 24, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R22 dog who ate the cake ----------------
def r22(d, img, t):
    kitchen(d)
    if t < 8:
        rect(d, 0, 1150, 620, 1230, (170, 110, 70)); cake(d, 310, 1050, 1.0, eaten=.55)
        caption(d, t, "Mom: 'WHO ATE\nTHE CAKE?!'", .15, sz=96)
        if t > 3: text_c(d, "*half the cake\nis gone*", 310, 1420, 66, fill=YEL, scale=pop(t, 3))
    elif t < 16:
        char(d, 540, 950, 1.0, "dog", eyes="open", mouth="smirk", t=t, look=1 if int(t * 1.2) % 2 else -1)
        crumbs(d, 540, 950, 1.0)
        caption(d, t, "Me:", 8.1, y=260, sz=100, fill=YEL)
        if t > 9: bubble(d, "Wasn't me.", 540, 520, (520, 700), sz=72)
    elif t < 22:
        rays(d, t, (255, 170, 200), (255, 200, 220))
        head(d, 540, 1000, 1.7, "dog", eyes="huge", mouth="flat", t=t)
        crumbs(d, 540, 1000, 1.7); ell(d, 430, 1080, 50, 30, (255, 170, 200), outline=None); ell(d, 650, 930, 40, 26, (255, 170, 200), outline=None)
        caption(d, t, "*frosting on\nmy whole face*", 16.05, y=330, sz=100)
        return 8 * math.sin(t * 50) * max(0, 1 - (t - 16))
    else:
        char(d, 540, 950, 1.0, "dog", eyes="happy", mouth="chew", t=t)
        crumbs(d, 540, 950, 1.0)
        caption(d, t, "Still wasn't me.", 22.1, y=330, sz=100, fill=YEL)
        end_card(d, t, "Tag the cake thief", 26.5)

def a22(m):
    music(m, 8, 16, .12, bpm=96, style=2); music(m, 22, 30, .14, bpm=128, style=1)
    m.add(sfx("pop"), .15, .5); m.add(sfx("gasp"), .4, .5); m.add(sfx("ding"), 3, .5)
    m.add(sfx("pop"), 8.1, .5); m.add(sfx("squeak"), 9, .5); m.add(sfx("crickets", 4), 11, .5)
    m.add(sfx("bonk"), 16, .7); m.add(sfx("drumroll", 5.5), 16.2, .3)
    m.add(sfx("crunch"), 22.2, .7); m.add(sfx("crunch"), 23, .7); m.add(sfx("rimshot"), 24.2, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R23 frog fridge visits ----------------
def r23(d, img, t):
    if t < 20:
        kitchen(d)
        visit = 1 if t < 9 else 2 + int((t - 9) / 1.3)
        is_open = t < 9 or ((t - 9) % 1.3) > .35
        if is_open: fridge_open(d, 620, 450, 940, 1300)
        tired = min(1, max(0, (t - 9) / 9))
        char(d, 300, 960, .85, "frog", eyes="open" if tired < .3 else ("annoyed" if tired < .7 else "tired"), mouth="flat" if tired < .7 else "frown", t=t, look=1)
        if t < 9: caption(d, t, "Checking the fridge", .15, y=280, sz=86)
        else: caption(d, t, "*5 minutes later*", 9.05, y=280, sz=86, fill=YEL)
        text_c(d, f"Visit #{visit}", 540, 1620, 100, fill=WHITE, scale=pop(t, 9 + (visit - 2) * 1.3) if t >= 9 else 1)
    elif t < 25:
        rays(d, t, (110, 200, 90), (150, 225, 120))
        char(d, 540, 1000, 1.15, "frog", eyes="sparkle", mouth="grin", t=t)
        caption(d, t, "Maybe new food\nspawned this time?", 20.05, y=320, sz=90)
        stars(d, 540, 640, t)
    else:
        kitchen(d); fridge_open(d, 620, 450, 940, 1300)
        char(d, 300, 960, .85, "frog", eyes="sad", mouth="wobble", t=t, look=1)
        caption(d, t, "It did not.", 25.05, y=280, sz=110, fill=YEL)
        end_card(d, t, "Tag your fridge visitor", 26.8)

def a23(m):
    music(m, 0, 9, .12, bpm=104, style=2); m.add(sfx("pop"), .15, .5)
    t = 9.0
    while t < 20: m.add(sfx("whoosh", .3), t, .6); m.add(sfx("bonk")[:3000], t + .3, .35); m.add(sfx("pop"), t + .35, .4); t += 1.3
    m.add(sfx("slide_up", .8), 19.4, .5); music(m, 20, 25, .18, bpm=150, style=1); m.add(sfx("ding"), 20.1, .6)
    m.add(sfx("sadtrombone"), 25, .7); m.add(sfx("pop"), 26.8, .5)

# ---------------- R24 bear camera off ----------------
def r24(d, img, t):
    if t < 7:
        video_tiles(d, t, True)
        caption(d, t, "Online meeting,\ncamera ON:", .15, y=130, sz=72, fill=YEL)
        if t > 2: text_c(d, "*nods professionally*", 540, 1720, 66, scale=pop(t, 2))
    elif t < 10:
        video_tiles(d, t, False)
        caption(d, t, "Camera OFF:", 7.05, y=130, sz=90, fill=YEL)
    elif t < 18:
        bedroom(d, night=False); bed(d); blanket(d, 3 * math.sin(t * 2), (200, 120, 80))
        head(d, 300, 1030, .95, "bear", eyes="happy", mouth="chew", t=t)
        chip_bag(d, 700, 1250, .7, wob=10 * math.sin(t * 8)); pizza(d, 560, 1400, .5)
        caption(d, t, "Camera OFF:", 10.05, y=330, sz=96, fill=YEL)
        if t > 13: text_c(d, "*still in pajamas*", 540, 1720, 70, scale=pop(t, 13))
    elif t < 24:
        rays(d, t, (200, 50, 50), (240, 90, 70))
        char(d, 540, 1050, 1.15, "bear", eyes="huge", mouth="scream", frazzle=1, t=t)
        bubble(d, "Bear, what do\nYOU think?", 540, 380, (540, 600), sz=72)
        caption(d, t, "BOSS:", 18.05, y=180, sz=90, fill=YEL)
        return 12 * math.sin(t * 60) * max(0, 1 - (t - 18))
    else:
        bedroom(d, night=False); bed(d); blanket(d, 0, (200, 120, 80))
        head(d, 300, 1030, .95, "bear", eyes="tired", mouth="wobble", t=t)
        bubble(d, "Sorry, my mic\nwasn't working", 600, 600, (360, 840), sz=60)
        end_card(d, t, "Tag your camera-off friend", 26.8)

def a24(m):
    music(m, 0, 7, .1, bpm=100, style=2); m.add(sfx("pop"), .15, .5); m.add(sfx("pop"), 2, .4)
    m.add(sfx("slide_down", .6), 7, .6); m.add(sfx("pop"), 10.05, .5); music(m, 10, 18, .15, bpm=120, style=1)
    for k in range(8): m.add(sfx("crunch"), 10.5 + k, .5)
    m.add(sfx("notify"), 17.9, .8); m.add(sfx("bonk"), 18.05, .7); m.add(sfx("scream", 2), 18.2, .6)
    m.add(sfx("crickets", 2.5), 24.1, .6); m.add(sfx("rimshot"), 25.5, .6); m.add(sfx("pop"), 26.8, .5)

# ---------------- R25 pig group photo ----------------
def r25(d, img, t):
    if t < 8:
        outdoor(d)
        for x, k in ((230, "panda"), (540, "pig"), (850, "fox")):
            char(d, x, 1050, .6, k, eyes="happy" if k != "pig" else "open", mouth="grin", t=t)
        rect(d, 60, 540, 1020, 1650, None, outline=WHITE, w=10, r=40)
        caption(d, t, "Group photo time", .15, y=330, sz=90)
        for i, n in enumerate("321"):
            ts = 4 + i
            if ts <= t < ts + 1: text_c(d, n, 540, 1450, 200, fill=YEL, scale=pop(t, ts))
        if 7 <= t < 7.2: fill_bg(d, (255, 255, 255))
    elif t < 17:
        fill_bg(d, (40, 40, 50))
        rect(d, 80, 440, 1000, 1560, (250, 250, 250), w=8, r=10)
        rect(d, 120, 480, 960, 1360, (150, 215, 250), outline=None)
        rect(d, 120, 1200, 960, 1360, (110, 190, 90), outline=None)
        head(d, 290, 950, .62, "panda", eyes="sparkle", mouth="grin", t=0, blush=True)
        head(d, 790, 950, .62, "fox", eyes="sparkle", mouth="grin", t=0)
        head(d, 540, 950, .62, "pig", eyes="closed", mouth="scream", t=0)
        text_c(d, "ACHOO", 540, 700, 70, fill=WHITE)
        caption(d, t, "The photo:", 7.9, y=300, sz=100, fill=YEL)
        if t > 11: text_c(d, "Them: perfect.\nMe: mid-sneeze.", 540, 1700, 72, scale=pop(t, 11))
    elif t < 23:
        outdoor(d)
        char(d, 540, 1000, 1.0, "panda", eyes="sparkle", mouth="grin", t=t)
        phone(d, 840, 1250, .7, glow=True, screen=(255, 140, 200), txt="POSTED", tsz=30)
        bubble(d, "We look SO\ngood!! Posting!", 540, 450, (520, 700), sz=66)
        caption(d, t, "My friend:", 17.05, y=230, sz=90, fill=YEL)
    else:
        rays(d, t, (250, 140, 170), (255, 180, 200))
        char(d, 540, 1000, 1.25, "pig", eyes="huge", mouth="scream", frazzle=1.1, t=t)
        caption(d, t, "DELETE IT.\nRIGHT. NOW.", 23.05, y=330, sz=120, fill=YEL)
        end_card(d, t, "Tag who posts the bad photos", 27)
        return 12 * math.sin(t * 60) * max(0, 1 - (t - 23))

def a25(m):
    music(m, 0, 4, .14, bpm=130, style=1); m.add(sfx("pop"), .15, .5)
    for i in range(3): m.add(sfx("tick", .3)[:3000], 4 + i, 1.0)
    m.add(sfx("whoosh", .3), 6.9, .6); m.add(sfx("ding"), 7, .6); m.add(sfx("pop"), 7.9, .5)
    m.add(sfx("scream", .6), 8.2, .3); m.add(sfx("crickets", 2.5), 8.5, .5); m.add(sfx("bonk"), 11, .6)
    music(m, 17, 23, .14, bpm=140, style=0); m.add(sfx("notify"), 17.05, .8); m.add(sfx("boing"), 19, .4)
    m.add(sfx("gasp"), 22.6, .7); m.add(sfx("scream", 2.2), 23.05, .6); m.add(sfx("rimshot"), 25.5, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R26 fox quiet snack ----------------
def r26(d, img, t):
    if t < 8:
        kitchen_night(d)
        tip = 20 * abs(math.sin(t * 3))
        char(d, 420, 900 - tip, .9, "fox", eyes="annoyed", mouth="flat", t=t, look=1)
        chip_bag(d, 640, 1260 - tip, .55)
        caption(d, t, "Opening a snack\nQUIETLY at 2 AM", .15, y=300, sz=86)
        if t > 3: bubble(d, "shhh...", 760, 620, (560, 760), sz=60)
    elif t < 15:
        rays(d, t, (250, 200, 40), (255, 225, 90))
        chip_bag(d, 540, 1050, 2.0, wob=40 * math.sin(t * 25))
        words = [("CRINKLE", 240, 380, 8.2), ("CRUNCH", 820, 600, 9.4), ("CRINKLE", 260, 1600, 10.6), ("CRACKLE", 800, 1720, 11.8), ("CRINKLE", 540, 300, 13)]
        for w, x, y, ts in words:
            if t >= ts: text_c(d, w, x, y, 100, fill=WHITE, scale=pop(t, ts))
        return 10 * math.sin(t * 70)
    elif t < 22:
        fill_bg(d, (30, 30, 50)); floor(d, 1350, (25, 20, 40))
        rect(d, 380, 350, 700, 1350, (255, 240, 170), r=8)
        ell(d, 540, 800, 120, 130, (40, 30, 60), outline=None); ell(d, 540, 1100, 170, 260, (40, 30, 60), outline=None)
        caption(d, t, "*Mom's door opens*", 15.05, y=220, sz=80, fill=YEL)
        bubble(d, "WHO IS THERE?!", 540, 1560, None, sz=80)
        return 6 * math.sin(t * 50) * max(0, 1 - (t - 15))
    else:
        kitchen_night(d)
        head(d, 660, 820, .7, "fox", eyes="huge", mouth="flat", t=t, look=-1)
        rect(d, 650, 450, 1000, 1350, (70, 80, 110), r=20); line(d, [(650, 800), (1000, 800)], INK, 6)
        caption(d, t, "*becomes one\nwith the fridge*", 22.05, y=300, sz=90)
        end_card(d, t, "Tag your midnight snacker", 26.8)

def a26(m):
    m.add(sfx("pop"), .15, .3)
    for k in range(10): m.add(sfx("tick", .3)[:2000], .8 + k * .7, .6)
    m.add(sfx("whoosh", .5), 3, .3)
    for ts in (8.2, 9.4, 10.6, 11.8, 13):
        m.add(sfx("crunch"), ts, 1.0); m.add(sfx("crunch"), ts + .5, .8)
    m.add(sfx("slide_up", .5), 15, .5); m.add(sfx("bonk"), 15.2, .8); m.add(sfx("gasp"), 15.6, .6)
    m.add(sfx("whoosh", .5), 22, .7); m.add(sfx("crickets", 3), 22.5, .6); m.add(sfx("rimshot"), 25.2, .6); m.add(sfx("pop"), 26.8, .5)

# ---------------- R27 bunny cancelled plans ----------------
def r27(d, img, t):
    if t < 7:
        bedroom(d, night=False)
        char(d, 540, 1000, .95, "bunny", eyes="tired", mouth="frown", t=t)
        caption(d, t, "Getting ready for\nplans I didn't\nwant to go to", .15, y=330, sz=78)
    elif t < 12:
        fill_bg(d, (235, 240, 250))
        rect(d, 90, 520, 990, 1380, (30, 30, 40), r=60); rect(d, 130, 560, 950, 1340, WHITE, outline=None, r=40)
        rect(d, 170, 700, 900, 980, (225, 228, 235), w=4, r=40)
        text_c(d, "so sorry... can we\ncancel tonight?", 535, 840, 56, fill=INK, stroke=None)
        caption(d, t, "*they text*", 7.05, y=330, sz=90, fill=YEL)
        head(d, 540, 1600, .55, "bunny", eyes="huge", mouth="flat", t=t)
    elif t < 17:
        bedroom(d, night=False)
        char(d, 540, 1050, .95, "bunny", eyes="sad", mouth="wobble", t=t)
        caption(d, t, "Me, texting back:", 12.05, y=250, sz=86, fill=YEL)
        bubble(d, "Oh no, that's so\nsad... it's fine", 540, 520, (540, 700), sz=62)
    else:
        party(d, t)
        bounce = 40 * abs(math.sin(t * 5))
        char(d, 540, 960 - bounce, 1.05, "bunny", eyes="sparkle", mouth="grin", t=t, blush=True)
        hearts(d, 540, 600, t)
        caption(d, t, "Me, in real life:", 17.05, y=250, sz=90, fill=YEL)
        if t > 20: text_c(d, "PAJAMAS ON", 280, 1600, 64, scale=pop(t, 20))
        if t > 22: text_c(d, "SNACKS READY", 790, 1600, 64, fill=YEL, scale=pop(t, 22))
        end_card(d, t, "Tag your plan-canceller", 26.5)

def a27(m):
    music(m, 0, 7, .1, bpm=92, style=2); m.add(sfx("pop"), .15, .5); m.add(sfx("sadtrombone"), 3.5, .4)
    m.add(sfx("notify"), 7, .8); m.add(sfx("gasp"), 8.5, .6)
    m.add(sfx("pop"), 12.05, .5); m.add(sfx("tick", 2), 13, .5)
    m.add(sfx("slide_up", .8), 16.4, .6); music(m, 17, 30, .2, bpm=160, style=1)
    m.add(sfx("boing"), 20, .5); m.add(sfx("boing"), 22, .5); m.add(sfx("pop"), 26.5, .5)

# ---------------- R28 panda texts boss "love you" ----------------
def r28(d, img, t):
    if t < 8:
        office(d, "WORK"); body(d, 470, 1270, 1.0, "panda"); desk(d)
        head(d, 470, 990, 1.0, "panda", eyes="open", mouth="smirk", t=t, look=1)
        phone(d, 760, 1200, .75, glow=False, screen=(250, 250, 250), txt="Thanks for\nthe update!" + (" Love\nyou" if t > 4 else ""), tsz=26)
        caption(d, t, "Texting my boss", .15, y=300, sz=96)
        if t > 4: text_c(d, "*autopilot*", 760, 1500, 60, fill=YEL, scale=pop(t, 4))
    elif t < 12:
        fill_bg(d, (235, 240, 250))
        rect(d, 90, 420, 990, 1500, (30, 30, 40), r=60); rect(d, 130, 460, 950, 1460, WHITE, outline=None, r=40)
        rect(d, 360, 800, 910, 1060, (60, 140, 250), outline=None, r=40)
        text_c(d, "Thanks for the\nupdate! Love you", 635, 930, 48, fill=WHITE, stroke=None)
        if t > 9.5: text_c(d, "Delivered", 790, 1110, 40, fill=(120, 120, 130), stroke=None)
        caption(d, t, "SENT.", 8.05, y=280, sz=120, fill=YEL)
    elif t < 20:
        rays(d, t, (60, 60, 70), (90, 90, 100))
        char(d, 540, 1050, 1.2, "panda", eyes="huge", mouth="scream", frazzle=1.2, t=t)
        caption(d, t, "NO NO NO NO", 12.05, y=300, sz=120, fill=YEL)
        if t > 15: text_c(d, "Read 9:41 AM", 540, 470, 64, fill=WHITE, scale=pop(t, 15))
        return 12 * math.sin(t * 60) * max(0, 1 - (t - 12) / 2)
    else:
        outdoor(d)
        k = ease((t - 20) / 6); x = 820 - 520 * k
        speed(d, x + 520, 1150, 5)
        char(d, x, 980, .85, "panda", eyes="annoyed", mouth="flat", t=t, look=-1)
        suitcase(d, x - 260, 1360, .7)
        caption(d, t, "Moving to a new\ncountry. Bye.", 20.05, y=300, sz=96)
        end_card(d, t, "Tag someone who'd do this", 27)

def a28(m):
    music(m, 0, 8, .12, bpm=112, style=2); m.add(sfx("pop"), .15, .5)
    for k in range(14): m.add(sfx("tick", .3)[:1500], 1 + k * .25, .6)
    m.add(sfx("whoosh", .3), 8, .7); m.add(sfx("notify"), 8.05, .7); m.add(sfx("ding"), 9.5, .4)
    m.add(sfx("bonk"), 12, .7); m.add(sfx("scream", 2.4), 12.1, .6); m.add(sfx("notify"), 15, .8); m.add(sfx("gasp"), 15.5, .7)
    music(m, 20, 30, .16, bpm=150, style=0); m.add(sfx("whoosh", 1), 20.1, .8); m.add(sfx("rimshot"), 24.5, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R29 cat elevator stranger ----------------
def r29(d, img, t):
    if t < 22:
        fl = 1 if t < 5 else min(9, 1 + int((t - 5) / 1.9))
        elevator(d, fl)
        stranger_eyes = "open" if t < 15 else "annoyed"
        char(d, 300, 900, .8, "cat", eyes="open", mouth="flat", t=t, look=(1 if int(t * .8) % 2 else -1) if 5 < t < 15 else 0)
        char(d, 780, 900, .8, "graycat", eyes=stranger_eyes, mouth="flat", t=t)
        if t < 5: caption(d, t, "Elevator with\na stranger", .15, y=1700, sz=86)
        elif t < 15: caption(d, t, "*awkward silence*", 5.05, y=1700, sz=86, fill=YEL)
        else:
            bubble(d, "So... elevators,\nhuh?", 360, 500, (320, 680), sz=56)
            caption(d, t, "Why did I say that", 17, y=1700, sz=80, fill=YEL)
    else:
        rays(d, t, (100, 110, 140), (130, 140, 170))
        char(d, 540, 980, 1.15, "cat", eyes="tired", mouth="wobble", t=t)
        caption(d, t, "Longest 30 seconds\nof my life", 22.05, y=330, sz=90)
        end_card(d, t, "Tag your awkward twin", 26.5)

def a29(m):
    music(m, 0, 5, .1, bpm=90, style=2); m.add(sfx("pop"), .15, .5)
    for k in range(9): m.add(sfx("ding", .4)[:SR // 3], 5 + k * 1.9, .25)
    m.add(sfx("crickets", 9.5), 5.2, .6); m.add(sfx("squeak"), 15, .5); m.add(sfx("crickets", 4), 16, .6)
    m.add(sfx("sadtrombone"), 18.5, .5); m.add(sfx("ding"), 21.8, .6); music(m, 22, 30, .12, bpm=100, style=1)
    m.add(sfx("rimshot"), 24.3, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R30 duck self-checkout ----------------
def r30(d, img, t):
    store(d)
    if t < 7:
        char(d, 330, 980, .85, "duck", eyes="happy", mouth="grin", t=t)
        checkout(d, 820, 1050, (60, 140, 230), "SCAN\nITEM")
        caption(d, t, "Me using\nself-checkout", .15, y=260, sz=90)
    elif t < 17:
        blink = int((t - 7) * 2) % 2 == 0
        char(d, 330, 980, .85, "duck", eyes="annoyed" if t < 12 else "huge", mouth="flat" if t < 12 else "wobble", t=t, look=1)
        checkout(d, 820, 1050, (230, 50, 50) if blink else (150, 30, 30), "UNEXPECTED\nITEM IN\nBAGGING\nAREA", 34)
        caption(d, t, "*did nothing wrong*", 7.05, y=260, sz=80, fill=YEL)
        if t > 12: text_c(d, "x7", 820, 1700, 110, fill=WHITE, scale=pop(t, 12))
    elif t < 23:
        rays(d, t, (230, 60, 60), (250, 110, 70))
        char(d, 540, 1050, 1.2, "duck", eyes="huge", mouth="scream", frazzle=1.2, t=t, blush=True)
        caption(d, t, "EVERYONE IS\nLOOKING AT ME", 17.05, y=300, sz=110, fill=YEL)
        return 12 * math.sin(t * 60) * max(0, 1 - (t - 17))
    else:
        char(d, 250, 980, .75, "duck", eyes="tired", mouth="flat", t=t, look=1)
        char(d, 560, 1000, .7, "dog", eyes="happy", mouth="smirk", t=t)
        checkout(d, 870, 1050, (60, 180, 90), "THANK\nYOU!")
        caption(d, t, "*staff taps it once*", 23.05, y=260, sz=80)
        end_card(d, t, "Tag a self-checkout victim", 27)

def a30(m):
    music(m, 0, 7, .12, bpm=120, style=1); m.add(sfx("pop"), .15, .5); m.add(sfx("ding", .3), 3, .4)
    t = 7.0
    while t < 17: m.add(sfx("alarm", .35), t, .5); t += 1.4
    m.add(sfx("gasp"), 12, .6); m.add(sfx("pop"), 12, .5)
    m.add(sfx("scream", 2), 17.05, .6); m.add(sfx("drumroll", 5.5), 17.3, .3)
    m.add(sfx("pop"), 23.05, .5); m.add(sfx("ding"), 23.6, .7); m.add(sfx("rimshot"), 24.6, .6); m.add(sfx("pop"), 27, .5)

REELS = {
    21: (r21, a21, "penguin-1-percent-battery", 7.5), 22: (r22, a22, "dog-who-ate-the-cake", 17),
    23: (r23, a23, "frog-fridge-visits", 25.5), 24: (r24, a24, "bear-camera-off", 19),
    25: (r25, a25, "pig-group-photo", 23.6), 26: (r26, a26, "fox-quiet-snack", 9),
    27: (r27, a27, "bunny-cancelled-plans", 21), 28: (r28, a28, "panda-love-you-boss", 15.6),
    29: (r29, a29, "cat-elevator-stranger", 18), 30: (r30, a30, "duck-self-checkout", 18),
}

if __name__ == "__main__":
    n = int(sys.argv[1]); fr, au, slug, cov = REELS[n]
    m = Mix(30.0, seed=n); au(m)
    out = f"out/reel-{n:02d}-{slug}"
    if "--preview" in sys.argv:
        render(fr, m, out, preview=[0.5, 3.5, 6, 8.5, 11, 13.5, 16, 18.5, 21, 23.5, 26, 28.5])
    else:
        render(fr, m, out, cover_t=cov)
