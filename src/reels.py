import sys, math
from engine import *

def seg(t, a, b): return a <= t < b

# ---------------- R2 dog walk ----------------
def r2(d, img, t):
    if t < 9:
        bedroom(d, night=False); bed(d); nightstand(d)
        br = 10 * math.sin(t * 2.5); blanket(d, br, (200, 120, 160))
        awake = t >= 7.2
        head(d, 300, 1040 - br * .3, .95, "dog", eyes="open" if awake else "closed", mouth="flat" if awake else "sleep", t=t, look=1 if awake else 0)
        if not awake: zzz(d, t, 420, 860)
        caption(d, t, "Me pretending to be asleep\nso I don't have to get up", .15, sz=74)
        if t >= 5:
            bubble(d, "...anyone want to\ngo for a walk?", 640, 640, (1080, 760), sz=48)
            caption(d, t, "*whispered from 3 rooms away*", 5.0, y=520, sz=56, fill=YEL)
    elif t < 14:
        rays(d, t, (255, 200, 40), (255, 160, 30))
        char(d, 540, 950, 1.3, "dog", eyes="huge", mouth="grin", t=t)
        caption(d, t, "WALK?!?!", 9.05, y=330, sz=180, fill=WHITE)
        return 14 * math.sin(t * 60) * max(0, 1 - (t - 9))
    elif t < 20:
        stripes_bg(d, (120, 220, 255), (90, 190, 240))
        k = ease(min(1, (t - 14) / 2.2)); x = -300 + k * 900 + 40 * math.sin(t * 20)
        if t < 16.5: speed(d, x - 150, 1100)
        line(d, [(x + 60, 1050), (x + 260, 1250), (x + 330, 1180)], (220, 50, 50), 10)
        body(d, x - 60, 1180, .8, "dog"); head(d, x + 60, 940, .85, "dog", eyes="sparkle", mouth="grin", t=t)
        caption(d, t, "0 to 100\nreal quick", 14.2, sz=110)
    else:
        fill_bg(d, (150, 215, 250)); floor(d, 1350, (110, 190, 90))
        ell(d, 850, 350, 90, 90, (255, 230, 90), outline=None)
        char(d, 540, 950, 1.0, "dog", eyes="sparkle", mouth="grin", t=t)
        hearts(d, 540, 640, t)
        caption(d, t, "Selective hearing:\nexpert level", 20.2, sz=90)
        end_card(d, t, "Tag a dog parent", 26.5)

def a2(m):
    music(m, 0, 5, .12, style=1); music(m, 9, 30, .16, bpm=150, style=1)
    m.add(sfx("snore", 2), .3, .3); m.add(sfx("snore", 2), 2.8, .3); m.add(sfx("pop"), .15, .5)
    m.add(sfx("pop"), 5, .5); m.add(sfx("ding"), 7.2, .5)
    for k in range(3): m.add(sfx("bark"), 9.05 + k * .35, .9)
    m.add(sfx("boing"), 9.05, .5); m.add(sfx("whoosh", 1.2), 14.1, .9); m.add(sfx("slide_up", .9), 14.2, .4)
    m.add(sfx("pop"), 20.2, .5); m.add(sfx("bark"), 23, .6); m.add(sfx("rimshot"), 25, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R3 frog 3am scroll ----------------
def r3(d, img, t):
    if t < 14:
        bedroom(d); bed(d); nightstand(d); blanket(d, 4 * math.sin(t * 2), (110, 120, 220))
        mins = 23 * 60 if t < 6 else 23 * 60 + ease((t - 7) / 5) * (4 * 60 + 47)
        wall_clock(d, 760, 470, mins); text_c(d, clock_txt(mins), 760, 690, 64)
        eyes = "open" if t < 6 else ("sparkle" if t < 10 else "tired")
        head(d, 300, 1030, .95, "frog", eyes=eyes, mouth="smirk" if t < 10 else "flat", t=t)
        phone(d, 520, 1150, .7, glow=True)
        caption(d, t, "Me at 11 PM: I'll just check\nmy phone for 1 minute", .15, sz=70)
        if t >= 6: caption(d, t, "*scroll scroll scroll*", 6, y=530, sz=64, fill=YEL)
    elif t < 19:
        rays(d, t, (120, 60, 200), (160, 90, 230))
        char(d, 540, 1000, 1.4, "frog", eyes="huge", mouth="scream", t=t)
        caption(d, t, "3:47 AM?!?!", 14.05, sz=150, fill=YEL)
        return 16 * math.sin(t * 70) * max(0, 1 - (t - 14) / 2)
    else:
        office(d, "WORK"); body(d, 470, 1270, 1.0, "frog"); desk(d)
        poly(d, [(80, 1330), (360, 1330), (330, 1130), (110, 1130)], (180, 185, 200))
        head(d, 470, 990, 1.0, "frog", eyes="tired", mouth="wobble", t=t)
        zzz(d, t, 600, 760)
        caption(d, t, "Me at work:\npowered by regret", 19.2, sz=90)
        end_card(d, t, "Tag your 3 AM scroll buddy", 26.5)

def a3(m):
    music(m, 0, 14, .1, bpm=110, style=2); music(m, 19, 30, .12, bpm=100, style=2)
    m.add(sfx("pop"), .15, .5); m.add(sfx("notify"), 2, .5); m.add(sfx("notify"), 4.5, .4)
    m.add(sfx("pop"), 6, .5); m.add(sfx("tick", 5), 7, .5); m.add(sfx("slide_down", 5), 7, .3)
    m.add(sfx("bonk"), 14, .7); m.add(sfx("scream", 2), 14.05, .7)
    m.add(sfx("pop"), 19.2, .5); m.add(sfx("snore", 2), 21, .3); m.add(sfx("rimshot"), 24.5, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R4 bear diet ----------------
def r4(d, img, t):
    if t < 16:
        kitchen(d)
        eyes = "sparkle" if t < 6 else ("annoyed" if t < 11 else "huge")
        mouth = "grin" if t < 6 else ("chew" if t < 11 else "scream")
        char(d, 380, 900, 1.0, "bear", eyes=eyes, mouth=mouth, t=t, look=1 if t >= 11 else 0)
        rect(d, 0, 1280, W, 1360, (230, 230, 235)); rect(d, 0, 1360, W, 1920, (200, 170, 140))
        plate(d, 380, 1260, .9); salad(d, 380, 1200, .8)
        if t >= 11:
            x = 1300 - ease((t - 11) / .6) * 500; pizza(d, x, 1050, 1.0)
            hearts(d, x, 850, t)
        caption(d, t, "Day 1 of my\nhealthy era", .15, sz=96)
        if 6 <= t < 11: caption(d, t, "This is fine.\nI love leaves.", 6, y=560, sz=74, fill=YEL)
        if t >= 11: caption(d, t, "*pizza appears*", 11.1, y=560, sz=74, fill=YEL)
        return 10 * math.sin(t * 60) * max(0, 1 - (t - 11) / 1) if t >= 11 else 0
    elif t < 22:
        rays(d, t, (255, 140, 60), (255, 190, 90))
        char(d, 540, 980, 1.2, "bear", eyes="sparkle", mouth="grin", t=t, blush=True)
        pizza(d, 540, 1480, 1.1)
        bubble(d, "Just ONE slice...", 540, 560, (540, 700), sz=70)
    else:
        kitchen(d)
        char(d, 540, 930, 1.0, "bear", eyes="tired", mouth="smirk", t=t)
        rect(d, 0, 1280, W, 1360, (230, 230, 235)); rect(d, 0, 1360, W, 1920, (200, 170, 140))
        rect(d, 250, 1150, 830, 1290, (240, 200, 150), r=10); text_c(d, "PIZZA", 540, 1220, 70, fill=(220, 50, 50), stroke=None)
        for (a, b) in [(-80, 1100), (90, 1120), (20, 1090)]: ell(d, 540 + a, b, 10, 8, (200, 130, 60), outline=None)
        caption(d, t, "Healthy era starts...\ntomorrow.", 22.2, sz=90)
        end_card(d, t, "Tag your diet buddy", 27.5)

def a4(m):
    music(m, 0, 11, .12, style=0); music(m, 16, 30, .14, bpm=140, style=1)
    m.add(sfx("pop"), .15, .5); m.add(sfx("ding"), 1, .4)
    for k in range(4): m.add(sfx("crunch"), 6.3 + k * 1.1, .6)
    m.add(sfx("pop"), 6, .5); m.add(sfx("whoosh", .6), 11, .8); m.add(sfx("ding"), 11.6, .7); m.add(sfx("gasp"), 11.7, .7)
    m.add(sfx("drumroll", 4.5), 16.5, .5); m.add(sfx("crunch"), 21.2, .7)
    m.add(sfx("pop"), 22.2, .5); m.add(sfx("rimshot"), 25, .6); m.add(sfx("pop"), 27.5, .5)

# ---------------- R5 pig group chat ----------------
def chat_panel(d, t, seen=False):
    fill_bg(d, (235, 240, 250))
    rect(d, 0, 0, W, 230, (60, 120, 220), outline=None)
    text_c(d, "THE SQUAD (12)", 540, 160, 56, stroke=None)
    bubble(d, "Why don't pigs\ntell secrets?", 600, 700, None, sz=60, fill=(140, 220, 140))
    bubble(d, "Because they\nalways SQUEAL", 600, 1000, None, sz=60, fill=(140, 220, 140))
    if seen: text_c(d, "Seen by 12", 820, 1170, 44, fill=(120, 120, 140), stroke=None)

def r5(d, img, t):
    if t < 6:
        chat_panel(d, t)
        caption(d, t, "Me sending my best joke\nin the group chat", .15, y=380, sz=70, fill=YEL)
    elif t < 13:
        if t < 9.5:
            bedroom(d, night=False)
            char(d, 540, 950, 1.1, "pig", eyes="sparkle", mouth="grin", t=t)
            caption(d, t, "*waits for the laughs*", 6.1, sz=80)
        else:
            chat_panel(d, t, seen=True)
            caption(d, t, "...", 9.5, y=1400, sz=200, fill=INK, )
    elif t < 19:
        fill_bg(d, (90, 100, 140))
        char(d, 540, 980, 1.3, "pig", eyes="sad", mouth="wobble", t=t)
        caption(d, t, "12 people.\nZERO laughs.", 13.1, sz=110)
    else:
        rays(d, t, (255, 120, 170), (255, 160, 200))
        char(d, 540, 1000, 1.1, "pig", eyes="happy", mouth="grin", t=t)
        for i, (x, y) in enumerate([(200, 620), (860, 700), (230, 1500), (850, 1450)]):
            if t > 21 + i * .4: text_c(d, "HA", x, y + 10 * math.sin(t * 15 + i), 90, fill=YEL, scale=pop(t, 21 + i * .4))
        caption(d, t, "Fine. I'll laugh\nat it myself.", 19.2, sz=92)
        end_card(d, t, "Tag your quiet group chat", 27)

def a5(m):
    music(m, 0, 6, .12, style=2); music(m, 19, 30, .16, bpm=150, style=0)
    m.add(sfx("notify"), .6, .6); m.add(sfx("notify"), 2.2, .6); m.add(sfx("pop"), .15, .5)
    m.add(sfx("pop"), 6.1, .5); m.add(sfx("crickets", 6.5), 6.5, 1.0); m.add(sfx("ding"), 9.5, .3)
    m.add(sfx("sadtrombone"), 13.1, .8); m.add(sfx("pop"), 19.2, .5)
    for i in range(4): m.add(sfx("boing", .4), 21 + i * .4, .4)
    m.add(sfx("rimshot"), 25, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R6 penguin food at home ----------------
def r6(d, img, t):
    if t < 12:
        shop(d)
        eyes = "sparkle" if t < 7 else "annoyed"
        char(d, 540, 1050, 1.0, "penguin", eyes=eyes, mouth="grin" if t < 7 else "frown", t=t)
        burger(d, 860, 1500 + 15 * math.sin(t * 5), 1.0)
        if t < 7:
            caption(d, t, "Me as a kid:", .15, y=260, sz=80, fill=YEL)
            bubble(d, "Mom, can we\nget burgers?", 540, 680 + 600, None, sz=60) if False else bubble(d, "Mom, can we\nget burgers?", 360, 870, (480, 960), sz=56)
        else:
            caption(d, t, "Mom:", 7, y=260, sz=80, fill=YEL)
            bubble(d, "We have food\nat home.", 640, 870, (1080, 980), sz=60)
    elif t < 20:
        kitchen(d)
        char(d, 540, 900, 1.0, "penguin", eyes="sad", mouth="wobble", t=t)
        rect(d, 0, 1280, W, 1360, (230, 230, 235)); rect(d, 0, 1360, W, 1920, (200, 170, 140))
        plate(d, 540, 1260, 1.0); cracker(d, 540, 1220, .8)
        caption(d, t, "The food at home:", 12.1, sz=90)
    else:
        kitchen(d)
        char(d, 540, 900, 1.0, "penguin", eyes="tired", mouth="chew", t=t)
        rect(d, 0, 1280, W, 1360, (230, 230, 235)); rect(d, 0, 1360, W, 1920, (200, 170, 140))
        plate(d, 540, 1260, 1.0)
        caption(d, t, "Fine dining.", 20.2, sz=110)
        if t > 23: text_c(d, "5 stars", 540, 1500, 70, fill=YEL, scale=pop(t, 23))
        end_card(d, t, "Tag someone who heard this", 27)

def a6(m):
    music(m, 0, 7, .14, bpm=140, style=0); music(m, 20, 30, .1, bpm=100, style=2)
    m.add(sfx("pop"), .15, .5); m.add(sfx("squeak"), 1, .5); m.add(sfx("pop"), 7, .5); m.add(sfx("bonk"), 7.6, .7)
    m.add(sfx("pop"), 12.1, .5); m.add(sfx("sadtrombone"), 12.6, .8)
    m.add(sfx("crunch"), 20.5, .7); m.add(sfx("crunch"), 21.5, .7); m.add(sfx("ding"), 23, .5)
    m.add(sfx("rimshot"), 24.5, .6); m.add(sfx("pop"), 27, .5)

# ---------------- R7 graycat voice note ----------------
def r7(d, img, t):
    if t < 11:
        bedroom(d, night=False)
        rec = t < 7
        char(d, 540, 900, 1.0, "graycat", eyes="happy" if rec else "open", mouth="grin" if rec else "flat", t=t)
        phone(d, 760, 1250, .8, glow=False, screen=(250, 80, 80) if rec else (120, 220, 140), txt="REC" if rec else "PLAY", tsz=40)
        mic_wave(d, 540, 1600, t)
        if rec: caption(d, t, "Recording a voice note\nlike a radio host", .15, sz=78)
        else: caption(d, t, "*plays it back*", 7, sz=90, fill=YEL)
    elif t < 17:
        rays(d, t, (230, 60, 60), (250, 110, 60))
        char(d, 540, 1000, 1.4, "graycat", eyes="huge", mouth="scream", frazzle=1.4, t=t)
        caption(d, t, "IS THAT\nMY VOICE?!", 11.05, sz=140, fill=YEL)
        return 16 * math.sin(t * 70) * max(0, 1 - (t - 11) / 2)
    elif t < 24:
        fill_bg(d, (40, 40, 50))
        char(d, 540, 1150, 1.0, "graycat", eyes="annoyed", mouth="frown", frazzle=1, t=t)
        for i in range(3):
            if t >= 17.3 + i * .8: text_c(d, "DELETE", 540, 330 + i * 160, 130, fill=(255, 80, 80), scale=pop(t, 17.3 + i * .8))
    else:
        bedroom(d, night=False)
        char(d, 540, 900, 1.0, "graycat", eyes="annoyed", mouth="smirk", t=t, look=1)
        phone(d, 760, 1250, .8, glow=False, screen=(250, 250, 250), txt="ok", tsz=50)
        caption(d, t, "I'll just text.", 24.2, sz=100)
        end_card(d, t, "Tag someone who hates voice notes", 27.2)

def a7(m):
    music(m, 0, 7, .14, bpm=124, style=1); music(m, 24, 30, .1, style=0)
    m.add(sfx("pop"), .15, .5); m.add(sfx("ding"), .4, .4)
    for k in range(5): m.add(sfx("squeak"), 1.5 + k * 1.0, .35)
    m.add(sfx("pop"), 7, .5); m.add(sfx("slide_up", 3.5), 7.3, .35)
    m.add(sfx("gasp"), 10.6, .8); m.add(sfx("scream", 2.2), 11.05, .7)
    for i in range(3): m.add(sfx("bonk"), 17.3 + i * .8, .8)
    m.add(sfx("pop"), 24.2, .5); m.add(sfx("rimshot"), 25.2, .6); m.add(sfx("pop"), 27.2, .5)

# ---------------- R8 dog friday vs monday ----------------
def r8(d, img, t):
    if t < 3.5:
        stripes_bg(d, (255, 120, 170), (255, 150, 190))
        caption(d, t, "Friday night me", .15, y=700, sz=100)
        if t > 1.2: text_c(d, "vs", 540, 960, 120, fill=YEL, scale=pop(t, 1.2))
        if t > 2.0: text_c(d, "Monday morning me", 540, 1220, 100, scale=pop(t, 2.0))
    elif t < 14:
        party(d, t)
        bounce = 40 * abs(math.sin(t * 6))
        char(d, 540, 1000 - bounce, 1.0, "dog", eyes="sparkle", mouth="grin", t=t)
        caption(d, t, "Friday 11 PM:", 3.6, y=260, sz=80, fill=YEL)
        bubble(d, "I'M NOT TIRED\nAT ALL!!", 540, 560, (540, 700), sz=64)
    elif t < 16:
        fill_bg(d, (20, 20, 20))
        caption(d, t, "Monday 7 AM:", 14.05, y=960, sz=120, fill=YEL)
    else:
        bedroom(d); bed(d); nightstand(d); blanket(d, 6 * math.sin(t * 1.5), (120, 100, 160))
        head(d, 300, 1040, .95, "dog", eyes="tired", mouth="wobble", t=t)
        bubble(d, "I need 3 business\ndays to recover", 540, 620, (330, 860), sz=60)
        end_card(d, t, "Tag your weekend twin", 26.5)

def a8(m):
    m.add(sfx("pop"), .15, .5); m.add(sfx("pop"), 1.2, .5); m.add(sfx("pop"), 2.0, .5)
    music(m, 3.5, 14, .3, bpm=160, style=0)
    for k in range(6): m.add(sfx("bark"), 4.5 + k * 1.6, .5)
    m.add(sfx("slide_down", 1.0), 14, .8); m.add(sfx("bonk"), 14.05, .7)
    m.add(sfx("snore", 2), 16.5, .3); m.add(sfx("sadtrombone"), 18, .7); m.add(sfx("snore", 2), 21.5, .3)
    m.add(sfx("rimshot"), 24.5, .6); m.add(sfx("pop"), 26.5, .5)

# ---------------- R9 frog pick a partner ----------------
def r9(d, img, t):
    if t < 20:
        classroom(d)
        text_c(d, "PICK A\nPARTNER", 540, 660, 110, fill=WHITE, stroke=None)
        if t < 12:
            lk = 0 if t < 7 else (1 if t < 12 else 0)
            head(d, 300, 1250, .8, "frog", eyes="open", mouth="flat", t=t, look=lk)
            head(d, 780, 1250, .8, "graycat", eyes="open", mouth="flat", t=t, look=-lk)
            body(d, 300, 1550, .8, "frog"); body(d, 780, 1550, .8, "graycat")
            caption(d, t, "When the teacher says\n'pick a partner'", .15, y=280, sz=74)
            if t >= 7: text_c(d, "0.001 sec", 540, 1020, 80, fill=YEL, scale=pop(t, 7.6))
        else:
            hearts(d, 540, 1050, t)
            head(d, 330, 1250, .8, "frog", eyes="sparkle", mouth="grin", t=t)
            head(d, 750, 1250, .8, "graycat", eyes="sparkle", mouth="grin", t=t)
            body(d, 330, 1550, .8, "frog"); body(d, 750, 1550, .8, "graycat")
            caption(d, t, "Best friend\ntelepathy", 12.1, y=280, sz=90, fill=YEL)
    else:
        fill_bg(d, (90, 100, 140))
        char(d, 540, 980, 1.2, "bear", eyes="sad", mouth="wobble", t=t)
        caption(d, t, "The new kid:", 20.1, sz=100)
        end_card(d, t, "Tag your forever partner", 26.5)

def a9(m):
    music(m, 0, 7, .1, style=1); music(m, 12, 20, .16, bpm=150, style=2)
    m.add(sfx("pop"), .15, .5); m.add(sfx("ding"), 1.0, .5); m.add(sfx("drumroll", 1.0), 6.6, .6)
    m.add(sfx("whoosh", .3), 7.1, .8); m.add(sfx("pop"), 7.6, .6); m.add(sfx("ding"), 8, .6)
    m.add(sfx("pop"), 12.1, .5); m.add(sfx("boing"), 12.3, .4)
    m.add(sfx("sadtrombone"), 20.3, .8); m.add(sfx("crickets", 3), 23, .8); m.add(sfx("pop"), 26.5, .5)

# ---------------- R10 bear hears name ----------------
def r10(d, img, t):
    if t < 18:
        party(d, t * .3)
        turning = t >= 12
        x = 540 if not turning else 540 - ease((t - 12) / 4) * 80
        eyes = "annoyed" if t < 7 else ("open" if t < 16 else "huge")
        mouth = "chew" if t < 7 else ("flat" if t < 16 else "scream")
        char(d, x, 950, 1.0, "bear", eyes=eyes, mouth=mouth, t=t, look=-1 if t >= 7 else 0)
        burger(d, x + 230, 1300, .7)
        if t < 7: caption(d, t, "Minding my own business\nat the party", .15, sz=74)
        if t >= 7:
            bubble(d, "...and then\nBEAR said...", 230, 570, (0, 700), sz=48)
            caption(d, t, "*hears my name\nacross the room*", 7.2, y=280, sz=70, fill=YEL)
        if 12 <= t < 16: text_c(d, "*slowly turns*", 540, 1600, 70, scale=pop(t, 12))
        return 8 * math.sin(t * 60) * max(0, 1 - (t - 16)) if t >= 16 else 0
    elif t < 23:
        rays(d, t, (60, 160, 230), (100, 190, 250))
        char(d, 540, 1000, 1.3, "bear", eyes="huge", mouth="scream", t=t)
        caption(d, t, "WHAT DID\nI DO?!", 18.05, sz=140, fill=YEL)
    else:
        party(d, t * .3)
        char(d, 540, 950, 1.0, "bear", eyes="annoyed", mouth="smirk", t=t, look=-1)
        caption(d, t, "*pretends not to care*\n*listens 10x harder*", 23.1, sz=70)
        end_card(d, t, "Tag your nosiest friend", 27.5)

def a10(m):
    music(m, 0, 7, .14, bpm=124, style=2); music(m, 23, 30, .12, bpm=124, style=2)
    m.add(sfx("pop"), .15, .5)
    for k in range(5): m.add(sfx("crunch"), .8 + k * 1.2, .5)
    m.add(sfx("ding"), 7.0, .7); m.add(sfx("pop"), 7.2, .5)
    m.add(sfx("tick", 4), 12, .5); m.add(sfx("slide_up", 4), 12, .25)
    m.add(sfx("gasp"), 16, .8); m.add(sfx("scream", 2), 18.05, .7)
    m.add(sfx("pop"), 23.1, .5); m.add(sfx("rimshot"), 25, .6); m.add(sfx("pop"), 27.5, .5)

REELS = {
    2: (r2, a2, "dog-walk", 9.5), 3: (r3, a3, "frog-3am-scroll", 15),
    4: (r4, a4, "bear-diet", 18), 5: (r5, a5, "pig-group-chat", 15),
    6: (r6, a6, "penguin-food-at-home", 14), 7: (r7, a7, "cat-voice-note", 12),
    8: (r8, a8, "dog-friday-vs-monday", 8), 9: (r9, a9, "frog-pick-a-partner", 13),
    10: (r10, a10, "bear-hears-name", 19),
}

if __name__ == "__main__":
    n = int(sys.argv[1]); fr, au, slug, cov = REELS[n]
    m = Mix(30.0, seed=n); au(m)
    out = f"out/reel-{n:02d}-{slug}"
    if "--preview" in sys.argv:
        render(fr, m, out, preview=[0.5, 3, 6.5, 8, 10, 13, 15, 17, 19, 21, 24, 28])
    else:
        render(fr, m, out, cover_t=cov)
