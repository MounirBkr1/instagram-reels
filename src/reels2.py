import sys, math
from engine import *

def floor_rect(d): rect(d, 0, 1280, W, 1360, (230, 230, 235)); rect(d, 0, 1360, W, 1920, (200, 170, 140))

def box(d, cx, cy, sc=1.0, label=None):
    rect(d, cx - 150 * sc, cy - 110 * sc, cx + 150 * sc, cy + 110 * sc, (205, 160, 100), r=8)
    rect(d, cx - 25 * sc, cy - 110 * sc, cx + 25 * sc, cy + 110 * sc, (230, 200, 140), w=4)
    if label: text_c(d, label, cx, cy + 50 * sc, int(40 * sc), fill=INK, stroke=None)

def wifi(d, cx, cy, on=True, sc=1.0):
    c = (60, 200, 90) if on else (200, 60, 60)
    for i, rr in enumerate([150, 100, 50]):
        arc(d, cx, cy, rr * sc, rr * sc, 225, 315, c, 22 * sc)
    ell(d, cx, cy - 5, 16 * sc, 16 * sc, c, outline=None)
    if not on: line(d, [(cx - 170 * sc, cy - 170 * sc), (cx + 170 * sc, cy + 20 * sc)], (200, 60, 60), 16 * sc)

def dumbbell(d, cx, cy, sc=1.0):
    rect(d, cx - 160 * sc, cy - 12 * sc, cx + 160 * sc, cy + 12 * sc, (120, 120, 130), w=5)
    for sgn in (-1, 1):
        rect(d, cx + sgn * 160 * sc - 30 * sc, cy - 70 * sc, cx + sgn * 160 * sc + 30 * sc, cy + 70 * sc, (60, 60, 70), r=10)

def gym(d):
    fill_bg(d, (200, 210, 225)); floor(d, 1350, (90, 90, 100))
    rect(d, 100, 400, 980, 520, (230, 80, 80), r=10); text_c(d, "GYM", 540, 460, 90, stroke=None)

def outdoor(d):
    fill_bg(d, (150, 215, 250)); floor(d, 1350, (110, 190, 90))
    ell(d, 850, 350, 90, 90, (255, 230, 90), outline=None)
    for x in (160, 930):
        rect(d, x - 25, 1050, x + 25, 1350, (120, 80, 50)); ell(d, x, 980, 140, 130, (80, 170, 80))

def restaurant(d):
    fill_bg(d, (120, 40, 50)); floor(d, 1350, (90, 60, 40))
    for x in (200, 540, 880): ell(d, x, 380, 50, 50, (255, 220, 140), outline=None); line(d, [(x, 0), (x, 330)], (60, 30, 30), 4)
    rect(d, 0, 1260, W, 1340, (250, 250, 250))

def mess(d, t):
    cols = [(230, 80, 80), (80, 160, 230), (240, 200, 60), (120, 200, 120), (200, 120, 220)]
    for i in range(14):
        x = 80 + (i * 173) % 920; y = 1380 + (i * 97) % 420
        rect(d, x, y, x + 120, y + 60, cols[i % 5], r=8)

def map_ui(d, t, k):
    fill_bg(d, (225, 235, 225))
    for i in range(0, W, 180): line(d, [(i, 0), (i + 300, H)], (250, 250, 250), 30)
    for j in range(0, H, 220): line(d, [(0, j), (W, j + 120)], (250, 250, 250), 30)
    line(d, [(160, 1500), (400, 1100), (700, 1050), (880, 600)], (60, 130, 240), 16)
    px, py = 880, 600
    ell(d, px, py, 40, 40, (240, 70, 70))
    x = 160 + 240 * k; y = 1500 - 400 * k
    rect(d, x - 45, y - 30, x + 45, y + 30, (250, 200, 60), r=10)

# ---------------- R11 fox 2am shopping ----------------
def r11(d, img, t):
    if t < 12:
        bedroom(d); bed(d); nightstand(d); blanket(d, 4 * math.sin(t * 2), (200, 110, 90))
        head(d, 300, 1030, .95, "fox", eyes="sparkle", mouth="grin", t=t)
        phone(d, 540, 1150, .7, glow=True, screen=(255, 210, 120), txt="ADD\nTO\nCART", tsz=32)
        caption(d, t, "Me at 2 AM:\n'just looking'", .15, sz=90)
        n = int(max(0, t - 3) * 1.6)
        if t >= 3: text_c(d, f"Cart: {n} items", 760, 660, 64, fill=YEL, scale=pop(t, 3))
    elif t < 20:
        fill_bg(d, (240, 225, 200)); floor(d, 1350, (170, 130, 90))
        rect(d, 700, 500, 1000, 1350, (140, 90, 60), r=10); ell(d, 740, 950, 14, 14, (240, 200, 80))
        k = ease((t - 12) / 1.2)
        for i in range(5): box(d, 300 + (i % 3) * 140, 1260 - (i // 3) * 200 - (1 - k) * 600 * (i + 1) / 5, .7)
        caption(d, t, "*3 days later*", 12.1, sz=90, fill=YEL)
        if t > 14: text_c(d, "DING DONG", 760, 420, 90, fill=WHITE, scale=pop(t, 14))
    else:
        rays(d, t, (240, 120, 60), (250, 160, 90))
        char(d, 540, 980, 1.2, "fox", eyes="huge", mouth="scream", t=t)
        caption(d, t, "I don't remember\nordering ANY of this", 20.1, sz=86)
        end_card(d, t, "Tag your 2 AM shopper", 26.5)
        return 12 * math.sin(t * 60) * max(0, 1 - (t - 20))

def a11(m):
    music(m, 0, 12, .12, bpm=118, style=1); music(m, 20, 30, .14, bpm=140, style=0)
    m.add(sfx("pop"), .15, .5)
    for k in range(13): m.add(sfx("ding", 1.0)[:SR // 4], 3 + k / 1.6, .35)
    m.add(sfx("pop"), 12.1, .5)
    for k in range(5): m.add(sfx("bonk"), 12.2 + k * .22, .5)
    m.add(sfx("notify"), 14, .8); m.add(sfx("notify"), 14.6, .8)
    m.add(sfx("gasp"), 19.6, .7); m.add(sfx("scream", 1.8), 20.1, .6); m.add(sfx("rimshot"), 24, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R12 bunny delivery tracker ----------------
def r12(d, img, t):
    if t < 18:
        k = min(.85, (t / 6) * .85) if t < 6 else .85
        map_ui(d, t, k)
        rect(d, 60, 220, 1020, 400, WHITE, r=30)
        mins = "2 min away" if t < 12 else "2 min away..."
        text_c(d, mins, 540, 310, 80, fill=INK, stroke=None)
        if t >= 6:
            head(d, 300 if t < 12 else 300, 820, .75, "bunny", eyes="annoyed" if t < 12 else "tired", mouth="flat" if t < 12 else "wobble", t=t, look=1)
        caption(d, t, "Me tracking my food order", .15, y=130, sz=72, fill=YEL)
        if t >= 6: text_c(d, "*same 2 min for 20 min*", 540, 1720, 66, fill=WHITE, scale=pop(t, 6))
        if t >= 12: text_c(d, "THE DRIVER:\nparked. sightseeing.", 640, 1250, 64, fill=YEL, scale=pop(t, 12))
    else:
        rays(d, t, (120, 210, 120), (160, 230, 150))
        char(d, 540, 1000, 1.1, "bunny", eyes="sparkle", mouth="grin", t=t)
        burger(d, 820, 1500, .9); pizza(d, 260, 1500, .8)
        hearts(d, 540, 640, t)
        caption(d, t, "When it finally\narrives:", 18.1, sz=96)
        end_card(d, t, "Tag your snack partner", 26.5)

def a12(m):
    music(m, 0, 18, .1, bpm=100, style=2); music(m, 18, 30, .18, bpm=150, style=1)
    m.add(sfx("pop"), .15, .5); m.add(sfx("tick", 6), 6, .4); m.add(sfx("pop"), 6, .5)
    m.add(sfx("sadtrombone"), 12, .6); m.add(sfx("notify"), 18, .8); m.add(sfx("ding"), 18.3, .6)
    m.add(sfx("boing"), 18.5, .4); m.add(sfx("rimshot"), 24, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R13 panda gym ----------------
def r13(d, img, t):
    if t < 13:
        gym(d)
        lift = abs(math.sin(t * 3)) * 120
        char(d, 540, 950, 1.0, "panda", eyes="sparkle", mouth="grin", t=t)
        dumbbell(d, 540, 1180 - lift, 1.1)
        caption(d, t, "Gym day 1:", .15, y=260, sz=90, fill=YEL)
        bubble(d, "I'm coming\nEVERY DAY!", 820, 680, (650, 800), sz=52)
    elif t < 15:
        fill_bg(d, (20, 20, 20)); caption(d, t, "Gym day 2:", 13.05, y=960, sz=130, fill=YEL)
    else:
        bedroom(d, night=False); bed(d); blanket(d, 0, (120, 140, 200))
        shake = 3 * math.sin(t * 40)
        head(d, 300 + shake, 1040, .95, "panda", eyes="tired", mouth="wobble", t=t)
        bubble(d, "I can't feel\nmy legs", 600, 650, (360, 870), sz=64)
        if t > 19: text_c(d, "*tries to stand*", 540, 1600, 70, scale=pop(t, 19))
        if t > 22: text_c(d, "NOPE.", 540, 1720, 110, fill=(255, 90, 90), scale=pop(t, 22))
        end_card(d, t, "Tag your gym buddy", 26.5)

def a13(m):
    music(m, 0, 13, .2, bpm=160, style=0)
    for k in range(8): m.add(sfx("gasp"), 1 + k * 1.05, .3)
    m.add(sfx("pop"), .15, .5); m.add(sfx("slide_down", 1.0), 13, .7); m.add(sfx("bonk"), 13.05, .7)
    m.add(sfx("sadtrombone"), 15.5, .7); m.add(sfx("squeak"), 19, .5); m.add(sfx("bonk"), 22, .8)
    m.add(sfx("rimshot"), 23.5, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R14 mouse wifi down ----------------
def r14(d, img, t):
    if t < 11:
        office(d, "HOME"); body(d, 470, 1270, 1.0, "mouse"); desk(d)
        poly(d, [(80, 1330), (360, 1330), (330, 1130), (110, 1130)], (180, 185, 200))
        on = t < 4
        head(d, 470, 990, 1.0, "mouse", eyes="open" if on else "huge", mouth="smirk" if on else "scream", t=t)
        wifi(d, 820, 560, on=on, sc=.9)
        caption(d, t, "Living my best\nonline life", .15, sz=86) if on else caption(d, t, "WIFI IS DOWN?!", 4, sz=110, fill=YEL)
        return 12 * math.sin(t * 60) * max(0, 1 - (t - 4)) if t >= 4 else 0
    elif t < 21:
        outdoor(d)
        char(d, 540, 980, 1.0, "mouse", eyes="huge" if t < 14 else "sparkle", mouth="flat" if t < 14 else "grin", t=t)
        caption(d, t, "*goes outside\nfor the first time*", 11.1, sz=80)
        if t > 14: text_c(d, "What is this\nbig yellow light?", 540, 1600, 66, fill=YEL, scale=pop(t, 14))
    else:
        stripes_bg(d, (120, 220, 255), (90, 190, 240))
        k = ease(min(1, (t - 21) / 1.5)); x = 1300 - k * 1000
        speed(d, x + 500, 1100)
        wifi(d, 540, 560, on=True, sc=.9)
        body(d, x + 60, 1180, .8, "mouse"); head(d, x, 940, .85, "mouse", eyes="huge", mouth="grin", t=t)
        caption(d, t, "WIFI'S BACK", 21.05, y=300, sz=110, fill=WHITE)
        end_card(d, t, "Tag someone who needs WiFi to live", 26.5)

def a14(m):
    music(m, 0, 4, .14, style=0); music(m, 14, 21, .12, bpm=110, style=2); music(m, 21, 30, .18, bpm=160, style=1)
    m.add(sfx("pop"), .15, .5); m.add(sfx("bonk"), 4, .7); m.add(sfx("scream", 1.6), 4.1, .6)
    m.add(sfx("pop"), 11.1, .5); m.add(sfx("crickets", 3), 11.3, .7); m.add(sfx("ding"), 14, .5)
    m.add(sfx("notify"), 21, .8); m.add(sfx("whoosh", 1.2), 21.1, .9); m.add(sfx("rimshot"), 24.5, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R15 fox boss walks by ----------------
def r15(d, img, t):
    office(d, "WORK");
    if t < 8:
        body(d, 470, 1270, 1.0, "fox"); desk(d)
        head(d, 470, 990, 1.0, "fox", eyes="happy", mouth="grin", t=t)
        phone(d, 640, 1200, .6, glow=False, screen=(255, 140, 200), txt="LOL", tsz=36)
        caption(d, t, "Me 'working'", .15, sz=96)
        if t > 4: text_c(d, "*boss footsteps*", 540, 560, 70, fill=YEL, scale=pop(t, 4))
    elif t < 11:
        body(d, 470, 1270, 1.0, "fox"); desk(d)
        head(d, 470, 990, 1.0, "fox", eyes="huge", mouth="scream", t=t)
        speed(d, 900, 1150, 4)
        caption(d, t, "0.2 SECONDS", 8.05, sz=130, fill=YEL)
        return 14 * math.sin(t * 70) * max(0, 1 - (t - 8))
    elif t < 22:
        body(d, 470, 1270, 1.0, "fox"); desk(d)
        poly(d, [(80, 1330), (360, 1330), (330, 1130), (110, 1130)], (180, 185, 200))
        for i in range(2): paw(d, 260 + i * 120, 1300 + 20 * math.sin(t * 30 + i), "fox", .8)
        head(d, 470, 990, 1.0, "fox", eyes="annoyed", mouth="flat", t=t, look=-1)
        caption(d, t, "*types very seriously*", 11.1, sz=80)
        bubble(d, "Yes I'm finishing\nthe report.", 690, 650, (560, 820), sz=52)
    else:
        body(d, 470, 1270, 1.0, "fox"); desk(d)
        head(d, 470, 990, 1.0, "fox", eyes="happy", mouth="smirk", t=t)
        phone(d, 640, 1200, .6, glow=False, screen=(255, 140, 200), txt="LOL", tsz=36)
        caption(d, t, "*boss leaves*\nBack to memes.", 22.1, sz=86)
        end_card(d, t, "Tag your work bestie", 27)

def a15(m):
    music(m, 0, 4, .14, style=2); music(m, 22, 30, .14, style=2)
    m.add(sfx("pop"), .15, .5)
    for k in range(8): m.add(sfx("tick", .3)[:2000], 4 + k * .45, 1.0); m.add(sfx("bonk")[:3000], 4 + k * .45, .3)
    m.add(sfx("whoosh", .4), 8, .9); m.add(sfx("gasp"), 8, .6)
    for k in range(30): m.add(sfx("tick", .3)[:1500], 11.2 + k * .33, .6)
    m.add(sfx("pop"), 22.1, .5); m.add(sfx("rimshot"), 24.5, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R16 bunny "we need to talk" ----------------
def r16(d, img, t):
    if t < 6:
        bedroom(d, night=False)
        char(d, 540, 950, 1.0, "bunny", eyes="open", mouth="flat", t=t)
        phone(d, 790, 1250, .7, glow=False, screen=(250, 250, 250), txt="we need\nto talk", tsz=30)
        caption(d, t, "When someone texts\n'we need to talk'", .15, sz=78)
    elif t < 18:
        rays(d, t, (90, 60, 140), (120, 80, 170))
        char(d, 540, 1050, 1.2, "bunny", eyes="huge", mouth="wobble", t=t)
        thoughts = ["What did I do?", "Is it the email?", "Did I laugh too loud?", "Is it about 2019?!"]
        for i, th in enumerate(thoughts):
            ts = 6.3 + i * 2.6
            if t >= ts: text_c(d, th, 540, 280 + i * 120, 66, fill=YEL if i == 3 else WHITE, scale=pop(t, ts))
        return 6 * math.sin(t * 50)
    else:
        bedroom(d, night=False)
        char(d, 540, 950, 1.0, "bunny", eyes="tired", mouth="frown", t=t)
        phone(d, 790, 1250, .7, glow=False, screen=(250, 250, 250), txt="where do\nyou want\nto eat?", tsz=28)
        caption(d, t, "Them:", 18.1, y=260, sz=90, fill=YEL)
        if t > 22: text_c(d, "I aged 10 years.", 540, 1620, 80, scale=pop(t, 22))
        end_card(d, t, "Tag someone who does this", 27)

def a16(m):
    music(m, 0, 6, .12, style=0); m.add(sfx("notify"), 1, .7); m.add(sfx("pop"), .15, .5)
    m.add(sfx("gasp"), 5.8, .7); m.add(sfx("drumroll", 11.5), 6.2, .35)
    for i in range(4): m.add(sfx("boing", .4), 6.3 + i * 2.6, .4)
    m.add(sfx("notify"), 18, .8); m.add(sfx("sadtrombone"), 18.8, .6)
    m.add(sfx("rimshot"), 22.5, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R17 panda selfie ----------------
def r17(d, img, t):
    if t < 18:
        fill_bg(d, (250, 200, 220)); floor(d, 1400, (230, 160, 190))
        n = 1 if t < 4 else int(1 + (t - 4) * 3.4)
        pose = int(t * 1.5) % 3
        eyes = ["sparkle", "annoyed", "happy"][pose]; mouth = ["grin", "smirk", "grin"][pose]
        char(d, 540 + (pose - 1) * 40, 950, 1.0, "panda", eyes=eyes, mouth=mouth, t=t, blush=pose == 2)
        rect(d, 140, 520, 940, 1700, None, outline=WHITE, w=10, r=40)
        caption(d, t, "Trying to take\nONE good selfie", .15, y=280, sz=80)
        if t >= 4:
            text_c(d, f"Photo #{n}", 540, 1800, 90, fill=YEL)
            if int(t * 3.4) % 2 == 0: fill_bg(d, (255, 255, 255)) if False else None
    elif t < 23:
        rays(d, t, (240, 120, 160), (250, 160, 190))
        char(d, 540, 1000, 1.1, "panda", eyes="tired", mouth="frown", t=t)
        caption(d, t, "Photo #47.\nPerfect.", 18.1, sz=110)
    else:
        fill_bg(d, (250, 200, 220))
        char(d, 540, 950, 1.0, "panda", eyes="happy", mouth="smirk", t=t)
        caption(d, t, "*posts photo #1*", 23.1, sz=96, fill=YEL)
        end_card(d, t, "Tag your photographer", 27)

def a17(m):
    music(m, 0, 18, .12, bpm=128, style=1); music(m, 23, 30, .12, style=2)
    m.add(sfx("pop"), .15, .5)
    k = 0; t = 4.0
    while t < 18: m.add(sfx("tick", .3)[:2500], t, 1.0); m.add(sfx("whoosh", .12), t, .3); t += 1 / 3.4
    m.add(sfx("ding"), 18.1, .7); m.add(sfx("pop"), 23.1, .5); m.add(sfx("rimshot"), 24, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R18 mouse cleaning room ----------------
def r18(d, img, t):
    if t < 6:
        bedroom(d, night=False); mess(d, t)
        char(d, 540, 900, .9, "mouse", eyes="sparkle", mouth="grin", t=t)
        caption(d, t, "Today I'm cleaning\nmy WHOLE room", .15, sz=86)
    elif t < 16:
        bedroom(d, night=False); mess(d, t)
        char(d, 540, 900, .9, "mouse", eyes="happy", mouth="grin", t=t, blush=True)
        rect(d, 380, 1150, 700, 1350, (250, 240, 200), r=10); text_c(d, "OLD\nPHOTOS", 540, 1250, 50, fill=INK, stroke=None)
        caption(d, t, "*finds old photos*", 6.1, sz=86, fill=YEL)
        mins = 10 * 60 + ease((t - 8) / 7) * 180
        if t > 8: text_c(d, clock_txt(mins), 540, 560, 90, fill=WHITE, scale=pop(t, 8))
    elif t < 22:
        bedroom(d, night=True); mess(d, t)
        char(d, 540, 900, .9, "mouse", eyes="huge", mouth="scream", t=t)
        caption(d, t, "3 hours later", 16.05, sz=110, fill=YEL)
        return 10 * math.sin(t * 60) * max(0, 1 - (t - 16))
    else:
        bedroom(d, night=True); mess(d, t)
        char(d, 540, 900, .9, "mouse", eyes="tired", mouth="smirk", t=t)
        caption(d, t, "Room status:\nsomehow messier", 22.1, sz=90)
        end_card(d, t, "Tag someone who does this", 27)

def a18(m):
    music(m, 0, 6, .16, bpm=150, style=0); music(m, 6, 16, .12, bpm=96, style=2); music(m, 22, 30, .12, style=1)
    m.add(sfx("pop"), .15, .5); m.add(sfx("ding"), 6.1, .5); m.add(sfx("tick", 7), 8.5, .4); m.add(sfx("slide_down", 6), 9, .25)
    m.add(sfx("bonk"), 16, .7); m.add(sfx("scream", 1.6), 16.05, .6)
    m.add(sfx("pop"), 22.1, .5); m.add(sfx("rimshot"), 24, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R19 duck "you too" ----------------
def r19(d, img, t):
    restaurant(d)
    if t < 10:
        char(d, 540, 950, 1.0, "duck", eyes="open", mouth="flat", t=t)
        rect(d, 0, 1260, W, 1340, (250, 250, 250)); plate(d, 540, 1290, .9); burger(d, 540, 1250, .6)
        caption(d, t, "At a restaurant", .15, sz=90)
        if t > 3: bubble(d, "Enjoy your meal!", 700, 600, (1080, 700), sz=56)
        if t > 6: bubble(d, "You too!", 420, 740, (520, 830), sz=70)
    elif t < 18:
        rays(d, t, (230, 60, 60), (250, 110, 60))
        char(d, 540, 1000, 1.3, "duck", eyes="huge", mouth="scream", t=t, blush=True)
        caption(d, t, "...the waiter\nisn't eating", 10.1, sz=110, fill=YEL)
        return 12 * math.sin(t * 60) * max(0, 1 - (t - 10) / 2)
    else:
        bedroom(d, night=True); bed(d); blanket(d, 3 * math.sin(t * 2), (220, 190, 80))
        head(d, 300, 1040, .95, "duck", eyes="open", mouth="wobble", t=t)
        caption(d, t, "Me replaying it\nat 3 AM, 5 years later", 18.1, sz=80)
        end_card(d, t, "Tag someone who said 'you too'", 27)

def a19(m):
    music(m, 0, 10, .1, bpm=100, style=2)
    m.add(sfx("pop"), .15, .5); m.add(sfx("pop"), 3, .5); m.add(sfx("squeak"), 6, .6)
    m.add(sfx("gasp"), 9.6, .7); m.add(sfx("bonk"), 10.1, .7); m.add(sfx("scream", 2), 10.2, .6)
    m.add(sfx("crickets", 4), 18.3, .6); m.add(sfx("sadtrombone"), 22.5, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R20 duck sunday scaries ----------------
def r20(d, img, t):
    if t < 9:
        outdoor(d)
        char(d, 540, 960, 1.0, "duck", eyes="happy", mouth="grin", t=t)
        caption(d, t, "Sunday 2 PM:\nlife is beautiful", .15, sz=90)
        hearts(d, 540, 640, t)
    elif t < 16:
        bedroom(d, night=True)
        mins = 20 * 60 + ease((t - 9) / 4) * 90
        wall_clock(d, 760, 600, mins); text_c(d, clock_txt(mins), 760, 820, 64)
        char(d, 340, 1000, .9, "duck", eyes="annoyed", mouth="frown", t=t, look=1)
        caption(d, t, "Sunday 9:30 PM:", 9.1, sz=96, fill=YEL)
        if t > 13: text_c(d, "...tomorrow is MONDAY", 540, 1700, 70, scale=pop(t, 13))
    elif t < 22:
        rays(d, t, (60, 60, 120), (90, 90, 160))
        char(d, 540, 1000, 1.3, "duck", eyes="huge", mouth="scream", frazzle=1.2, t=t)
        caption(d, t, "THE SUNDAY\nSCARIES", 16.05, sz=130, fill=YEL)
        return 14 * math.sin(t * 60) * max(0, 1 - (t - 16) / 2)
    else:
        bedroom(d, night=True); bed(d); nightstand(d); blanket(d, 0, (220, 190, 80))
        head(d, 300, 1040, .95, "duck", eyes="tired", mouth="flat", t=t)
        bubble(d, "Can it be\nSaturday again?", 600, 650, (360, 870), sz=58)
        end_card(d, t, "Tag your Sunday-night twin", 27)

def a20(m):
    music(m, 0, 9, .16, bpm=140, style=0)
    m.add(sfx("pop"), .15, .5); m.add(sfx("pop"), 9.1, .5); m.add(sfx("tick", 4), 9.3, .5)
    m.add(sfx("ding"), 13, .5); m.add(sfx("bonk"), 16, .7); m.add(sfx("scream", 2.2), 16.05, .6)
    m.add(sfx("sadtrombone"), 22.5, .6); m.add(sfx("pop"), 27, .5)

REELS = {
    11: (r11, a11, "fox-2am-shopping", 21), 12: (r12, a12, "bunny-food-delivery", 19),
    13: (r13, a13, "panda-gym-day-2", 16), 14: (r14, a14, "mouse-wifi-down", 5),
    15: (r15, a15, "fox-boss-walks-by", 9), 16: (r16, a16, "bunny-we-need-to-talk", 15),
    17: (r17, a17, "panda-selfie", 19), 18: (r18, a18, "mouse-cleaning-room", 17),
    19: (r19, a19, "duck-you-too", 11), 20: (r20, a20, "duck-sunday-scaries", 17),
}

if __name__ == "__main__":
    n = int(sys.argv[1]); fr, au, slug, cov = REELS[n]
    m = Mix(30.0, seed=n); au(m)
    out = f"out/reel-{n:02d}-{slug}"
    if "--preview" in sys.argv:
        render(fr, m, out, preview=[0.5, 3, 5, 7, 9, 12, 15, 17, 19, 22, 25, 28])
    else:
        render(fr, m, out, cover_t=cov)
