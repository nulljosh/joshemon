# Redraws of #11 HOPSCAR to #20 ACORNUT, built from legend.py's layered shapes.
# Not run on its own: legend.py imports it and adds these to REDRAWN, like redraw_2.py.
from legend import Sprite, RAMPS, stroke
from redraw_2 import eye, DUSK, WHITE

RAMPS.update({  # at most four ramps a sprite, so each stays inside the 15 colours
    'dusk': [(40, 32, 72), (72, 64, 112), (120, 112, 160)],
    'grub': [(40, 112, 72), (112, 184, 64), (200, 232, 96)],
    'silk': [(120, 128, 168), (184, 196, 224), (232, 240, 252)],
    'wing': [(72, 56, 152), (128, 104, 216), (192, 168, 248)],
    'bloom': [(168, 64, 128), (232, 112, 168), (252, 184, 216)],
})

NIGHT = (20, 12, 40)   # the dark line's outline
MOSS = (12, 44, 36)    # the outline of the grub, pond and oak lines
INK = (32, 28, 72)     # the outline of the husk and moth
RED = (216, 56, 72)

def glint(x, y, line):  # the night hunters' eye: red under a hard brow
    return stroke((x - 1, y - 2), (x + 4, y), line) + [(x, y, WHITE), (x + 1, y, RED), (x + 2, y, RED), (x + 1, y + 1, line)]

def hopscar_front():  # #11: reared on huge hind legs, ears swept back, a scar over one eye
    s = Sprite()
    s.tube('fur', [(30, 14), (44, -2), (62, 6)], 5, 2)                                         # far ear
    s.oval('plume', (48, 30, 60, 42))                                                          # tail
    s.tube('fur', [(40, 40), (64, 46), (50, 60)], 9, 4)                                        # far leg
    s.tube('fur', [(24, 26), (34, 32), (42, 42)], 8, 11)                                       # body
    s.tube('plume', [(21, 30), (26, 40), (36, 46)], 5, 4)                                      # chest
    s.tube('fur', [(24, 30), (10, 34), (8, 43)], 4, 3)                                         # fore paw, fist raised
    s.tube('fur', [(36, 40), (12, 44), (26, 58)], 11, 5)                                       # near thigh and shin
    s.tube('fur', [(28, 59), (16, 61), (4, 60)], 4, 3)                                         # long foot
    s.tube('fur', [(22, 14), (30, 0), (50, 1)], 5, 2)                                          # near ear
    s.tube('thorn', [(25, 11), (33, 3), (45, 3)], 2, 1)
    s.oval('fur', (8, 9, 30, 30))                                                              # head
    s.poly('plume', [(3, 23), (10, 19), (20, 25), (14, 30), (6, 29)])                          # muzzle
    glow = glint(13, 18, DUSK) + stroke((11, 13), (19, 23), RAMPS['thorn'][2])
    glow += [(3, 23, DUSK), (4, 23, DUSK)] + stroke((5, 27), (13, 27), DUSK)
    return s.render(glow, DUSK)

def hopscar_back():
    s = Sprite()
    s.tube('fur', [(32, 16), (16, -2), (2, 10)], 6, 2)                                         # far ear
    s.tube('fur', [(22, 70), (20, 44), (36, 28)], 17, 9)                                       # back
    s.tube('fur', [(40, 38), (54, 38), (58, 46)], 5, 3)                                        # fore paw
    s.oval('fur', (27, 11, 50, 34))                                                            # head
    s.poly('plume', [(46, 23), (58, 27), (54, 32), (44, 32)])                                  # muzzle, turned away
    s.tube('fur', [(40, 16), (46, 0), (26, 1)], 6, 2)                                          # near ear
    s.tube('fur', [(34, 52), (66, 46), (54, 63)], 10, 4)                                       # near leg
    s.oval('plume', (13, 45, 31, 62))                                                          # tail
    glow = stroke((35, 35), (27, 48), RAMPS['fur'][0])
    return s.render(glow, DUSK)

def snarlet_front():  # #12: a pup with an outsized head, front low and hackles up, jaws open
    s = Sprite()
    s.tube('dusk', [(48, 38), (64, 30), (56, 8)], 6, 2)                                        # tail
    s.tube('dusk', [(46, 44), (58, 50), (54, 60)], 7, 4)                                       # far hind leg
    s.poly('thorn', [(28, 22), (38, 10), (38, 22), (50, 16), (47, 28), (59, 28), (50, 38)])    # hackles
    s.tube('dusk', [(26, 42), (38, 30), (48, 40)], 11, 10)                                     # body
    s.tube('dusk', [(36, 46), (42, 54), (36, 60)], 5, 4)                                       # near hind leg
    s.tube('dusk', [(26, 46), (32, 54), (26, 60)], 4, 3)                                       # far fore leg
    s.poly('dusk', [(24, 24), (40, 6), (36, 32)])                                              # far ear
    s.tube('dusk', [(16, 46), (8, 52), (8, 60)], 5, 4)                                         # near fore leg
    s.oval('plume', (1, 57, 15, 64)); s.oval('plume', (21, 57, 35, 64))                        # paws
    s.poly('char', [(3, 40), (26, 40), (24, 52), (8, 52)])                                     # open mouth
    s.oval('dusk', (5, 21, 35, 45))                                                            # head
    s.poly('dusk', [(8, 28), (4, 7), (21, 22)])                                                # near ear
    s.poly('dusk', [(1, 39), (10, 32), (22, 39), (6, 43)])                                     # snout
    s.poly('plume', [(7, 50), (25, 46), (20, 55), (10, 55)])                                   # lower jaw
    glow = glint(12, 29, NIGHT) + glint(24, 29, NIGHT) + [(1, 38, NIGHT), (2, 38, NIGHT), (1, 39, NIGHT)]
    glow += [(x, y, WHITE) for x in (6, 17) for y in (43, 44, 45)] + [(7, 43, WHITE), (16, 43, WHITE), (11, 49, WHITE), (11, 48, WHITE)]
    return s.render(glow, NIGHT)

def snarlet_back():
    s = Sprite()
    s.poly('dusk', [(30, 24), (24, 3), (42, 16)])                                              # far ear
    s.tube('dusk', [(24, 70), (22, 46), (34, 32)], 17, 11)                                     # back
    s.oval('dusk', (25, 13, 55, 39))                                                           # back of the head
    s.poly('plume', [(50, 27), (62, 31), (58, 37), (46, 36)])                                  # muzzle, turned away
    s.poly('dusk', [(44, 18), (58, 2), (55, 27)])                                              # near ear
    s.poly('thorn', [(34, 34), (16, 28), (26, 40), (8, 40), (22, 48), (6, 54), (24, 56), (32, 46)])  # hackles
    s.tube('dusk', [(38, 46), (54, 50), (56, 61)], 6, 4)                                       # fore leg
    s.oval('plume', (49, 57, 63, 64))
    s.tube('dusk', [(20, 60), (-2, 52), (8, 22)], 8, 2)                                        # tail
    return s.render([], NIGHT)

def nighthowl_front():  # #13: sitting tall, muzzle thrown up in a howl under a thorny ruff
    s = Sprite()
    s.tube('dusk', [(42, 54), (66, 56), (56, 16)], 8, 2)                                       # tail
    s.tube('dusk', [(34, 44), (38, 52), (35, 61)], 4, 3)                                       # far fore leg
    s.tube('dusk', [(24, 30), (30, 42), (42, 50)], 10, 12)                                     # chest and back
    s.oval('dusk', (32, 36, 55, 61))                                                           # haunch
    s.oval('plume', (38, 56, 56, 64))                                                          # hind paw
    s.tube('dusk', [(23, 42), (18, 52), (19, 61)], 6, 4)                                       # near fore leg
    s.oval('plume', (10, 57, 25, 64))
    s.poly('thorn', [(14, 24), (30, 16), (44, 20), (37, 27), (49, 34), (36, 36), (40, 48), (28, 41), (24, 52), (19, 38), (9, 40)])  # ruff
    s.poly('dusk', [(24, 16), (46, 8), (32, 26)])                                              # ear, laid back
    s.tube('dusk', [(22, 30), (22, 22), (20, 18)], 8, 8)                                       # throat
    s.tube('dusk', [(21, 18), (15, 11), (8, 2)], 8, 2)                                         # muzzle, raised
    s.tube('plume', [(20, 26), (12, 18), (9, 11)], 3, 1)                                       # open lower jaw
    glow = stroke((17, 14), (22, 16), NIGHT) + [(19, 16, RED), (20, 17, RED)]                  # eye shut to a slit
    glow += stroke((8, 7), (17, 19), NIGHT) + [(10, 9, WHITE), (10, 10, WHITE), (13, 14, WHITE), (13, 15, WHITE)]
    return s.render(glow, NIGHT)

def nighthowl_back():
    s = Sprite()
    s.tube('dusk', [(24, 70), (20, 46), (34, 30)], 18, 10)                                     # back
    s.tube('dusk', [(42, 46), (56, 48), (57, 61)], 6, 4)                                       # fore leg
    s.oval('plume', (50, 57, 64, 64))
    s.poly('dusk', [(34, 20), (14, 12), (32, 32)])                                             # ear
    s.tube('dusk', [(34, 30), (38, 22), (42, 17)], 9, 9)                                       # neck
    s.tube('dusk', [(41, 18), (49, 12), (58, 2)], 9, 2)                                        # muzzle, raised
    s.tube('plume', [(45, 25), (54, 18), (59, 10)], 3, 1)
    s.poly('thorn', [(28, 24), (48, 28), (43, 33), (55, 42), (40, 41), (44, 54), (31, 44), (24, 56), (20, 42), (6, 46), (19, 34), (10, 28)])  # ruff
    s.tube('dusk', [(18, 60), (-6, 48), (8, 12)], 9, 2)                                        # tail
    return s.render([], NIGHT)

def grubble_front():  # #14: a fat grub reared up, gnawing a leaf
    s = Sprite()
    for (x, y, r) in ((54, 52, 7), (48, 50, 10), (37, 48, 13)):                                # segments, tail first
        s.oval('grub', (x - r, y - r, x + r, y + r))
        s.oval('gold', (x - 3, y + r - 3, x + 3, y + r + 3))                                   # feet
    s.oval('grub', (18, 26, 42, 56))
    s.oval('grub', (7, 10, 39, 40))                                                            # head
    s.tube('gold', [(16, 14), (10, 6), (3, 4)], 2, 1); s.tube('gold', [(29, 13), (34, 4), (43, 2)], 2, 1)  # feelers
    s.oval('gold', (0, 1, 6, 7)); s.oval('gold', (40, 0, 46, 6))
    s.poly('leaf', [(2, 42), (16, 36), (32, 42), (28, 56), (12, 62), (1, 54)])                 # its dinner
    s.oval('gold', (8, 38, 15, 45)); s.oval('gold', (24, 39, 31, 46))                          # claws holding it
    glow = eye(14, 22, MOSS) + eye(27, 21, MOSS) + stroke((15, 31), (27, 31), MOSS) + [(18, 32, WHITE), (23, 32, WHITE)]
    glow += stroke((5, 58), (27, 42), RAMPS['leaf'][0])
    return s.render(glow, MOSS)

def grubble_back():
    s = Sprite()
    s.oval('grub', (28, 6, 56, 34))                                                            # head
    s.tube('gold', [(46, 9), (56, 2), (61, 6)], 2, 1); s.tube('gold', [(36, 8), (28, 0), (18, 3)], 2, 1)
    for (x, y, r) in ((36, 34, 13), (30, 46, 16), (22, 60, 19)):                               # segments, head first
        s.oval('grub', (x - r, y - r, x + r, y + r))
        s.oval('gold', (x - 4, y - r + 3, x + 2, y - r + 8))                                   # spots down the back
    s.poly('leaf', [(48, 40), (63, 34), (62, 50), (50, 56)])
    return s.render([], MOSS)

def husklet_front():  # #15: a silk husk hung from a twig, one eye watching through the split
    s = Sprite()
    s.tube('char', [(2, 6), (32, -2), (62, 8)], 3, 2)                                          # twig
    s.poly('leaf', [(48, 6), (63, 12), (62, 24), (52, 16)])
    s.tube('silk', [(32, 2), (32, 8), (32, 14)], 2, 3)                                         # the thread
    s.tube('silk', [(32, 18), (48, 34), (30, 60)], 12, 3)                                      # husk, curving to a point
    s.oval('silk', (16, 14, 46, 46))
    s.poly('char', [(20, 24), (38, 27), (34, 37), (22, 34)])                                   # the split
    s.tube('wing', [(17, 38), (32, 46), (46, 36)], 3, 2)                                       # wraps, a wing colour showing
    s.tube('wing', [(24, 50), (34, 54), (43, 48)], 2, 1)
    glow = eye(26, 30, INK) + stroke((19, 18), (40, 16), RAMPS['silk'][0])
    return s.render(glow, INK)

def husklet_back():
    s = Sprite()
    s.tube('char', [(0, 8), (30, -2), (63, 5)], 3, 2)
    s.poly('leaf', [(14, 6), (1, 14), (3, 26), (12, 17)])
    s.tube('silk', [(32, 2), (32, 8), (32, 14)], 2, 3)
    s.tube('silk', [(32, 24), (12, 46), (34, 68)], 16, 5)
    s.oval('silk', (13, 14, 51, 52))
    s.tube('wing', [(14, 42), (32, 52), (50, 38)], 4, 2)
    s.tube('wing', [(12, 54), (26, 62), (40, 56)], 3, 1)
    glow = stroke((32, 18), (28, 44), RAMPS['silk'][0])
    return s.render(glow, INK)

def silkwing_front():  # #16: a broad moth, wings spread edge to edge
    s = Sprite()
    s.poly('wing', [(28, 28), (10, 4), (0, 1), (2, 22), (10, 34), (26, 38)])                   # upper wings
    s.poly('wing', [(36, 28), (54, 4), (63, 1), (62, 22), (54, 34), (38, 38)])
    s.poly('bloom', [(28, 36), (8, 36), (4, 50), (12, 62), (22, 56), (30, 44)])                # lower wings
    s.poly('bloom', [(36, 36), (56, 36), (60, 50), (52, 62), (42, 56), (34, 44)])
    for x in (8, 46): s.oval('silk', (x, 10, x + 10, 22))                                      # wing eyes
    s.tube('silk', [(32, 36), (34, 50), (28, 60)], 6, 2)                                       # abdomen
    s.oval('silk', (24, 24, 40, 40))                                                           # furred thorax
    s.oval('dusk', (23, 14, 41, 29))                                                           # head
    s.tube('silk', [(28, 15), (24, 4), (16, 3)], 2, 1); s.tube('silk', [(36, 15), (40, 4), (48, 3)], 2, 1)
    glow = eye(26, 21, INK) + eye(35, 21, INK) + stroke((27, 46), (37, 46), RAMPS['silk'][0]) + stroke((28, 52), (35, 52), RAMPS['silk'][0])
    glow += [(x, y, WHITE) for x in (13, 51) for y in (15, 16)] + [(x, 50, WHITE) for x in (13, 14, 50, 51)]
    return s.render(glow, INK)

def silkwing_back():
    s = Sprite()
    s.poly('wing', [(28, 32), (12, 8), (0, 6), (0, 28), (10, 42), (28, 44)])
    s.poly('wing', [(36, 32), (52, 4), (63, 2), (63, 24), (54, 40), (36, 44)])
    s.poly('bloom', [(28, 42), (8, 44), (6, 58), (18, 64), (30, 52)])
    s.poly('bloom', [(36, 42), (56, 44), (58, 58), (46, 64), (34, 52)])
    for (x, y) in ((8, 18), (46, 14)): s.oval('silk', (x, y, x + 9, y + 11))
    s.tube('silk', [(32, 40), (32, 54), (32, 63)], 7, 3)                                       # abdomen
    s.oval('silk', (23, 26, 41, 46))                                                           # thorax
    s.oval('dusk', (25, 17, 40, 31))                                                           # head
    s.tube('silk', [(29, 19), (24, 6), (15, 5)], 2, 1); s.tube('silk', [(36, 19), (42, 6), (52, 7)], 2, 1)
    glow = stroke((26, 50), (38, 50), RAMPS['silk'][0]) + stroke((28, 57), (36, 57), RAMPS['silk'][0])
    return s.render(glow, INK)

def padlet_front():  # #17: a squat pond frog under a lily pad hat
    s = Sprite()
    s.oval('fin', (38, 40, 62, 60)); s.oval('fin', (2, 40, 26, 60))                            # folded hind legs
    s.oval('fin', (12, 24, 52, 60))                                                            # round body
    s.oval('mint', (19, 42, 45, 59))                                                           # belly
    s.tube('fin', [(20, 46), (14, 54), (17, 60)], 4, 3); s.tube('fin', [(44, 46), (50, 54), (47, 60)], 4, 3)  # arms
    s.oval('mint', (0, 56, 22, 64)); s.oval('mint', (42, 56, 64, 64))                          # webbed feet
    s.poly('leaf', [(1, 24), (10, 14), (26, 9), (44, 10), (58, 17), (63, 26), (44, 29), (36, 20), (30, 30), (14, 30)])  # pad, notched
    s.oval('bloom', (38, 4, 50, 15)); s.oval('bloom', (44, 1, 54, 11))                         # bud
    glow = eye(20, 36, MOSS) + eye(40, 35, MOSS) + stroke((23, 43), (32, 45), MOSS) + stroke((32, 45), (42, 42), MOSS)
    glow += stroke((30, 18), (10, 24), RAMPS['leaf'][0]) + stroke((32, 18), (54, 24), RAMPS['leaf'][0])
    return s.render(glow, MOSS)

def padlet_back():
    s = Sprite()
    s.oval('fin', (0, 46, 26, 66)); s.oval('fin', (38, 46, 64, 66))
    s.oval('fin', (10, 26, 54, 72))
    s.poly('leaf', [(2, 28), (12, 14), (30, 8), (50, 12), (62, 24), (60, 32), (42, 36), (33, 24), (26, 36), (8, 34)])
    s.oval('bloom', (40, 3, 52, 15)); s.oval('bloom', (47, 7, 57, 17))
    glow = stroke((31, 20), (10, 29), RAMPS['leaf'][0]) + stroke((34, 20), (55, 27), RAMPS['leaf'][0])
    glow += stroke((32, 40), (32, 60), RAMPS['fin'][0])
    return s.render(glow, MOSS)

def lilywade_front():  # #18: up on long wading legs, humming, the pad now a wide brim
    s = Sprite()
    s.tube('fin', [(36, 42), (48, 50), (42, 61)], 4, 2)                                        # far leg
    s.oval('mint', (36, 57, 54, 64))
    s.tube('fin', [(36, 30), (52, 30), (58, 16)], 4, 2)                                        # far arm, lifted
    s.tube('fin', [(30, 26), (32, 34), (30, 44)], 7, 10)                                       # body
    s.tube('mint', [(27, 30), (27, 38), (26, 46)], 4, 6)
    s.tube('fin', [(26, 46), (10, 50), (18, 61)], 5, 3)                                        # near leg
    s.oval('mint', (6, 57, 27, 64))
    s.tube('fin', [(24, 30), (6, 32), (4, 46)], 4, 2)                                          # near arm, trailing
    s.poly('leaf', [(19, 36), (42, 36), (50, 50), (38, 46), (32, 54), (25, 46), (14, 50)])     # leaf skirt
    s.oval('fin', (16, 11, 42, 33))                                                            # head
    s.poly('leaf', [(2, 17), (16, 7), (32, 3), (48, 6), (62, 16), (42, 15), (22, 17), (10, 21)])  # brim
    s.oval('bloom', (36, 0, 48, 9))
    glow = stroke((20, 21), (24, 22), MOSS) + stroke((31, 22), (35, 20), MOSS) + [(26, 27, MOSS), (27, 27, MOSS), (26, 28, MOSS), (27, 28, MOSS)]  # eyes shut, humming
    glow += stroke((32, 9), (10, 17), RAMPS['leaf'][0]) + stroke((34, 9), (55, 14), RAMPS['leaf'][0])
    return s.render(glow, MOSS)

def lilywade_back():
    s = Sprite()
    s.tube('fin', [(40, 40), (56, 50), (50, 63)], 5, 3)                                        # far leg
    s.tube('fin', [(38, 34), (58, 34), (58, 18)], 5, 2)                                        # far arm
    s.tube('fin', [(30, 28), (28, 44), (28, 58)], 8, 13)                                       # back
    s.tube('fin', [(22, 58), (6, 56), (10, 70)], 6, 4)                                         # near leg
    s.tube('fin', [(24, 34), (4, 36), (5, 52)], 5, 3)                                          # near arm
    s.oval('fin', (19, 12, 46, 36))
    s.poly('leaf', [(12, 48), (46, 46), (58, 64), (42, 58), (34, 66), (24, 58), (8, 64)])      # leaf skirt
    s.poly('leaf', [(2, 20), (16, 7), (32, 3), (48, 6), (62, 20), (46, 22), (32, 19), (16, 24)])
    s.oval('bloom', (40, 0, 52, 10))
    glow = stroke((31, 9), (10, 19), RAMPS['leaf'][0]) + stroke((34, 9), (54, 18), RAMPS['leaf'][0])
    glow += stroke((30, 38), (28, 46), RAMPS['fin'][0])
    return s.render(glow, MOSS)

def nenuphar_front():  # #19: a rain dancer mid-turn on one leg, lotus crown and flying leaf sleeves
    s = Sprite()
    s.tube('fin', [(36, 40), (60, 40), (58, 58)], 5, 2)                                        # kicked leg
    s.poly('leaf', [(36, 24), (52, 14), (63, 2), (62, 22), (52, 32), (38, 32)])                # far sleeve
    s.tube('fin', [(30, 24), (34, 32), (30, 40)], 6, 7)                                        # body
    s.tube('fin', [(30, 42), (24, 52), (28, 62)], 5, 3)                                        # standing leg
    s.oval('mint', (18, 58, 36, 64))
    s.poly('leaf', [(24, 36), (36, 36), (56, 52), (42, 48), (38, 58), (30, 48), (16, 56), (4, 46), (18, 44)])  # swirling skirt
    s.tube('mint', [(27, 26), (28, 31), (29, 36)], 3, 4)
    s.poly('leaf', [(24, 26), (10, 26), (0, 36), (2, 18), (12, 20), (24, 20)])                 # near sleeve
    s.oval('fin', (18, 9, 40, 27))                                                             # head
    for (x, y) in ((10, 6), (20, 0), (38, 0), (48, 7)):                                        # lotus crown
        s.poly('bloom', [(24, 13), (x, y), (34, 13)])
    s.poly('bloom', [(23, 13), (29, 0), (35, 13)])
    glow = eye(23, 18, MOSS) + eye(33, 17, MOSS) + stroke((27, 23), (32, 23), MOSS)
    glow += [(x, y + d, WHITE) for (x, y) in ((6, 6), (54, 34), (8, 58), (48, 60)) for d in (0, 1, 2)]  # raindrops
    return s.render(glow, MOSS)

def nenuphar_back():
    s = Sprite()
    s.tube('fin', [(26, 50), (4, 48), (6, 63)], 6, 3)                                          # kicked leg
    s.poly('leaf', [(26, 32), (12, 20), (0, 6), (1, 30), (12, 42), (26, 42)])                  # sleeves
    s.poly('leaf', [(38, 32), (54, 30), (63, 44), (63, 24), (52, 20), (38, 24)])
    s.tube('fin', [(32, 30), (30, 42), (32, 52)], 8, 9)                                        # back
    s.tube('fin', [(34, 52), (44, 58), (40, 70)], 6, 4)                                        # standing leg
    s.poly('leaf', [(24, 46), (42, 46), (60, 62), (44, 58), (38, 66), (30, 56), (14, 64), (8, 56), (22, 54)])
    s.oval('fin', (20, 11, 46, 33))
    for (x, y) in ((10, 8), (20, 1), (44, 1), (56, 10)):
        s.poly('bloom', [(26, 17), (x, y), (40, 17)])
    s.poly('bloom', [(25, 18), (33, 1), (41, 18)])
    glow = stroke((32, 36), (31, 46), RAMPS['fin'][0])
    return s.render(glow, MOSS)

def acornut_front():  # #20: a sprite under a heavy acorn cap, scowling out from its shade
    s = Sprite()
    s.tube('grub', [(44, 46), (58, 44), (56, 32)], 4, 2)                                       # far arm
    s.tube('char', [(38, 52), (44, 56), (44, 61)], 4, 3); s.oval('char', (38, 57, 52, 64))     # far foot
    s.oval('grub', (14, 24, 50, 58))                                                           # nut body
    s.tube('char', [(24, 52), (20, 56), (18, 61)], 4, 3); s.oval('char', (9, 57, 25, 64))      # near foot
    s.tube('grub', [(18, 44), (4, 46), (7, 56)], 4, 3)                                         # near arm
    s.poly('char', [(5, 30), (10, 16), (22, 8), (40, 8), (52, 15), (59, 28), (42, 33), (20, 33)])  # cap
    s.tube('char', [(34, 10), (36, 2), (46, 1)], 3, 2)                                         # stalk
    s.poly('leaf', [(40, 4), (52, 0), (63, 8), (50, 12)])
    glow = eye(21, 39, MOSS) + eye(34, 38, MOSS) + stroke((24, 49), (33, 47), MOSS) + [(26, 49, WHITE)]
    for x in range(12, 56, 7):                                                                 # the cap's scales
        glow += stroke((x, 24), (x + 3, 27), RAMPS['char'][2]) + stroke((x + 3, 27), (x + 6, 24), RAMPS['char'][2])
        if x < 45: glow += stroke((x + 4, 16), (x + 7, 19), RAMPS['char'][2]) + stroke((x + 7, 19), (x + 10, 16), RAMPS['char'][2])
    return s.render(glow, MOSS)

def acornut_back():
    s = Sprite()
    s.tube('grub', [(44, 46), (60, 48), (58, 58)], 5, 3)
    s.oval('grub', (10, 26, 52, 70))
    s.tube('grub', [(16, 46), (0, 44), (4, 32)], 5, 3)
    s.poly('char', [(3, 36), (8, 18), (22, 8), (42, 8), (56, 18), (61, 36), (44, 41), (20, 42)])  # cap
    s.tube('char', [(30, 10), (28, 1), (18, 2)], 3, 2)
    s.poly('leaf', [(24, 4), (12, 0), (1, 10), (14, 12)])
    glow = []
    for x in range(12, 53, 8):
        glow += stroke((x, 28), (x + 3, 32), RAMPS['char'][2]) + stroke((x + 3, 32), (x + 6, 28), RAMPS['char'][2])
        if x < 45: glow += stroke((x + 4, 18), (x + 7, 22), RAMPS['char'][2]) + stroke((x + 7, 22), (x + 10, 18), RAMPS['char'][2])
    return s.render(glow, MOSS)

REDRAWN = {
    11: (hopscar_front, hopscar_back),
    12: (snarlet_front, snarlet_back),
    13: (nighthowl_front, nighthowl_back),
    14: (grubble_front, grubble_back),
    15: (husklet_front, husklet_back),
    16: (silkwing_front, silkwing_back),
    17: (padlet_front, padlet_back),
    18: (lilywade_front, lilywade_back),
    19: (nenuphar_front, nenuphar_back),
    20: (acornut_front, acornut_back),
}
