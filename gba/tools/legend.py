# python3 tools/legend.py [--png DIR]: draws the late legends (#106 THALASSOR, the sea sleeper; #107 CAELITH, the sky sleeper) as 64x64 sprites, front and back,
# from layered shapes: each part has a 3-step colour ramp, light from the top left, a dark outline round the whole creature
# and a darker seam where a part overlaps the one behind it. Writes them into data/art.c.gz (the art tables, kept gzipped) after the first 105 creatures.
# Redraws of those 105 go in REDRAWN. python3 tools/legend.py --sheet DIR [N ...] (default 1 to 10) puts old and new side by side; run it before writing.
import gzip
import math, re, sys
from PIL import Image, ImageDraw

OUT = (16, 22, 48)  # outline
RAMPS = {
    'body': [(28, 52, 112), (44, 92, 176), (86, 146, 222)],
    'belly': [(170, 160, 120), (232, 222, 184), (232, 222, 184)],
    'fin': [(22, 128, 140), (54, 196, 196), (150, 236, 228)],
    'horn': [(150, 136, 110), (226, 216, 190), (226, 216, 190)],
    'foam': [(150, 200, 230), (226, 242, 250), (226, 242, 250)],
    'plume': [(168, 176, 200), (232, 236, 244), (255, 255, 255)],
    'gold': [(176, 120, 32), (232, 184, 56), (252, 228, 120)],
    'sky': [(48, 112, 184), (96, 168, 232), (168, 216, 248)],
    'leaf': [(24, 104, 80), (56, 168, 88), (152, 224, 112)],
    'hide': [(32, 80, 96), (64, 128, 112), (120, 184, 136)],  # shadows lean blue, light leans yellow-green
    'mint': [(112, 168, 168), (192, 232, 208), (192, 232, 208)],
    'thorn': [(88, 48, 104), (160, 80, 136), (232, 136, 168)],
    'coat': [(136, 32, 64), (216, 76, 40), (248, 144, 48)],  # shadows lean crimson, light leans orange
    'char': [(56, 32, 64), (96, 52, 80), (152, 84, 96)],
}

def bez(p, t):  # quadratic or cubic bezier point
    if len(p) == 3: (a, b), (c, d), (e, f) = p; u = 1 - t; return (u*u*a + 2*u*t*c + t*t*e, u*u*b + 2*u*t*d + t*t*f)
    (a, b), (c, d), (e, f), (g, h) = p; u = 1 - t
    return (u**3*a + 3*u*u*t*c + 3*u*t*t*e + t**3*g, u**3*b + 3*u*u*t*d + 3*u*t*t*f + t**3*h)

class Sprite:
    def __init__(s): s.layers = []  # (ramp, mask)
    def mask(s): return Image.new('1', (64, 64), 0)
    def add(s, ramp, draw):
        m = s.mask(); draw(ImageDraw.Draw(m)); s.layers.append((ramp, m)); return m
    def tube(s, ramp, pts, r0, r1, n=40):  # a thick curve that tapers from r0 to r1
        def d(g):
            for i in range(n + 1):
                t = i / n; x, y = bez(pts, t); r = r0 + (r1 - r0) * t
                g.ellipse((x - r, y - r, x + r, y + r), fill=1)
        return s.add(ramp, d)
    def poly(s, ramp, pts): return s.add(ramp, lambda g: g.polygon(pts, fill=1))
    def oval(s, ramp, box): return s.add(ramp, lambda g: g.ellipse(box, fill=1))
    def render(s, glow=(), out=OUT):  # out: the outline's colour
        px = [[None] * 64 for _ in range(64)]; who = [[-1] * 64 for _ in range(64)]
        for k, (ramp, m) in enumerate(s.layers):
            for y in range(64):
                for x in range(64):
                    if m.getpixel((x, y)): who[y][x] = k
        def inside(k, x, y): return 0 <= x < 64 and 0 <= y < 64 and s.layers[k][1].getpixel((x, y))
        for y in range(64):
            for x in range(64):
                k = who[y][x]
                if k < 0: continue
                ramp = RAMPS[s.layers[k][0]]
                if not inside(k, x + 2, y + 2) or not inside(k, x + 1, y + 1): c = ramp[0]   # shade on the bottom right
                elif not inside(k, x - 1, y - 1) or not inside(k, x - 2, y - 1): c = ramp[2]  # light on the top left
                else: c = ramp[1]
                if any(0 <= x + dx < 64 and 0 <= y + dy < 64 and who[y + dy][x + dx] >= 0 and who[y + dy][x + dx] < k and not inside(k, x + dx, y + dy)
                       for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) and s.layers[k][0] != 'foam':
                    c = ramp[0] if c != ramp[0] else out  # a seam where this part sits over the one behind
                px[y][x] = c
        for (x, y, c) in glow: px[y][x] = c
        img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
        for y in range(64):
            for x in range(64):
                if px[y][x]: img.putpixel((x, y), px[y][x] + (255,))
                elif any(0 <= x + dx < 64 and 0 <= y + dy < 64 and px[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    img.putpixel((x, y), out + (255,))
        return img

EYE, GLOW, WHITE = (250, 250, 240), (120, 250, 240), (250, 250, 240)
GOLD_LINE = (252, 228, 120)

def thalassor_front():
    s = Sprite()
    s.poly('fin', [(46, 38), (63, 14), (62, 26), (64, 30), (58, 42)])               # far pectoral fin, raised behind like a wing
    for (x, y) in ((40, 20), (47, 25), (53, 32), (57, 40)):                           # the crest down its back, only the tips show
        s.poly('fin', [(x - 4, y + 3), (x + 7, y - 3), (x + 2, y + 6)])
    s.poly('horn', [(26, 12), (40, 3), (36, 10), (30, 16)])                           # swept-back horn
    s.poly('fin', [(14, 12), (19, 3), (23, 10), (28, 5), (30, 14)])                   # crown fin
    s.tube('body', [(46, 60), (62, 44), (46, 26), (24, 20)], 11, 6)                   # body and neck in one S
    s.tube('belly', [(38, 60), (52, 46), (40, 32), (22, 24)], 6, 3)                   # pale throat and belly
    s.oval('body', (11, 11, 31, 26))                                                  # head
    s.poly('body', [(2, 20), (14, 15), (16, 25), (4, 24)])                            # long snout
    s.poly('fin', [(34, 40), (22, 44), (16, 53), (28, 50), (38, 47)])                 # near flipper
    s.oval('foam', (4, 55, 30, 64)); s.oval('foam', (24, 57, 64, 64))                 # the wave it rides
    glow = [(17, 16, OUT), (18, 16, GLOW), (19, 16, EYE), (17, 17, OUT), (18, 17, OUT), (19, 17, GLOW)]       # a narrow glowing eye
    glow += [(x, 23, OUT) for x in range(4, 12)] + [(12, 22, OUT), (13, 22, OUT)]                              # the mouth line
    glow += [(x, y, GLOW) for (x, y) in ((50, 54), (53, 50), (55, 46), (55, 42), (54, 38))]                    # glowing marks on the flank
    return s.render(glow)

def thalassor_back():  # seen from behind and a little left: the crest is on top now, the face turned away
    s = Sprite()
    s.poly('fin', [(18, 40), (0, 16), (2, 30), (0, 34), (8, 46)])                    # far fin, raised
    s.poly('horn', [(40, 12), (26, 0), (30, 9), (36, 16)])                            # horn
    s.tube('body', [(20, 70), (-2, 46), (18, 24), (42, 18)], 14, 8)                   # body and neck, mirrored S, bigger
    s.oval('body', (34, 6, 58, 26))                                                   # back of the head
    s.oval('body', (50, 13, 64, 24))                                                  # the snout, turned away
    for (x, y) in ((24, 18), (15, 24), (8, 32), (5, 41), (6, 50)):                    # crest along the near side of the neck
        s.poly('fin', [(x + 4, y + 4), (x - 6, y - 3), (x - 1, y + 7)])
    s.poly('fin', [(38, 6), (42, 0), (46, 6), (52, 2), (52, 10)])                     # crown fin
    s.poly('fin', [(26, 46), (46, 44), (62, 54), (44, 58), (28, 56)])                 # near flipper, swept back
    glow = [(x, y, GLOW) for (x, y) in ((14, 48), (13, 44), (14, 40), (17, 36), (21, 33))]
    return s.render(glow)

def fan(s, root, tips, r0=3, tip_sky=2):  # a wing: one tapered feather per tip, the outermost in sky blue
    for k, (x, y) in enumerate(tips):
        mx, my = (root[0] + x) / 2, (root[1] + y) / 2 - 3
        s.tube('sky' if k >= len(tips) - tip_sky else 'plume', [root, (mx, my), (x, y)], r0, 1)

def caelith_front():  # #107, the sky sleeper: a great white bird, gold crest, sky-blue wingtips and streamers
    s = Sprite()
    fan(s, (36, 28), [(48, 34), (54, 26), (58, 16), (60, 6), (56, 0)])                        # far wing, raised behind
    for (x, y) in ((58, 63), (50, 64), (42, 63)):                                              # tail streamers
        s.tube('sky', [(38, 46), (44, 54), (x - 6, y - 4), (x, y)], 3, 1)
    for (x, y) in ((30, 0), (34, 4), (36, 9)):                                                 # crest plumes, swept back
        s.tube('gold', [(20, 10), (x - 6, y + 2), (x, y)], 2, 1)
    s.tube('plume', [(36, 48), (36, 36), (26, 24)], 9, 8)                                       # body, a teardrop
    s.tube('plume', [(26, 26), (22, 18), (18, 14)], 6, 5)                                       # neck
    s.oval('plume', (10, 6, 26, 21))                                                           # head
    s.poly('gold', [(2, 15), (10, 11), (12, 17), (6, 19)])                                     # hooked beak
    s.tube('gold', [(22, 26), (28, 30), (36, 30)], 1, 1)                                       # gold collar
    s.poly('gold', [(30, 54), (28, 60), (32, 58), (35, 62), (36, 54)])                          # talons
    fan(s, (32, 32), [(20, 44), (12, 42), (5, 36), (1, 28), (2, 20)], 4)                       # near wing, spread low and out
    glow = [(15, 12, OUT), (16, 12, GLOW), (15, 13, OUT), (16, 13, OUT)]                       # eye
    return s.render(glow)

def caelith_back():
    s = Sprite()
    for (x, y) in ((22, 64), (32, 66), (42, 64)):
        s.tube('sky', [(32, 50), (32, 56), (x, y)], 3, 1)
    fan(s, (26, 30), [(16, 44), (8, 38), (2, 28), (0, 16), (4, 4)], 4)                          # left wing
    fan(s, (38, 30), [(48, 44), (56, 38), (62, 28), (64, 16), (60, 4)], 4)                      # right wing
    for (x, y) in ((26, 0), (32, -2), (38, 0)):
        s.tube('gold', [(32, 12), ((32 + x) / 2, 6), (x, y)], 2, 1)
    s.tube('plume', [(32, 56), (33, 42), (32, 26)], 10, 6)                                      # back, tapering to the neck
    s.oval('plume', (25, 8, 39, 24))                                                           # back of the head
    glow = [(32, y, OUT) for y in range(32, 54, 3)]                                            # spine feathers
    return s.render(glow)

LINE, RED = (12, 36, 48), (216, 56, 72)  # the grass line's outline and eye

def stroke(a, b, c):  # one-pixel line, as glow pixels
    n = max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1)
    return [(round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n), c) for i in range(n + 1)]

def eye(x, y):  # a narrow eye under a heavy brow
    return stroke((x - 1, y - 1), (x + 3, y), LINE) + [(x, y, EYE), (x + 1, y, RED), (x + 2, y, LINE), (x + 1, y + 1, LINE)]

def spikes(s, spots):  # thorns: (base x, base y, tip x, tip y)
    for (x, y, tx, ty) in spots: s.poly('thorn', [(x - 3, y + 2), (tx, ty), (x + 4, y + 3)])

def leaf(s, pts): s.poly('leaf', pts)

def sprigling_front():  # #1: a small sitting cub under two wide head leaves, half asleep
    s = Sprite()
    s.tube('hide', [(44, 52), (62, 52), (58, 36)], 4, 2)
    leaf(s, [(58, 38), (52, 30), (62, 24), (62, 34)])                                          # tail leaf
    s.oval('hide', (20, 34, 50, 60))                                                           # body
    s.oval('mint', (22, 42, 36, 58))                                                           # chest
    s.oval('hide', (36, 44, 54, 61))                                                           # haunch
    s.oval('hide', (38, 55, 52, 62)); s.oval('hide', (17, 53, 29, 62))                         # feet
    s.oval('hide', (8, 22, 40, 47))                                                            # head
    s.oval('mint', (9, 36, 23, 46))                                                            # muzzle
    leaf(s, [(26, 25), (18, 10), (6, 5), (1, 8), (5, 19), (15, 26)])
    leaf(s, [(26, 25), (34, 9), (48, 2), (62, 4), (55, 18), (40, 26)])
    s.tube('leaf', [(25, 30), (24, 24), (27, 19)], 2, 1)                                       # stem
    glow = stroke((24, 23), (6, 10), RAMPS['leaf'][0]) + stroke((29, 23), (54, 8), RAMPS['leaf'][0])
    glow += eye(14, 33) + stroke((10, 42), (17, 42), LINE) + [(11, 38, LINE)]
    return s.render(glow, LINE)

def sprigling_back():
    s = Sprite()
    s.tube('hide', [(20, 56), (0, 54), (6, 34)], 6, 2)
    leaf(s, [(6, 36), (1, 26), (8, 18), (13, 30)])
    s.oval('hide', (12, 34, 52, 72))
    s.oval('hide', (20, 18, 52, 46))
    leaf(s, [(36, 22), (27, 7), (12, 3), (4, 7), (9, 18), (24, 24)])
    leaf(s, [(36, 22), (44, 7), (56, 2), (62, 6), (59, 18), (46, 25)])
    s.tube('leaf', [(36, 30), (35, 22), (37, 16)], 2, 1)
    glow = stroke((33, 20), (9, 8), RAMPS['leaf'][0]) + stroke((40, 20), (57, 7), RAMPS['leaf'][0])
    glow += stroke((34, 46), (32, 62), RAMPS['hide'][0])                                       # spine
    return s.render(glow, LINE)

def bramblet_front():  # #2: a lean prowler, head low, back arched and thorned
    s = Sprite()
    s.tube('hide', [(32, 42), (28, 50), (32, 59)], 4, 3)                                       # far legs
    s.tube('hide', [(54, 40), (62, 50), (58, 59)], 4, 3)
    s.tube('hide', [(52, 34), (64, 26), (56, 10)], 4, 2)                                       # tail
    leaf(s, [(57, 13), (46, 8), (50, 1), (59, 4)])
    spikes(s, [(24, 30, 26, 12), (33, 25, 39, 7), (42, 26, 52, 12), (50, 32, 62, 25)])
    s.tube('hide', [(22, 40), (36, 22), (50, 38)], 9, 9)                                       # arched body
    s.tube('mint', [(20, 45), (32, 40), (42, 43)], 4, 2)                                       # belly
    s.tube('hide', [(46, 40), (58, 50), (46, 59)], 7, 3)                                       # near hind leg
    s.tube('hide', [(24, 40), (20, 50), (14, 59)], 6, 3)                                       # near fore leg
    s.oval('hide', (8, 56, 20, 62)); s.oval('hide', (38, 56, 50, 62))                          # paws
    leaf(s, [(17, 33), (24, 19), (34, 16), (30, 28), (23, 37)])                                # swept-back ear leaf
    s.oval('hide', (6, 31, 27, 48))                                                            # head
    s.poly('mint', [(2, 42), (10, 39), (19, 46), (12, 50), (4, 47)])                           # jaw
    glow = eye(11, 37) + stroke((3, 45), (14, 45), LINE) + [(5, 46, EYE), (10, 46, EYE)]
    glow += stroke((21, 33), (31, 19), RAMPS['leaf'][0])
    return s.render(glow, LINE)

def bramblet_back():
    s = Sprite()
    s.tube('hide', [(16, 56), (-2, 40), (8, 16)], 5, 2)
    leaf(s, [(8, 19), (1, 10), (8, 1), (15, 10)])
    s.tube('hide', [(22, 70), (14, 40), (42, 30)], 15, 10)
    s.tube('hide', [(46, 40), (52, 50), (58, 58)], 5, 3)                                       # fore leg
    leaf(s, [(38, 22), (26, 14), (22, 3), (36, 8), (46, 18)])                                  # far ear leaf
    s.oval('hide', (36, 15, 58, 36))
    s.poly('mint', [(52, 24), (62, 29), (60, 34), (50, 33)])                                   # jaw, turned away
    leaf(s, [(46, 20), (48, 8), (60, 2), (58, 13), (52, 23)])
    spikes(s, [(36, 32, 24, 20), (27, 38, 12, 28), (23, 47, 6, 40), (23, 57, 7, 53)])
    glow = stroke((43, 17), (26, 7), RAMPS['leaf'][0]) + stroke((50, 18), (57, 6), RAMPS['leaf'][0])
    return s.render(glow, LINE)

def thornwarden_front():  # #3: a tall forest guard, deep chest, leaf mane, a branching thorn crest
    s = Sprite()
    s.tube('hide', [(34, 42), (38, 50), (34, 60)], 4, 3)                                       # far legs
    s.tube('hide', [(56, 38), (62, 48), (60, 59)], 5, 3)
    s.tube('thorn', [(21, 18), (34, 16), (46, 1)], 3, 1)                                       # far crest branch
    s.tube('thorn', [(23, 19), (42, 24), (62, 10)], 3, 1)
    spikes(s, [(34, 11, 33, 1), (49, 17, 54, 5), (46, 29, 52, 18), (56, 31, 63, 24)])
    s.oval('hide', (36, 27, 62, 50))                                                           # rump
    s.tube('hide', [(26, 34), (36, 34), (48, 40)], 12, 9)                                      # chest and back
    s.tube('hide', [(26, 32), (18, 28), (18, 20)], 8, 6)                                       # neck
    leaf(s, [(20, 22), (34, 24), (30, 29), (44, 34), (34, 36), (40, 46), (28, 41), (26, 50), (19, 38), (12, 42), (16, 30)])  # mane
    s.tube('hide', [(48, 42), (60, 50), (48, 59)], 7, 3)                                       # near hind leg
    s.tube('hide', [(22, 42), (16, 50), (18, 59)], 6, 4)                                       # near fore leg
    s.poly('thorn', [(11, 62), (15, 56), (22, 56), (23, 62)]); s.poly('thorn', [(42, 62), (44, 56), (51, 56), (52, 62)])  # hooves
    s.oval('hide', (9, 13, 27, 28))                                                            # head
    s.poly('mint', [(2, 27), (10, 21), (20, 26), (14, 32), (4, 31)])                           # muzzle
    s.tube('thorn', [(16, 16), (4, 12), (5, 1)], 3, 1)                                         # near crest branch
    spikes(s, [(9, 12, 1, 9), (20, 13, 22, 1)])
    glow = eye(12, 19) + stroke((3, 29), (13, 29), LINE) + [(4, 27, LINE)]
    glow += stroke((22, 26), (34, 43), RAMPS['leaf'][0])
    return s.render(glow, LINE)

def thornwarden_back():
    s = Sprite()
    s.tube('thorn', [(36, 20), (16, 20), (4, 2)], 4, 1)                                        # crest, spread wide
    s.tube('thorn', [(46, 20), (60, 18), (61, 2)], 4, 1)
    spikes(s, [(12, 13, 2, 14), (21, 17, 20, 3), (58, 12, 50, 2)])
    s.oval('hide', (4, 40, 52, 76))                                                            # haunches
    s.tube('hide', [(28, 56), (30, 34), (42, 24)], 14, 7)                                      # back and neck
    s.tube('hide', [(48, 46), (58, 52), (56, 61)], 5, 3)                                       # fore leg
    s.oval('hide', (33, 13, 51, 30))                                                           # back of the head
    s.poly('mint', [(48, 20), (58, 25), (55, 30), (46, 27)])
    leaf(s, [(36, 28), (50, 30), (46, 34), (56, 42), (42, 41), (44, 50), (32, 42), (24, 48), (22, 36), (12, 36), (25, 29)])  # mane
    spikes(s, [(24, 48, 10, 40), (21, 55, 5, 50), (22, 62, 7, 60)])
    glow = stroke((37, 29), (43, 46), RAMPS['leaf'][0]) + stroke((34, 30), (16, 36), RAMPS['leaf'][0])
    return s.render(glow, LINE)

SOOT = (40, 16, 40)  # the fire line's outline

def flame(s, x, y, w, h):  # a three-tongued flame standing on (x, y), gold at the heart
    for ramp, k in (('coat', 1), ('gold', 0.55)):
        s.poly(ramp, [(x + dx * w * k, y + dy * h * k) for dx, dy in
                      ((-1, 0), (-1, -.65), (-.4, -.4), (0, -1), (.4, -.5), (1, -.75), (1, 0), (0, .25))])

def glare(x, y):  # the fire line's eye: a gold slit under a slanted brow
    white, gold = RAMPS['plume'][2], RAMPS['gold'][1]
    return stroke((x - 1, y - 2), (x + 4, y), SOOT) + [(x, y, white), (x + 1, y, gold), (x + 2, y, SOOT), (x + 1, y + 1, SOOT), (x + 2, y + 1, gold)]

def kindlit_front():  # #4: a sitting fire kit, tall ears, a flame held high on its tail
    s = Sprite()
    s.tube('coat', [(42, 54), (62, 56), (56, 34)], 4, 3)                                       # tail
    flame(s, 56, 35, 8, 24)
    s.tube('char', [(34, 46), (33, 52), (32, 59)], 3, 3)                                       # far fore leg
    s.poly('coat', [(24, 18), (41, 2), (36, 26)])                                              # far ear
    s.tube('coat', [(24, 34), (28, 44), (38, 49)], 9, 11)                                      # body
    s.oval('coat', (30, 38, 52, 60))                                                           # haunch
    s.oval('char', (37, 55, 53, 62))                                                           # hind paw
    s.tube('plume', [(19, 36), (20, 46), (27, 52)], 5, 3)                                      # chest
    s.tube('char', [(24, 45), (21, 52), (20, 60)], 4, 3)                                       # near fore leg
    s.poly('coat', [(8, 20), (6, 1), (23, 13)]); s.poly('char', [(10, 15), (9, 6), (17, 13)])  # near ear
    s.oval('coat', (8, 11, 36, 35))                                                            # head
    s.poly('plume', [(5, 27), (15, 26), (26, 31), (35, 29), (29, 37), (17, 39), (8, 35)])      # cheek ruff
    s.poly('plume', [(2, 28), (11, 23), (17, 31), (5, 33)])                                    # muzzle
    glow = glare(13, 22) + [(2, 28, SOOT), (3, 28, SOOT)] + stroke((4, 31), (12, 31), SOOT)
    return s.render(glow, SOOT)

def kindlit_back():
    s = Sprite()
    s.poly('coat', [(26, 20), (20, 1), (40, 14)])                                              # far ear
    s.tube('coat', [(30, 36), (28, 50), (26, 70)], 10, 18)                                     # back
    s.poly('coat', [(42, 18), (60, 3), (54, 28)]); s.poly('char', [(47, 18), (56, 9), (52, 23)])  # near ear
    s.oval('coat', (25, 12, 53, 39))                                                           # back of the head
    s.poly('plume', [(48, 29), (60, 30), (54, 37), (42, 38)])                                  # cheek, turned away
    s.tube('coat', [(26, 60), (4, 62), (10, 38)], 6, 4)                                        # tail
    flame(s, 11, 39, 9, 27)
    glow = stroke((35, 36), (30, 60), RAMPS['coat'][0])                                        # spine
    return s.render(glow, SOOT)

def flarox_front():  # #5: a long fox at full run, flame mane and brush streaming behind
    s = Sprite()
    flame(s, 52, 34, 11, 32)                                                                   # brush
    s.tube('coat', [(46, 40), (54, 36), (54, 28)], 5, 6)                                       # root of the tail
    s.tube('char', [(28, 40), (16, 50), (3, 46)], 4, 2)                                        # far legs
    s.tube('char', [(48, 40), (60, 44), (61, 56)], 4, 2)
    s.tube('coat', [(21, 31), (34, 26), (49, 39)], 10, 8)                                      # body
    s.poly('gold', [(16, 16), (42, 9), (33, 21), (48, 24), (31, 29), (36, 40), (19, 34)])      # mane
    s.tube('plume', [(17, 35), (24, 42), (36, 39)], 5, 2)                                      # chest and belly
    s.tube('coat', [(47, 38), (38, 49), (50, 55)], 7, 3)                                       # near hind leg
    s.tube('char', [(50, 55), (56, 60), (45, 61)], 3, 2)
    s.tube('coat', [(24, 38), (22, 50), (13, 53)], 6, 3)                                       # near fore leg
    s.tube('char', [(14, 53), (8, 55), (6, 60)], 3, 2)
    s.poly('coat', [(17, 20), (33, 2), (30, 23)])                                              # ear
    s.oval('coat', (8, 15, 29, 34))                                                            # head
    s.poly('coat', [(1, 33), (10, 22), (19, 31), (4, 36)])                                     # snout
    s.poly('plume', [(3, 35), (15, 31), (25, 34), (13, 39)])                                   # jaw
    glow = glare(12, 23) + [(1, 32, SOOT), (2, 32, SOOT)] + stroke((3, 35), (15, 32), SOOT)
    return s.render(glow, SOOT)

def flarox_back():
    s = Sprite()
    s.tube('char', [(44, 42), (56, 48), (58, 60)], 4, 3)                                       # fore leg
    s.tube('coat', [(22, 70), (18, 42), (43, 29)], 15, 9)                                      # back
    s.poly('coat', [(36, 18), (30, 1), (48, 14)])                                              # far ear
    s.oval('coat', (37, 13, 57, 32))                                                           # back of the head
    s.poly('coat', [(52, 18), (63, 27), (60, 31), (50, 29)])                                   # snout, turned away
    s.poly('coat', [(47, 16), (58, 2), (56, 22)])                                              # near ear
    s.poly('gold', [(52, 30), (38, 24), (38, 30), (20, 28), (30, 37), (16, 46), (32, 44), (32, 54), (46, 40)])  # mane
    s.tube('coat', [(22, 58), (4, 56), (11, 36)], 6, 7)                                        # brush
    flame(s, 12, 37, 11, 34)
    glow = stroke((31, 45), (23, 61), RAMPS['coat'][0])                                        # spine
    return s.render(glow, SOOT)

def infernyx_front():  # #6: an upright brawler in a wide stance, both fists alight
    s = Sprite()
    flame(s, 36, 22, 17, 22)                                                                   # mane
    flame(s, 54, 20, 8, 19)                                                                    # far fist's fire
    s.tube('coat', [(39, 27), (56, 34), (54, 20)], 5, 4)                                       # far arm
    s.oval('char', (48, 12, 60, 24))
    s.tube('coat', [(35, 43), (52, 44), (53, 59)], 7, 4)                                       # far leg
    s.poly('char', [(47, 63), (49, 56), (58, 57), (62, 63)])
    s.poly('coat', [(16, 24), (26, 20), (44, 24), (39, 36), (38, 46), (23, 46), (23, 34)])     # torso
    s.poly('plume', [(22, 27), (31, 30), (40, 27), (36, 36), (31, 39), (26, 35)])              # chest
    s.tube('char', [(23, 45), (30, 48), (38, 45)], 3, 3)                                       # belt
    s.tube('coat', [(25, 47), (9, 45), (11, 59)], 8, 4)                                        # near leg
    s.poly('char', [(2, 63), (6, 56), (16, 56), (18, 63)])
    s.oval('coat', (19, 9, 39, 28))                                                            # head
    s.poly('plume', [(17, 22), (27, 19), (31, 26), (21, 29)])                                  # muzzle
    flame(s, 9, 40, 9, 22)                                                                     # near fist's fire
    s.tube('coat', [(21, 26), (4, 27), (8, 40)], 6, 4)                                         # near arm
    s.oval('char', (3, 36, 18, 50))
    glow = glare(23, 17) + [(17, 22, SOOT), (18, 22, SOOT)] + stroke((19, 26), (27, 26), SOOT)
    glow += stroke((31, 31), (31, 43), RAMPS['coat'][0]) + stroke((5, 41), (15, 41), SOOT)
    return s.render(glow, SOOT)

def infernyx_back():
    s = Sprite()
    flame(s, 9, 24, 8, 23)                                                                     # left fist's fire
    s.tube('coat', [(22, 36), (2, 40), (10, 24)], 7, 5)                                        # left arm
    s.oval('char', (3, 16, 17, 30))
    s.poly('coat', [(14, 34), (28, 28), (50, 32), (44, 50), (46, 64), (20, 64), (22, 50)])     # back
    s.tube('char', [(21, 57), (33, 61), (45, 57)], 4, 4)                                       # belt
    s.oval('coat', (25, 13, 46, 34))                                                           # back of the head
    s.poly('plume', [(42, 25), (50, 28), (46, 32), (39, 32)])                                  # muzzle, turned away
    flame(s, 33, 31, 16, 31)                                                                   # mane
    flame(s, 56, 38, 8, 22)                                                                    # right fist's fire
    s.tube('coat', [(46, 37), (62, 48), (56, 40)], 7, 5)                                       # right arm
    s.oval('char', (49, 33, 63, 47))
    glow = stroke((33, 36), (33, 54), RAMPS['coat'][0])                                        # spine
    return s.render(glow, SOOT)

def to_gba(img):  # 64 4bpp tiles, 16 BGR555 colours (0 clear), and the lowest inked row
    cols = sorted({img.getpixel((x, y))[:3] for y in range(64) for x in range(64) if img.getpixel((x, y))[3]})
    assert len(cols) <= 15, len(cols)
    idx = {c: i + 1 for i, c in enumerate(cols)}
    tiles = []
    for t in range(64):
        tx, ty = t % 8, t // 8
        for r in range(8):
            w = 0
            for x in range(8):
                p = img.getpixel((tx * 8 + x, ty * 8 + r)); w |= (idx[p[:3]] if p[3] else 0) << (4 * x)
            tiles.append(w)
    pal = [0] + [(r >> 3) | (g >> 3) << 5 | (b >> 3) << 10 for (r, g, b) in cols] + [0] * (15 - len(cols))
    feet = max(y for y in range(64) for x in range(64) if img.getpixel((x, y))[3])
    return tiles, pal, feet

REDRAWN = {  # redraws of the first 105, each replacing the old art in place: dex number: (front function, back function)
    1: (sprigling_front, sprigling_back),
    2: (bramblet_front, bramblet_back),
    3: (thornwarden_front, thornwarden_back),
    4: (kindlit_front, kindlit_back),
    5: (flarox_front, flarox_back),
    6: (infernyx_front, infernyx_back),
}
sys.modules.setdefault('legend', sys.modules[__name__])  # so redraw_2 imports this run, not a second copy
import redraw_2, redraw_3, redraw_4, redraw_5, redraw_6
for m in (redraw_2, redraw_3, redraw_4, redraw_5, redraw_6): REDRAWN.update(m.REDRAWN)

def table(art, name):  # one array's values, as text
    i = art.index(name); j = art.index('{', i); k = art.index('};', j)
    return i, j, k, re.findall(r'0x[0-9a-fA-F]+|\d+', art[j + 1:k])

def baked(art, n, back):  # creature n's sprite as it is in the art tables now
    k = (n - 1) * 2 + back
    tiles = [int(v, 0) for v in table(art, 'ART_TILES[')[3][k * 512:(k + 1) * 512]]
    pal = [int(v, 0) for v in table(art, 'ART_PAL[')[3][k * 16:(k + 1) * 16]]
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    for y in range(64):
        for x in range(64):
            c = tiles[(y // 8 * 8 + x // 8) * 8 + y % 8] >> (4 * (x % 8)) & 15
            if c: img.putpixel((x, y), tuple((pal[c] >> s & 31) << 3 for s in (0, 5, 10)) + (255,))
    return img

def patch(art, name, n_old, items, fmt, swap=()):  # keep the first n_old entries (swap: (start, values) written over them), then ours
    i, j, k, vals = table(art, name)
    vals = vals[:n_old]
    for at, new in swap: vals[at:at + len(new)] = [fmt(v) for v in new]
    vals += [fmt(v) for v in items]
    head = re.sub(r'\[\d+\]', '[%d]' % len(vals), art[i:j], count=1)
    body = ',\n'.join(','.join(vals[a:a + 16]) for a in range(0, len(vals), 16))
    return art[:i] + head + '{\n' + body + '\n' + art[k:]

if __name__ == '__main__':
    mons = [(thalassor_front(), thalassor_back()), (caelith_front(), caelith_back())]
    if '--png' in sys.argv:
        d = sys.argv[sys.argv.index('--png') + 1]; sheet = Image.new('RGBA', (128 * len(mons), 64), (255, 0, 255, 255))
        for i, (f, b) in enumerate(mons): sheet.paste(f, (128 * i, 0), f); sheet.paste(b, (128 * i + 64, 0), b)
        sheet.resize((sheet.width * 4, 256), Image.NEAREST).save(d + '/legends.png'); sys.exit()
    if '--sheet' in sys.argv:  # a row per creature: old front and back, then the redraw's if REDRAWN has one
        i = sys.argv.index('--sheet'); d = sys.argv[i + 1]; ids = [int(a) for a in sys.argv[i + 2:]] or list(range(1, 11))
        art = gzip.open('data/art.c.gz', 'rt').read(); sheet = Image.new('RGBA', (256, 64 * len(ids)), (255, 0, 255, 255))
        for row, n in enumerate(ids):
            imgs = [baked(art, n, 0), baked(art, n, 1)] + [draw() for draw in REDRAWN.get(n, ())]
            for col, img in enumerate(imgs): sheet.paste(img, (64 * col, 64 * row), img)
        sheet.resize((1024, sheet.height * 4), Image.NEAREST).save(d + '/sheet.png'); sys.exit()
    swap_tiles, swap_pals, swap_feet = [], [], []
    for n, draws in REDRAWN.items():
        for back, draw in enumerate(draws):
            t, p, ft = to_gba(draw()); k = (n - 1) * 2 + back
            swap_tiles.append((k * 512, t)); swap_pals.append((k * 16, p))
            if not back: swap_feet.append((n - 1, [ft]))
    tiles, pals, feet = [], [], []
    for f, b in mons:
        for img in (f, b): t, p, ft = to_gba(img); tiles += t; pals += p
        feet.append(to_gba(f)[2])
    art = gzip.open('data/art.c.gz', 'rt').read()
    art = patch(art, 'ART_TILES[', 105 * 2 * 512, tiles, hex, swap_tiles)
    art = patch(art, 'ART_PAL[', 105 * 2 * 16, pals, str, swap_pals)
    art = patch(art, 'MON_FEET[', 105, feet, str, swap_feet)
    gzip.open('data/art.c.gz', 'wt').write(art)
