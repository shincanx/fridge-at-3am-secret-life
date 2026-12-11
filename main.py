#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Draws (pure PIL, no external assets) the inside of a fridge at 3 a.m.:
the leftovers are holding an emergency meeting on the middle shelf,
a milk carton stands guard at the door with a torch, and below them
a cake with one slice already gone pretends it was never touched.
One frame, one joke, no text in the image at all.
Writes exactly one file: $MAKEFUN_OUTPUT_DIR/entry.png (1024x1024).
"""
import os
from PIL import Image, ImageDraw

S = 2                      # supersample factor
W = H = 1024 * S
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

# --- palette ---------------------------------------------------------------
NIGHT   = (10, 16, 38)     # kitchen at night, outside the fridge
NIGHT2  = (16, 24, 54)
WALL    = (232, 238, 244)  # fridge interior wall, lit
WALL_SH = (198, 210, 220)
SHELF   = (176, 190, 202)
SHELF_E = (140, 154, 168)
GLOW    = (255, 244, 205)  # warm bulb light
BEAM    = (255, 238, 150)
DARK    = (24, 28, 36)
WHITE   = (250, 250, 248)
EYE     = (28, 30, 34)

img = Image.new("RGB", (W, H), NIGHT)
d = ImageDraw.Draw(img, "RGBA")

def R(x):  # scale helper
    return x * S

def rrect(box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle([R(v) for v in box], radius=R(rad), fill=fill,
                        outline=outline, width=R(width))

def ell(box, fill=None, outline=None, width=1):
    d.ellipse([R(v) for v in box], fill=fill, outline=outline, width=R(width))

def poly(points, fill=None, outline=None, width=1):
    d.polygon([(R(x), R(y)) for x, y in points], fill=fill, outline=outline,
              width=R(width))

def line(points, fill, width=1):
    d.line([(R(x), R(y)) for x, y in points], fill=fill, width=R(width))

def eyes(cx, cy, gap, r, look=(0, 0)):
    """Two little worried eyes, optionally glancing sideways."""
    for sx in (-1, 1):
        ex = cx + sx * gap + look[0]
        ey = cy + look[1]
        ell((ex - r, ey - r, ex + r, ey + r), fill=WHITE)
        ell((ex - r * 0.55 + look[0] * 0.4, ey - r * 0.55,
             ex + r * 0.55 + look[0] * 0.4, ey + r * 0.55), fill=EYE)

def mouth(cx, cy, w, kind="worried"):
    if kind == "worried":
        d.arc([R(cx - w), R(cy - w * 0.5), R(cx + w), R(cy + w * 0.5)],
              200, 340, fill=EYE, width=R(2))
    elif kind == "flat":
        line([(cx - w, cy), (cx + w, cy)], fill=EYE, width=2)
    elif kind == "o":
        ell((cx - w * 0.5, cy - w * 0.5, cx + w * 0.5, cy + w * 0.5), fill=EYE)

# --- night kitchen around the fridge ---------------------------------------
for i in range(60):  # faint stars / dust in the dark kitchen
    x = (i * 173) % 1024
    y = (i * 97) % 1024
    if x < 60 or x > 964 or y < 40 or y > 984:
        ell((x, y, x + 2, y + 2), fill=(70, 84, 120))
# kitchen counter hint at the bottom corners
poly([(0, 1024), (0, 940), (120, 940), (150, 1024)], fill=NIGHT2)
poly([(1024, 1024), (1024, 940), (904, 940), (874, 1024)], fill=NIGHT2)

# --- fridge body -----------------------------------------------------------
rrect((58, 36, 966, 990), 26, fill=(58, 72, 92), outline=(30, 38, 54), width=3)
rrect((76, 54, 948, 972), 18, fill=WALL)
# door gap on the right: a sliver of dark kitchen + the guard's torch light
rrect((880, 54, 948, 972), 18, fill=(14, 20, 36))
d.rectangle([R(880), R(54), R(896), R(972)], fill=(30, 40, 60))

# warm light wash from the bulb at the top
for i, a in enumerate(range(90, 0, -6)):
    d.ellipse([R(512 - 480 + i * 4), R(60 - 30 + i * 2),
               R(512 + 480 - i * 4), R(430 - i * 2)],
              fill=GLOW + (a // 6,))
# bulb
ell((492, 66, 532, 96), fill=(255, 250, 220), outline=(230, 200, 120), width=2)
ell((500, 74, 524, 88), fill=(255, 255, 240))

# --- wall clock: 3:00 -------------------------------------------------------
ell((700, 84, 772, 156), fill=WHITE, outline=DARK, width=3)
line([(736, 120), (736, 98)], fill=DARK, width=3)   # hand to 12
line([(736, 120), (758, 120)], fill=DARK, width=3)  # hand to 3
ell((732, 116, 740, 124), fill=DARK)
for ang, (tx, ty) in [(0, (736, 92)), (90, (764, 120)), (180, (736, 148)), (270, (708, 120))]:
    ell((tx - 2, ty - 2, tx + 2, ty + 2), fill=DARK)

# --- shelves ---------------------------------------------------------------
for sy in (300, 560, 800):
    d.rectangle([R(76), R(sy), R(880), R(sy + 16)], fill=SHELF)
    d.rectangle([R(76), R(sy + 16), R(880), R(sy + 20)], fill=SHELF_E)

# ================= TOP SHELF: sleepy jars, egg carton ======================
# jam jar (dozing, lid askew)
rrect((120, 210, 200, 292), 12, fill=(178, 58, 58), outline=DARK, width=3)
rrect((132, 196, 188, 216), 6, fill=(240, 210, 90), outline=DARK, width=2)
poly([(150, 196), (186, 188), (196, 200), (140, 206)], fill=(240, 210, 90))
eyes(160, 250, 14, 7)
line([(150, 272), (170, 272)], fill=EYE, width=2)  # sleepy flat mouth
# pickle jar
rrect((222, 200, 300, 292), 12, fill=(96, 140, 60), outline=DARK, width=3)
rrect((234, 186, 288, 206), 6, fill=(200, 200, 200), outline=DARK, width=2)
ell((244, 232, 268, 262), fill=(150, 190, 80), outline=DARK, width=2)
ell((268, 244, 286, 270), fill=(150, 190, 80), outline=DARK, width=2)
eyes(261, 216, 13, 6)
# egg carton, one egg peeking out
rrect((330, 236, 470, 292), 10, fill=(214, 190, 150), outline=DARK, width=3)
for ex in (356, 392, 428):
    ell((ex - 13, 214, ex + 13, 244), fill=(252, 246, 230), outline=DARK, width=2)
ell((384, 220, 400, 236), fill=WHITE)  # the peeking egg's face
ell((387, 226, 392, 232), fill=EYE)
ell((394, 226, 399, 232), fill=EYE)
d.arc([R(388), R(232), R(398), R(240)], 20, 160, fill=EYE, width=R(2))
# butter dish
rrect((500, 246, 620, 292), 8, fill=(250, 240, 190), outline=DARK, width=3)
rrect((516, 226, 604, 250), 8, fill=(255, 226, 130), outline=DARK, width=2)
eyes(560, 268, 16, 6)
mouth(560, 280, 8, "flat")
# small milk bottle, asleep leaning on the butter
poly([(650, 292), (656, 232), (668, 214), (684, 214), (696, 232), (702, 292)],
     fill=(245, 245, 240))
rrect((664, 204, 688, 216), 4, fill=(70, 130, 200), outline=DARK, width=2)
eyes(676, 258, 12, 6)
d.arc([R(668), R(268), R(684), R(278)], 20, 160, fill=EYE, width=R(2))
line([(702, 250), (716, 226)], fill=DARK, width=3)  # leaning arm

# ================= MIDDLE SHELF: THE EMERGENCY MEETING ====================
# rug of crumbs under the meeting (a tiny "table" of a cracker)
ell((400, 520, 660, 556), fill=(222, 196, 140), outline=(180, 150, 100), width=2)

# --- speaker: a wedge of cheese standing on a cracker podium ---
poly([(500, 470), (560, 470), (560, 520), (500, 520)], fill=(255, 214, 90),
     outline=DARK, width=3)
poly([(500, 470), (530, 440), (560, 470)], fill=(255, 226, 130), outline=DARK, width=3)
ell((516, 486, 528, 498), fill=(230, 170, 40))
ell((538, 496, 548, 506), fill=(230, 170, 40))
eyes(530, 462, 11, 6)
mouth(530, 476, 7, "o")  # mid-speech
line([(500, 492), (478, 506)], fill=DARK, width=3)  # pointing arm
line([(560, 492), (582, 506)], fill=DARK, width=3)
# podium cracker
rrect((486, 520, 574, 536), 6, fill=(196, 150, 90), outline=DARK, width=2)

# --- audience: leftovers in a semicircle, all facing the cheese ---
def tub(cx, base_y, w, h, lid, body, face_y):
    rrect((cx - w // 2, base_y - h, cx + w // 2, base_y), 10, fill=body,
          outline=DARK, width=3)
    rrect((cx - w // 2 - 4, base_y - h - 12, cx + w // 2 + 4, base_y - h + 2),
          6, fill=lid, outline=DARK, width=2)
    eyes(cx, face_y, 12, 6)

tub(330, 520, 92, 62, (90, 160, 220), (170, 210, 235), 492)   # blue tub, left
tub(240, 520, 80, 54, (220, 90, 90), (235, 170, 160), 494)    # red tub, far left
tub(730, 520, 92, 62, (90, 180, 120), (170, 220, 180), 492)   # green tub, right
tub(812, 520, 76, 52, (230, 180, 90), (240, 210, 150), 496)   # yellow tub, far right
# a bowl of soup, lid lifted like a raised hand
ell((640, 486, 700, 520), fill=(250, 240, 220), outline=DARK, width=3)
ell((646, 490, 694, 506), fill=(220, 120, 60))
eyes(670, 512, 11, 5)
line([(694, 492), (716, 470)], fill=DARK, width=3)
ell((712, 458, 734, 474), fill=(200, 200, 200), outline=DARK, width=2)  # raised lid
# a takeaway box leaning in, listening hard
poly([(150, 520), (158, 470), (222, 470), (230, 520)], fill=(245, 235, 210),
     outline=DARK)
line([(158, 470), (230, 470)], fill=DARK, width=3)
eyes(190, 498, 13, 6)
mouth(190, 512, 7, "worried")
# speech dots above the cheese: the meeting is mid-sentence
for (dx, dy, dr) in [(586, 436, 5), (606, 420, 7), (630, 402, 9)]:
    ell((dx - dr, dy - dr, dx + dr, dy + dr), fill=WHITE, outline=DARK, width=2)

# ================= THE MILK, STANDING GUARD AT THE DOOR ===================
# The guard stands INSIDE the fridge by the door gap, torch beam sweeping
# left across the bottom shelf toward the cake, catching the crumb trail.
poly([(888, 648), (620, 596), (620, 716), (888, 664)], fill=BEAM + (95,))
poly([(888, 652), (660, 622), (660, 692), (888, 660)], fill=BEAM + (130,))
# milk carton guard: tall, upright, cap like a helmet
poly([(768, 800), (774, 660), (788, 624), (822, 624), (836, 660), (842, 800)],
     fill=(245, 245, 240))
poly([(788, 624), (822, 624), (814, 606), (796, 606)], fill=(70, 130, 200))
rrect((792, 596, 818, 610), 4, fill=(50, 100, 170), outline=DARK, width=2)
# carton label stripe (plain, no words)
d.rectangle([R(774), R(700), R(836), R(740)], fill=(70, 130, 200))
ell((792, 712, 818, 730), fill=WHITE)
# stern guard face
eyes(805, 668, 13, 7)
line([(792, 688), (818, 688)], fill=EYE, width=3)  # flat stern mouth
d.arc([R(788), R(656), R(822), R(668)], 200, 340, fill=DARK, width=R(2))  # brow
# arm holding the torch out toward the dark door gap
line([(836, 690), (872, 660)], fill=DARK, width=4)
rrect((860, 640, 888, 668), 6, fill=(60, 60, 66), outline=DARK, width=2)
ell((882, 644, 894, 664), fill=(255, 246, 180), outline=DARK, width=2)
# feet planted wide
ell((766, 796, 798, 812), fill=DARK)
ell((812, 796, 844, 812), fill=DARK)

# ================= BOTTOM SHELF: THE CAKE =================================
# cake plate
ell((300, 890, 560, 922), fill=(240, 240, 235), outline=DARK, width=3)
# cake body: a whole round cake with ONE wedge already gone
ell((320, 812, 540, 890), fill=(150, 90, 70), outline=DARK, width=3)
d.pieslice([R(320), R(812), R(540), R(890)], 288, 360, fill=(240, 240, 235))
d.pieslice([R(320), R(812), R(540), R(890)], 288, 360, outline=DARK, width=R(3))
# frosting top (minus the missing wedge)
d.pieslice([R(326), R(806), R(534), R(872)], 0, 288, fill=(255, 220, 230))
d.pieslice([R(326), R(806), R(534), R(872)], 0, 288, outline=DARK, width=R(3))
# cherry on top
ell((418, 800, 444, 826), fill=(200, 30, 40), outline=DARK, width=2)
line([(431, 802), (444, 786)], fill=(40, 120, 50), width=3)
# the missing wedge: a lonely plate with crumbs where the slice went
ell((560, 884, 640, 912), fill=(235, 235, 230), outline=DARK, width=2)
for (cx, cy) in [(592, 892), (606, 900), (584, 902)]:
    ell((cx - 3, cy - 3, cx + 3, cy + 3), fill=(150, 90, 70))
# cake's nervous face, glancing sideways at the empty plate
eyes(430, 848, 16, 7, look=(5, 0))
mouth(430, 866, 8, "worried")
# a fork, abandoned mid-crime, leaning on the plate
line([(560, 850), (600, 912)], fill=(180, 180, 185), width=4)
for dx in (-8, 0, 8):
    line([(560 + dx, 850), (566 + dx, 836)], fill=(180, 180, 185), width=3)
# carrot bunch, watching from the corner
poly([(660, 800), (700, 890), (712, 890), (700, 800)], fill=(240, 120, 40),
     outline=DARK)
poly([(676, 800), (690, 770), (700, 800)], fill=(60, 160, 70))
poly([(690, 800), (706, 766), (716, 800)], fill=(80, 180, 80))
eyes(692, 836, 11, 6)
# crumbs trailing from the cake toward the door, like footprints of the thief
for i, (cx, cy) in enumerate([(640, 920), (668, 928), (700, 934), (736, 938),
                              (772, 940), (806, 938)]):
    r = 5 - i // 3
    ell((cx - r, cy - r, cx + r, cy + r), fill=(150, 90, 70))

# --- soft vignette + cold night edge ---------------------------------------
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dv = ImageDraw.Draw(vig)
dv.rectangle([0, 0, W, R(30)], fill=(10, 16, 38, 60))
dv.rectangle([0, H - R(30), W, H], fill=(10, 16, 38, 60))
img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")

img = img.resize((1024, 1024), Image.LANCZOS)
os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
