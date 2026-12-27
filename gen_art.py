#!/usr/bin/env python3
"""Procedural art: tiny flour-dusted kitchen robot proudly holding a lopsided loaf.
Rendered at 2x and downscaled for smooth edges. PIL only; not run by the grader."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

random.seed(1227)
S = 2                      # supersample factor
W = H = 1024 * S
img = Image.new("RGB", (W, H), (246, 214, 170))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def ell(x0, y0, x1, y1, **kw): d.ellipse(box(x0, y0, x1, y1), **kw)
def rrect(x0, y0, x1, y1, r, **kw): d.rounded_rectangle(box(x0, y0, x1, y1), sc(r), **kw)
def line(pts, **kw): d.line([(sc(x), sc(y)) for x, y in pts], **kw)
def poly(pts, **kw): d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)

# ---------- warm kitchen wall: vertical gradient ----------
for y in range(0, 760):
    t = y / 760
    c = (int(252 - 38 * t), int(226 - 52 * t), int(186 - 62 * t))
    d.line([(0, sc(y)), (W, sc(y))], fill=c + (255,))
# soft window light from upper left
light = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ld = ImageDraw.Draw(light)
ld.polygon([(sc(90), sc(60)), (sc(430), sc(60)), (sc(760), sc(760)), (sc(260), sc(760))],
           fill=(255, 244, 200, 70))
img.paste(Image.alpha_composite(img.convert("RGBA"), light.filter(ImageFilter.GaussianBlur(sc(30)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# window with morning sky (left)
rrect(70, 66, 386, 392, 26, fill=(255, 248, 232), outline=(150, 96, 58), width=sc(10))
rrect(92, 88, 364, 370, 16, fill=(178, 222, 240))
ell(268, 108, 348, 188, fill=(255, 214, 92))                      # sun
for cx, cy, r in [(150, 150, 34), (196, 138, 26), (120, 300, 28), (168, 292, 22)]:
    ell(cx - r, cy - r * .55, cx + r, cy + r * .55, fill=(255, 255, 255, 225))
line([(228, 88), (228, 370)], fill=(150, 96, 58), width=sc(9))
line([(92, 229), (364, 229)], fill=(150, 96, 58), width=sc(9))
# little plant on the sill
rrect(296, 330, 356, 382, 8, fill=(196, 96, 62))
for a in (-50, -25, 0, 25, 50):
    ex, ey = 326 + 44 * math.sin(math.radians(a)), 330 - 52 * math.cos(math.radians(a))
    line([(326, 334), (ex, ey)], fill=(74, 148, 84), width=sc(7))
    ell(ex - 13, ey - 13, ex + 13, ey + 13, fill=(96, 176, 102))

# tile backsplash band
for ty in range(470, 700, 58):
    for tx in range(-30, 1024, 116):
        off = 58 if (ty // 58) % 2 else 0
        rrect(tx + off, ty, tx + off + 108, ty + 50, 8,
              fill=(214, 232, 222, 120), outline=(190, 210, 198, 110), width=sc(2))

# shelf with jars (right)
rrect(648, 252, 968, 272, 8, fill=(150, 96, 58))
for jx, jc, jh in [(672, (232, 150, 92), 92), (760, (150, 190, 170), 74), (842, (240, 196, 110), 104)]:
    rrect(jx, 252 - jh, jx + 66, 252, 14, fill=jc)
    rrect(jx + 8, 252 - jh - 16, jx + 58, 252 - jh + 4, 6, fill=(110, 70, 44))
    ell(jx + 12, 252 - jh + 18, jx + 34, 252 - 26, fill=(255, 255, 255, 70))
# hanging utensils
for ux in (700, 790, 880):
    line([(ux, 300), (ux, 356)], fill=(120, 120, 128), width=sc(6))
ell(672, 356, 728, 424, fill=(176, 182, 190), outline=(120, 120, 128), width=sc(4))   # ladle cup
rrect(772, 356, 808, 436, 16, fill=(196, 140, 84))                                     # spoon
for i in range(4):
    line([(862 + i * 12, 356), (862 + i * 12, 430)], fill=(140, 140, 148), width=sc(5))
line([(856, 430), (914, 430)], fill=(140, 140, 148), width=sc(6))                     # whisk base

# pendant lamp
line([(512, 0), (512, 74)], fill=(90, 70, 60), width=sc(6))
poly([(442, 140), (582, 140), (540, 74), (484, 74)], fill=(224, 106, 78))
ell(486, 128, 538, 168, fill=(255, 226, 140))

# ---------- counter ----------
rrect(-20, 700, 1044, 1044, 0, fill=(172, 112, 70))
rrect(-20, 700, 1044, 742, 0, fill=(196, 136, 88))
for gy in range(770, 1024, 64):
    line([(0, gy), (1024, gy)], fill=(150, 94, 58, 130), width=sc(3))
# flour dusting on counter
for _ in range(260):
    fx, fy = random.uniform(30, 994), random.uniform(726, 1000)
    r = random.uniform(2, 13)
    ell(fx - r, fy - r * .4, fx + r, fy + r * .4, fill=(255, 252, 246, random.randint(40, 150)))

# tipped flour sack (left) with spilled pile
poly([(96, 906), (120, 760), (246, 738), (282, 906)], fill=(238, 226, 200), outline=(196, 172, 136), width=sc(4))
poly([(120, 760), (246, 738), (238, 796), (132, 812)], fill=(255, 252, 244))
ell(150, 820, 230, 880, fill=(214, 178, 120))
for i, wd in enumerate((64, 46, 30)):
    line([(190 - wd // 2, 838 + i * 16), (190 + wd // 2, 838 + i * 16)], fill=(150, 110, 66), width=sc(6))
ell(252, 884, 448, 946, fill=(255, 252, 246))                       # spilled flour
ell(300, 862, 404, 922, fill=(255, 255, 250))

# mixing bowl + rolling pin + eggs (right)
poly([(742, 836), (958, 836), (918, 934), (782, 934)], fill=(96, 168, 178))
ell(742, 812, 958, 860, fill=(128, 198, 206))
ell(776, 806, 924, 848, fill=(255, 250, 238))                       # dough blob in bowl
ell(812, 786, 884, 830, fill=(255, 252, 244))
rrect(700, 946, 920, 978, 16, fill=(222, 176, 118))                # rolling pin
rrect(664, 954, 704, 970, 8, fill=(170, 116, 70)); rrect(916, 954, 956, 970, 8, fill=(170, 116, 70))
for ex, ey in [(660, 884), (706, 900), (664, 922)]:
    ell(ex - 22, ey - 28, ex + 22, ey + 28, fill=(252, 240, 222), outline=(222, 196, 160), width=sc(3))

# ---------- robot shadow ----------
ell(300, 916, 724, 986, fill=(90, 50, 30, 90))

# legs / feet (one foot turned out, comedic)
rrect(428, 824, 482, 918, 20, fill=(84, 128, 140))
rrect(542, 824, 596, 918, 20, fill=(84, 128, 140))
rrect(398, 896, 512, 954, 26, fill=(224, 106, 78))                  # shoe L
rrect(520, 896, 656, 954, 26, fill=(224, 106, 78))                  # shoe R (splayed)
rrect(398, 936, 512, 954, 9, fill=(255, 248, 238))                  # soles
rrect(520, 936, 656, 954, 9, fill=(255, 248, 238))
ell(416, 902, 478, 924, fill=(255, 255, 255, 90))
# flour footprints trailing left
for i in range(4):
    fx, fy = 356 - i * 62, 962 - (i % 2) * 22
    ell(fx - 24, fy - 12, fx + 24, fy + 12, fill=(255, 252, 246, 190 - i * 30))

# body: rounded cream shell with teal belly panel
rrect(372, 520, 652, 856, 110, fill=(250, 240, 222), outline=(196, 168, 132), width=sc(5))
rrect(428, 612, 596, 812, 70, fill=(128, 198, 196))
# chest heart-light (proud!) + buttons
hx, hy = 512, 668
ell(hx - 34, hy - 30, hx - 2, hy + 6, fill=(240, 92, 92))
ell(hx + 2, hy - 30, hx + 34, hy + 6, fill=(240, 92, 92))
poly([(hx - 32, hy - 6), (hx + 32, hy - 6), (hx, hy + 40)], fill=(240, 92, 92))
ell(hx - 20, hy - 24, hx - 6, hy - 10, fill=(255, 255, 255, 160))
for bx, bc in [(466, (240, 180, 80)), (512, (240, 120, 100)), (558, (120, 200, 140))]:
    ell(bx - 13, 742, bx + 13, 768, fill=bc, outline=(255, 255, 255), width=sc(3))
# apron strap + pocket with spoon
line([(420, 560), (604, 560)], fill=(224, 106, 78), width=sc(10))
rrect(560, 756, 628, 826, 12, fill=(255, 250, 240), outline=(220, 196, 164), width=sc(3))
line([(604, 762), (620, 712)], fill=(150, 150, 158), width=sc(7))
ell(606, 690, 638, 722, fill=(190, 196, 204))

# arms reaching forward to hold the loaf (drawn before loaf, hands after)
line([(392, 600), (300, 690), (330, 762)], fill=(84, 140, 152), width=sc(44), joint="curve")
line([(632, 600), (724, 690), (694, 762)], fill=(84, 140, 152), width=sc(44), joint="curve")
ell(362, 570, 422, 630, fill=(240, 180, 92))                        # shoulder caps
ell(602, 570, 662, 630, fill=(240, 180, 92))

# neck + head: big rounded screen face
rrect(478, 492, 546, 540, 14, fill=(120, 150, 158))
rrect(348, 238, 676, 522, 96, fill=(250, 240, 222), outline=(196, 168, 132), width=sc(5))
rrect(378, 272, 646, 492, 76, fill=(52, 66, 84))                    # face screen
# ears / side dials
ell(316, 356, 362, 430, fill=(240, 180, 92), outline=(196, 140, 70), width=sc(4))
ell(662, 356, 708, 430, fill=(240, 180, 92), outline=(196, 140, 70), width=sc(4))
ell(328, 380, 350, 406, fill=(224, 106, 78)); ell(674, 380, 696, 406, fill=(224, 106, 78))

# eyes: huge, glancing down-left at the loaf with pride
for ex in (452, 572):
    ell(ex - 52, 322, ex + 52, 426, fill=(255, 255, 255))
    ell(ex - 34, 356, ex + 18, 418, fill=(44, 54, 72))             # pupil low-left
    ell(ex - 24, 362, ex - 4, 384, fill=(255, 255, 255))
    ell(ex + 2, 396, ex + 14, 408, fill=(255, 255, 255, 200))
# raised happy brows
d.arc(box(402, 292, 502, 352), 200, 330, fill=(255, 214, 140), width=sc(11))
d.arc(box(522, 292, 622, 352), 210, 340, fill=(255, 214, 140), width=sc(11))
# open delighted mouth + tongue
d.pieslice(box(466, 414, 558, 492), 15, 165, fill=(255, 244, 226))
d.pieslice(box(488, 448, 536, 488), 0, 180, fill=(244, 130, 140))
# rosy cheeks
ell(396, 424, 452, 462, fill=(248, 150, 140, 190))
ell(572, 424, 628, 462, fill=(248, 150, 140, 190))

# tilted chef hat, flour-dusted, sliding comically
hat = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(hat)
for cx, cy, r in [(452, 196, 74), (540, 168, 88), (620, 200, 68), (512, 214, 80)]:
    hd.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(255, 253, 248, 255))
hd.rounded_rectangle(box(424, 222, 648, 282), sc(24), fill=(255, 253, 248, 255))
hd.rounded_rectangle(box(424, 252, 648, 282), sc(14), fill=(238, 228, 210, 255))
hat = hat.rotate(-9, center=(sc(536), sc(250)), resample=Image.BICUBIC)
img.paste(Image.alpha_composite(img.convert("RGBA"), hat).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# antenna poking out beside hat, star tip
line([(648, 258), (700, 176)], fill=(120, 150, 158), width=sc(9))
for a in range(5):
    ang = math.radians(-90 + a * 72); ang2 = math.radians(-90 + a * 72 + 36)
    poly([(700 + 30 * math.cos(ang), 158 + 30 * math.sin(ang)),
          (700 + 13 * math.cos(ang2), 158 + 13 * math.sin(ang2)),
          (700 + 30 * math.cos(ang + math.radians(72)), 158 + 30 * math.sin(ang + math.radians(72)))],
         fill=(255, 204, 84))

# ---------- THE LOAF: hilariously lopsided, held up front ----------
# domed and proud on the left, collapsed/sagging on the right, leaning
loaf = []
for i in range(25):  # top dome: high left peak sloping to a saggy right shoulder
    t = i / 24
    x = 296 + 428 * t
    peak = 606 + 96 * t * t                      # right side droops lower
    y = 848 - (848 - peak) * math.sin(math.pi * (0.08 + 0.84 * t)) ** 0.75
    loaf.append((x, y))
loaf += [(724, 812), (688, 852), (352, 852), (308, 838)]
poly(loaf, fill=(206, 138, 72), outline=(158, 96, 44), width=sc(6))
# crust shading: golden crown following the dome, darker sagging right flank
crown = [(x, y + 14) for x, y in loaf[:20]] + [(640, 790), (360, 790)]
poly(crown, fill=(228, 168, 96))
poly([(642, 692), (700, 742), (724, 800), (700, 848), (646, 848), (632, 762)], fill=(190, 122, 62))
line([(330, 838), (692, 838)], fill=(168, 102, 50), width=sc(10))  # baked base line
# flour dusting on crust
for _ in range(90):
    fx, fy = random.uniform(330, 690), random.uniform(622, 800)
    r = random.uniform(3, 15)
    ell(fx - r, fy - r * .45, fx + r, fy + r * .45, fill=(255, 250, 238, random.randint(50, 150)))
# scoring slashes (uneven, one huge, one tiny)
for (x0, y0, x1, y1, wd) in [(386, 700, 492, 652, 17), (500, 716, 588, 680, 13), (606, 736, 652, 720, 9)]:
    line([(x0, y0), (x1, y1)], fill=(252, 232, 196), width=sc(wd))
    line([(x0, y0 + 8), (x1, y1 + 8)], fill=(170, 106, 50), width=sc(4))
# a brave little sprout of steam-hearts
for sx, sy, ss in [(336, 566, 18), (700, 588, 22), (640, 540, 15)]:
    ell(sx - ss, sy - ss * .8, sx - 2, sy + 2, fill=(255, 150, 150, 215))
    ell(sx + 2, sy - ss * .8, sx + ss, sy + 2, fill=(255, 150, 150, 215))
    poly([(sx - ss + 4, sy - 2), (sx + ss - 4, sy - 2), (sx, sy + ss)], fill=(255, 150, 150, 215))

# hands gripping loaf sides (three-finger mitts)
for hx, flip in [(318, 1), (706, -1)]:
    ell(hx - 40, 726, hx + 40, 806, fill=(250, 240, 222), outline=(196, 168, 132), width=sc(4))
    for i in range(3):
        fx = hx + flip * (6 + i * 4); fy = 740 + i * 22
        line([(fx, fy), (fx + flip * 34, fy + 6)], fill=(196, 168, 132), width=sc(5))

# ---------- flour chaos: splats on robot, puffs, flying specks ----------
for _ in range(46):  # on shell/body edges, kept off the face screen
    fx = random.choice([random.uniform(356, 400), random.uniform(624, 668),
                        random.uniform(380, 644)])
    fy = random.uniform(250, 520) if fx < 400 or fx > 624 else random.uniform(500, 620)
    r = random.uniform(3, 14)
    ell(fx - r, fy - r * .5, fx + r, fy + r * .5, fill=(255, 255, 252, random.randint(80, 190)))
ell(356, 300, 404, 344, fill=(255, 255, 252, 210))                  # splat on shell edge
ell(618, 452, 662, 490, fill=(255, 255, 252, 190))                  # cheek-edge splat
for _ in range(16):  # light dusting only on the screen corners
    fx = random.choice([random.uniform(386, 430), random.uniform(596, 640)])
    fy = random.uniform(284, 484); r = random.uniform(2, 6)
    ell(fx - r, fy - r, fx + r, fy + r, fill=(255, 255, 252, random.randint(70, 140)))
for cx, cy, r in [(268, 560, 44), (756, 540, 52), (214, 660, 34), (812, 652, 38), (512, 170, 30)]:
    for _ in range(7):
        px, py = cx + random.uniform(-r, r) * .7, cy + random.uniform(-r, r) * .45
        pr = random.uniform(r * .35, r * .7)
        ell(px - pr, py - pr * .7, px + pr, py + pr * .7, fill=(255, 253, 248, 120))
for _ in range(240):  # airborne specks
    fx, fy = random.uniform(60, 964), random.uniform(120, 880)
    r = random.uniform(1.5, 5)
    ell(fx - r, fy - r, fx + r, fy + r, fill=(255, 255, 252, random.randint(90, 220)))
# sparkle stars of pride
for sx, sy, ss in [(250, 430, 26), (786, 420, 30), (842, 300, 20), (188, 300, 18)]:
    poly([(sx, sy - ss), (sx + ss * .28, sy - ss * .28), (sx + ss, sy), (sx + ss * .28, sy + ss * .28),
          (sx, sy + ss), (sx - ss * .28, sy + ss * .28), (sx - ss, sy), (sx - ss * .28, sy - ss * .28)],
         fill=(255, 210, 96, 235))

# gentle vignette
vig = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(vig)
vd.ellipse(box(-260, -200, 1284, 1224), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(sc(120)))
dark = Image.new("RGB", (W, H), (120, 70, 40))
img = Image.composite(img, Image.blend(img, dark, 0.35), vig)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png", img.size)
