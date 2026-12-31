# Redraws of #41 VELVETAIL to #50 MESMERINE, built from legend.py's layered shapes.
# Not run on its own: legend.py imports it and adds these to REDRAWN, like redraw_2.py.
import math
from legend import Sprite, RAMPS, stroke
from redraw_2 import eye, DUSK, WHITE
from redraw_3 import glint, NIGHT, INK, RED  # also adds the dusk, silk, wing and bloom ramps

def velvetail_front():  # #41: a slim cat on the prowl, its huge soft tail arched right over its back
    s = Sprite()
    s.tube('fur', [(46, 40), (72, 42), (64, 0), (42, 10)], 5, 9)                              # tail, thicker toward the end
    s.oval('plume', (31, 2, 46, 18))                                                          # tuft
    s.tube('fur', [(28, 40), (34, 50), (30, 60)], 4, 2)                                       # far legs
    s.tube('fur', [(48, 42), (58, 50), (56, 60)], 4, 2)
    s.tube('fur', [(22, 35), (34, 38), (48, 42)], 8, 9)                                       # body
    s.tube('fur', [(48, 44), (36, 52), (46, 60)], 7, 3)                                       # near hind leg
    s.tube('fur', [(22, 40), (21, 50), (15, 60)], 5, 2)                                       # near fore leg
    s.oval('plume', (8, 57, 20, 63)); s.oval('plume', (39, 57, 52, 63))                       # paws
    s.poly('plume', [(12, 27), (28, 26), (33, 36), (26, 39), (24, 47), (19, 41), (13, 43), (13, 35)])  # ruff
    s.poly('fur', [(8, 19), (7, 1), (19, 13)]); s.poly('fur', [(19, 13), (31, 2), (30, 21)])  # ears
    s.poly('bloom', [(10, 15), (9, 6), (15, 12)]); s.poly('bloom', [(23, 12), (29, 7), (28, 16)])
    s.oval('fur', (6, 10, 31, 31))                                                            # head
    s.oval('plume', (6, 22, 20, 32))                                                          # muzzle
    glow = eye(11, 19, DUSK) + eye(22, 18, DUSK) + [(11, 24, DUSK), (12, 24, DUSK), (12, 25, DUSK)]
    glow += stroke((9, 28), (15, 28), DUSK)
    return s.render(glow, DUSK)

def velvetail_back():
    s = Sprite()
    s.tube('fur', [(42, 44), (52, 52), (54, 63)], 5, 3)                                       # fore leg
    s.tube('fur', [(30, 70), (28, 48), (38, 30)], 15, 8)                                      # back
    s.poly('fur', [(29, 21), (27, 2), (41, 14)]); s.poly('fur', [(43, 14), (57, 3), (54, 26)])  # ears
    s.oval('fur', (28, 11, 54, 35))                                                           # head
    s.oval('plume', (46, 24, 58, 34))                                                         # cheek, turned away
    s.tube('fur', [(32, 60), (-8, 66), (-4, 20), (17, 16)], 6, 10)                            # tail
    s.oval('plume', (11, 4, 28, 21))                                                          # tuft
    glow = stroke((37, 36), (33, 56), RAMPS['fur'][0])
    return s.render(glow, DUSK)

def echomite_front():  # #42: more ear than bat, eyeless, mouth wide open in a squeak
    s = Sprite()
    s.poly('wing', [(38, 34), (52, 24), (63, 22), (59, 31), (63, 42), (54, 41), (50, 50), (40, 46)])  # far wing
    s.tube('dusk', [(26, 52), (26, 58), (20, 61)], 2, 1); s.tube('dusk', [(36, 52), (38, 58), (34, 61)], 2, 1)  # feet
    s.oval('dusk', (19, 32, 44, 57))                                                          # body
    s.poly('dusk', [(16, 30), (2, 14), (3, 0), (18, 5), (29, 22)])                            # ears
    s.poly('dusk', [(32, 22), (40, 4), (57, 0), (58, 13), (45, 31)])
    s.poly('bloom', [(17, 25), (6, 12), (6, 4), (16, 9), (24, 21)])
    s.poly('bloom', [(37, 21), (43, 8), (54, 4), (54, 12), (43, 26)])
    s.oval('dusk', (14, 17, 46, 45))                                                          # head
    s.oval('char', (17, 32, 37, 48))                                                          # open mouth
    s.oval('bloom', (21, 41, 32, 47))                                                         # tongue
    s.poly('bloom', [(20, 31), (25, 22), (30, 31)])                                           # nose leaf
    s.poly('wing', [(20, 44), (10, 36), (0, 38), (4, 47), (1, 58), (10, 53), (16, 60), (25, 50)])  # near wing
    glow = stroke((17, 27), (20, 28), NIGHT) + stroke((33, 28), (37, 26), NIGHT)              # folds where eyes would be
    glow += [(x, y, WHITE) for x in (21, 32) for y in (34, 35, 36)] + [(22, 34, WHITE), (31, 34, WHITE)]  # fangs
    glow += stroke((22, 48), (4, 41), RAMPS['wing'][0]) + stroke((42, 38), (58, 27), RAMPS['wing'][0])
    return s.render(glow, NIGHT)

def echomite_back():
    s = Sprite()
    s.oval('dusk', (14, 34, 50, 70))                                                          # back
    s.poly('dusk', [(22, 30), (6, 16), (6, 0), (22, 5), (34, 22)])                            # ears
    s.poly('dusk', [(36, 22), (44, 3), (61, 0), (61, 15), (50, 31)])
    s.oval('dusk', (18, 16, 52, 46))                                                          # head
    s.poly('bloom', [(50, 27), (58, 28), (51, 34)])                                           # nose leaf, turned away
    s.poly('wing', [(22, 44), (10, 34), (0, 34), (3, 44), (0, 56), (9, 54), (14, 63), (26, 54)])  # wings
    s.poly('wing', [(42, 44), (54, 36), (63, 38), (60, 47), (63, 58), (54, 55), (48, 63), (38, 54)])
    glow = stroke((24, 48), (3, 37), RAMPS['wing'][0]) + stroke((40, 48), (61, 41), RAMPS['wing'][0])
    glow += stroke((33, 48), (32, 60), RAMPS['dusk'][0])
    return s.render(glow, NIGHT)

def duskwing_front():  # #43: a hunting bat stooping out of the dark, ragged wings filling the sky
    s = Sprite()
    s.poly('wing', [(34, 28), (44, 9), (60, 0), (63, 24), (57, 21), (56, 36), (49, 31), (45, 44), (36, 40)])  # far wing
    s.tube('dusk', [(36, 27), (42, 10), (60, 1)], 2, 1); s.tube('dusk', [(45, 11), (55, 18), (56, 33)], 1, 1)  # its fingers
    s.poly('wing', [(26, 30), (18, 9), (2, 1), (0, 32), (7, 28), (8, 45), (16, 38), (20, 50), (29, 42)])  # near wing
    s.tube('dusk', [(26, 30), (20, 10), (2, 2)], 3, 1); s.tube('dusk', [(17, 11), (8, 22), (8, 41)], 1, 1)
    s.tube('dusk', [(34, 46), (34, 56), (26, 60)], 3, 1); s.tube('dusk', [(41, 48), (48, 56), (42, 62)], 3, 1)  # legs
    s.tube('dusk', [(30, 28), (34, 40), (42, 50)], 9, 4)                                      # body
    s.poly('silk', [(18, 28), (42, 27), (46, 34), (39, 35), (38, 43), (32, 38), (26, 45), (25, 36), (18, 36)])  # ruff
    s.poly('dusk', [(21, 20), (17, 4), (29, 14)]); s.poly('dusk', [(31, 14), (42, 4), (40, 22)])  # ears
    s.oval('dusk', (18, 12, 42, 33))                                                          # head
    s.poly('char', [(20, 25), (34, 25), (30, 34), (23, 34)])                                  # jaws
    glow = glint(22, 21, NIGHT) + glint(32, 20, NIGHT)
    glow += [(x, y, WHITE) for x in (22, 31) for y in (26, 27, 28, 29)] + [(23, 26, WHITE), (30, 26, WHITE)]  # long fangs
    return s.render(glow, NIGHT)

def duskwing_back():
    s = Sprite()
    s.poly('wing', [(28, 34), (16, 14), (0, 4), (0, 40), (7, 35), (10, 52), (18, 44), (24, 56), (32, 48)])  # wings
    s.poly('wing', [(38, 34), (50, 10), (63, 2), (63, 36), (57, 32), (54, 48), (47, 42), (42, 54), (36, 48)])
    s.tube('dusk', [(28, 34), (18, 14), (1, 5)], 3, 1); s.tube('dusk', [(15, 15), (8, 28), (10, 48)], 1, 1)
    s.tube('dusk', [(38, 34), (48, 12), (62, 3)], 3, 1); s.tube('dusk', [(50, 13), (57, 24), (54, 44)], 1, 1)
    s.tube('dusk', [(30, 66), (30, 48), (35, 32)], 8, 10)                                     # back
    s.poly('dusk', [(26, 20), (23, 3), (36, 14)]); s.poly('dusk', [(38, 14), (50, 4), (47, 23)])  # ears
    s.oval('dusk', (24, 12, 49, 34))                                                          # head
    s.poly('silk', [(23, 29), (36, 33), (49, 28), (50, 37), (43, 36), (39, 46), (33, 38), (26, 44), (25, 36)])  # ruff
    glow = stroke((33, 47), (31, 62), RAMPS['dusk'][0])
    return s.render(glow, NIGHT)

def pebblet_front():  # #44: a cracked lump of rock that has just been tripped over, fist up
    s = Sprite()
    s.tube('stone', [(44, 44), (62, 46), (57, 28)], 5, 4)                                     # far arm
    s.poly('stone', [(49, 18), (57, 14), (63, 20), (62, 30), (53, 32), (48, 26)])             # raised fist
    s.oval('dusk', (18, 53, 34, 63)); s.oval('dusk', (37, 52, 53, 62))                        # feet
    s.poly('stone', [(7, 38), (13, 19), (27, 9), (43, 12), (52, 26), (53, 46), (43, 57), (22, 59), (10, 52)])  # the rock
    s.poly('dusk', [(43, 12), (52, 26), (53, 46), (43, 57), (40, 40), (39, 24)])              # its shaded side
    s.poly('stone', [(13, 19), (27, 9), (43, 12), (39, 24), (22, 26)])                        # its top
    s.poly('leaf', [(14, 19), (22, 8), (32, 5), (44, 11), (36, 13), (34, 19), (27, 15), (22, 23)])  # moss
    s.tube('stone', [(11, 32), (22, 36), (37, 30)], 2, 2)                                     # one heavy brow
    s.tube('stone', [(13, 44), (2, 46), (6, 54)], 5, 4)                                       # near arm
    s.poly('stone', [(0, 52), (7, 48), (15, 52), (15, 61), (7, 63), (0, 60)])                 # fist on the ground
    glow = eye(16, 39, DUSK) + eye(29, 38, DUSK) + stroke((19, 49), (25, 47), DUSK) + stroke((25, 47), (33, 49), DUSK)
    glow += stroke((34, 58), (31, 53), DUSK) + stroke((31, 53), (35, 50), DUSK)               # crack
    return s.render(glow, DUSK)

def pebblet_back():
    s = Sprite()
    s.tube('stone', [(48, 46), (62, 44), (57, 26)], 6, 4)                                     # raised arm
    s.poly('stone', [(49, 16), (57, 11), (63, 17), (63, 28), (54, 31), (48, 25)])
    s.poly('stone', [(5, 44), (11, 24), (24, 11), (42, 12), (53, 28), (56, 50), (50, 64), (12, 64)])  # the rock
    s.poly('dusk', [(42, 12), (53, 28), (56, 50), (50, 64), (38, 64), (41, 44), (36, 28)])    # shaded side
    s.poly('stone', [(11, 24), (24, 11), (42, 12), (36, 28), (20, 31)])                       # top
    s.poly('leaf', [(11, 25), (20, 10), (32, 6), (44, 13), (36, 16), (34, 25), (26, 19), (20, 30)])  # moss
    s.tube('stone', [(12, 48), (0, 48), (5, 58)], 6, 5)                                       # near arm
    glow = stroke((26, 36), (22, 44), DUSK) + stroke((22, 44), (28, 50), DUSK) + stroke((28, 50), (25, 60), DUSK)
    return s.render(glow, DUSK)

def plates(s, cx, cy, r0, r1, n):  # a ring of n jagged plates round (cx, cy)
    for k in range(n):
        a = 2 * math.pi * k / n + .2
        s.poly('dusk', [(cx + r * math.cos(a + d), cy + r * math.sin(a + d)) for r, d in ((r0, -.36), (r1, -.12), (r1, .14), (r0, .36))])

def bouldrum_front():  # #45: curled into a spiked wheel and thundering downhill
    s = Sprite()
    s.oval('silk', (32, 52, 50, 64)); s.oval('silk', (45, 46, 63, 63))                        # dust thrown up behind
    plates(s, 29, 31, 21, 29, 9)
    s.oval('stone', (6, 8, 52, 54))                                                           # the wheel of its back
    s.oval('dusk', (9, 17, 41, 49))                                                           # the hollow it curls into
    s.oval('stone', (10, 19, 36, 41))                                                         # head
    s.tube('stone', [(12, 27), (22, 31), (35, 25)], 2, 2)                                     # brow
    s.tube('stone', [(42, 38), (36, 51), (18, 46)], 6, 5)                                     # arm hugging its knees
    s.oval('stone', (8, 40, 21, 52))                                                          # fist
    glow = eye(15, 32, DUSK) + eye(27, 31, DUSK) + stroke((19, 38), (27, 37), DUSK)
    glow += stroke((40, 13), (43, 20), DUSK) + stroke((43, 20), (48, 23), DUSK) + stroke((12, 44), (12, 49), DUSK) + stroke((16, 44), (16, 49), DUSK)
    return s.render(glow, DUSK)

def bouldrum_back():
    s = Sprite()
    s.oval('silk', (0, 48, 20, 66)); s.oval('silk', (46, 52, 64, 68))                         # dust
    plates(s, 30, 38, 24, 32, 11)
    s.oval('stone', (4, 12, 56, 64))                                                          # the wheel, from behind
    s.tube('stone', [(46, 40), (62, 40), (58, 52)], 6, 5)                                     # arm
    s.oval('stone', (36, 9, 57, 28))                                                          # head, tucked in
    for (x, y) in ((27, 20), (23, 33), (23, 47)):                                             # plates down the spine
        s.poly('dusk', [(x - 8, y + 9), (x - 6, y), (x, y - 6), (x + 7, y), (x + 9, y + 9), (x, y + 13)])
    glow = stroke((40, 38), (37, 46), DUSK) + stroke((37, 46), (41, 54), DUSK) + stroke((52, 17), (55, 19), DUSK)
    return s.render(glow, DUSK)

def montarch_front():  # #46: a walking mountain, snow on the peak, pines on its flank, head slung low
    s = Sprite()
    s.tube('dusk', [(36, 50), (38, 56), (36, 60)], 6, 5)                                      # far fore leg
    s.poly('stone', [(8, 46), (16, 26), (25, 17), (34, 1), (42, 10), (49, 7), (57, 25), (63, 44), (61, 57), (14, 57)])  # the mountain
    s.poly('dusk', [(34, 1), (42, 10), (49, 7), (57, 25), (63, 44), (61, 57), (44, 57), (45, 38), (37, 22)])  # its shaded face
    s.poly('plume', [(23, 20), (34, 1), (42, 10), (49, 7), (55, 20), (49, 17), (45, 25), (40, 17), (35, 26), (31, 19), (27, 25)])  # snow
    for (x, y) in ((40, 30), (55, 29), (48, 34)):                                             # pines
        s.poly('leaf', [(x - 5, y + 13), (x, y), (x + 5, y + 13)])
    s.tube('stone', [(51, 50), (58, 54), (54, 58)], 7, 6)                                     # near hind leg
    s.tube('stone', [(26, 48), (20, 54), (24, 58)], 7, 6)                                     # near fore leg
    s.poly('dusk', [(2, 46), (27, 46), (22, 56), (12, 59), (4, 55)])                          # jaw
    s.oval('stone', (1, 29, 30, 51))                                                          # head
    s.poly('leaf', [(2, 38), (8, 29), (20, 26), (31, 34), (30, 40), (22, 35), (14, 38), (9, 35)])  # mossy brow
    glow = eye(7, 42, DUSK) + eye(19, 42, DUSK) + stroke((3, 49), (22, 50), DUSK)
    glow += [(x, y, DUSK) for x in (21, 25, 51, 55) for y in (61, 62)]                        # claws
    return s.render(glow, DUSK)

def montarch_back():
    s = Sprite()
    s.tube('stone', [(50, 50), (60, 54), (56, 60)], 6, 5)                                     # fore leg
    s.oval('stone', (40, 28, 63, 48))                                                         # head, turned away
    s.poly('leaf', [(42, 33), (50, 27), (60, 30), (62, 36), (54, 34), (46, 38)])              # mossy brow
    s.poly('stone', [(0, 64), (3, 44), (12, 26), (20, 20), (28, 3), (35, 11), (41, 8), (48, 28), (54, 48), (54, 64)])  # the mountain
    s.poly('dusk', [(28, 3), (35, 11), (41, 8), (48, 28), (54, 48), (54, 64), (38, 64), (39, 42), (31, 24)])  # shaded face
    s.poly('plume', [(17, 23), (28, 3), (35, 11), (41, 8), (47, 24), (42, 21), (38, 29), (33, 21), (29, 31), (25, 23), (20, 29)])  # snow
    for (x, y) in ((12, 34), (43, 36), (20, 40)):                                             # pines
        s.poly('leaf', [(x - 6, y + 16), (x, y), (x + 6, y + 16)])
    glow = stroke((29, 38), (26, 46), DUSK) + stroke((26, 46), (30, 58), DUSK)
    return s.render(glow, DUSK)

def brawlit_front():  # #47: a wiry young boxer stepping into a straight punch
    s = Sprite()
    s.tube('gold', [(36, 13), (48, 4), (61, 12)], 2, 1); s.tube('gold', [(36, 14), (50, 14), (58, 24)], 2, 1)  # headband tails
    s.tube('thorn', [(38, 42), (52, 44), (57, 58)], 5, 3)                                     # back leg, driving
    s.oval('silk', (49, 55, 63, 63))
    s.tube('thorn', [(28, 28), (32, 35), (36, 42)], 7, 6)                                     # lean body
    s.tube('thorn', [(32, 45), (13, 44), (19, 58)], 5, 3)                                     # front leg
    s.oval('silk', (7, 55, 24, 63))
    s.tube('char', [(30, 43), (35, 43), (41, 43)], 6, 6)                                      # shorts
    s.poly('thorn', [(20, 12), (18, 0), (28, 8)]); s.poly('thorn', [(29, 8), (39, 0), (38, 13)])  # ears
    s.oval('thorn', (16, 6, 40, 28))                                                          # head
    s.tube('gold', [(18, 13), (28, 9), (39, 13)], 2, 2)                                       # headband
    s.tube('thorn', [(35, 29), (50, 36), (46, 26)], 4, 3)                                     # guard arm
    s.oval('silk', (38, 17, 51, 30))
    s.tube('thorn', [(28, 32), (20, 34), (12, 34)], 4, 4)                                     # punching arm
    s.oval('silk', (0, 26, 17, 43))
    glow = eye(20, 19, INK) + eye(30, 18, INK) + stroke((21, 25), (28, 24), INK)
    glow += stroke((11, 28), (14, 40), RAMPS['silk'][0]) + stroke((7, 28), (10, 41), RAMPS['silk'][0])  # hand wraps
    return s.render(glow, INK)

def brawlit_back():
    s = Sprite()
    s.tube('thorn', [(40, 36), (52, 38), (56, 28)], 5, 4)                                     # punching arm
    s.oval('silk', (48, 13, 63, 29))
    s.tube('thorn', [(26, 60), (26, 46), (34, 32)], 11, 9)                                    # back
    s.tube('char', [(16, 62), (27, 65), (38, 62)], 7, 7)                                      # shorts
    s.poly('thorn', [(26, 16), (22, 2), (35, 12)]); s.poly('thorn', [(38, 12), (49, 3), (48, 18)])  # ears
    s.oval('thorn', (23, 10, 50, 34))                                                         # head
    s.tube('gold', [(25, 20), (36, 23), (49, 18)], 2, 2)                                      # headband and its tails
    s.tube('gold', [(27, 21), (14, 16), (4, 24)], 3, 1); s.tube('gold', [(27, 22), (16, 26), (10, 36)], 3, 1)
    s.tube('thorn', [(20, 40), (4, 46), (12, 54)], 5, 4)                                      # guard arm
    s.oval('silk', (7, 45, 22, 60))
    glow = stroke((33, 38), (28, 54), RAMPS['thorn'][0]) + stroke((12, 47), (17, 58), RAMPS['silk'][0])
    return s.render(glow, INK)

def grapplor_front():  # #48: a vast wrestler sunk in a squat, one open palm thrust out
    s = Sprite()
    s.tube('thorn', [(44, 46), (64, 42), (55, 59)], 9, 6); s.oval('thorn', (45, 55, 63, 64))  # far leg
    s.tube('thorn', [(26, 47), (6, 44), (14, 59)], 9, 6); s.oval('thorn', (4, 55, 23, 64))    # near leg
    s.tube('thorn', [(47, 26), (66, 28), (55, 42)], 7, 6)                                     # far arm, fist on its hip
    s.oval('thorn', (14, 17, 54, 55))                                                         # barrel of a body
    s.oval('bloom', (20, 28, 46, 53))                                                         # belly
    s.oval('thorn', (47, 36, 61, 49))
    s.tube('gold', [(16, 45), (34, 56), (52, 45)], 3, 3)                                      # rope belt
    s.poly('char', [(27, 51), (41, 51), (43, 62), (37, 59), (33, 63), (29, 59), (25, 62)])    # apron
    s.oval('thorn', (22, 5, 45, 27))                                                          # head
    s.poly('char', [(21, 15), (24, 6), (33, 3), (43, 6), (47, 15), (40, 10), (28, 10)])       # hair and topknot
    s.oval('char', (29, 0, 41, 7))
    s.tube('thorn', [(21, 27), (14, 26), (11, 32)], 7, 6)                                     # near arm
    for (a, b, c) in (((5, 28), (2, 22), (3, 17)), ((10, 26), (9, 19), (10, 14)), ((15, 27), (16, 20), (17, 16)), ((18, 36), (23, 34), (25, 30))):
        s.tube('bloom', [a, b, c], 2, 2)                                                      # fingers and thumb
    s.oval('bloom', (1, 24, 20, 43))                                                          # the palm
    glow = eye(27, 16, INK) + eye(37, 15, INK) + stroke((29, 23), (33, 22), INK) + stroke((33, 22), (38, 23), INK)
    glow += stroke((6, 31), (14, 37), RAMPS['bloom'][0])
    return s.render(glow, INK)

def grapplor_back():
    s = Sprite()
    s.tube('thorn', [(46, 34), (62, 38), (57, 24)], 7, 5)                                     # palm arm
    for (a, b, c) in (((52, 18), (50, 12), (51, 7)), ((56, 17), (56, 10), (57, 5)), ((60, 19), (62, 13), (61, 9))):
        s.tube('bloom', [a, b, c], 2, 2)
    s.oval('bloom', (48, 15, 63, 30))
    s.oval('thorn', (6, 25, 54, 74))                                                          # broad back
    s.tube('thorn', [(14, 36), (-4, 42), (7, 54)], 8, 6)                                      # near arm, fist on its hip
    s.oval('thorn', (21, 9, 46, 33))                                                          # head
    s.poly('char', [(20, 22), (23, 10), (34, 5), (45, 10), (47, 21), (40, 27), (28, 28)])     # hair and topknot
    s.oval('char', (27, 0, 41, 10))
    s.tube('gold', [(12, 54), (30, 63), (50, 53)], 4, 4)                                      # rope belt
    s.oval('gold', (24, 53, 36, 64))                                                          # its knot
    glow = stroke((32, 35), (30, 52), RAMPS['thorn'][0]) + stroke((18, 40), (25, 45), RAMPS['thorn'][0]) + stroke((44, 39), (37, 45), RAMPS['thorn'][0])
    return s.render(glow, INK)

def dozzle_front():  # #49: fast asleep on its own scrap of cloud, long cap drooping over
    s = Sprite()
    s.oval('foam', (34, 42, 63, 61))                                                          # cloud, far side
    s.tube('wing', [(26, 42), (42, 28), (50, 44)], 9, 10)                                     # curled body
    s.tube('wing', [(54, 46), (62, 60), (34, 54)], 5, 3)                                      # tail tucked round
    s.poly('wing', [(5, 34), (0, 20), (14, 26)])                                              # ear
    s.oval('wing', (4, 21, 37, 50))                                                           # head
    s.tube('sky', [(20, 20), (24, -6), (56, -4), (55, 20)], 11, 2)                            # nightcap
    s.oval('gold', (50, 18, 61, 29))                                                          # its bobble
    s.tube('foam', [(6, 32), (19, 24), (34, 30)], 3, 3)                                       # its brim
    s.oval('foam', (0, 47, 26, 63)); s.oval('foam', (18, 51, 48, 64))                         # cloud, near side
    s.tube('wing', [(30, 47), (24, 54), (14, 51)], 4, 3)                                      # paw hanging over the edge
    glow = stroke((9, 38), (12, 40), INK) + stroke((12, 40), (15, 39), INK) + stroke((23, 39), (26, 40), INK) + stroke((26, 40), (29, 38), INK)  # eyes shut
    glow += [(18, 44, INK), (19, 44, INK), (18, 45, INK), (19, 45, INK)]                      # a small snore
    return s.render(glow, INK)

def dozzle_back():
    s = Sprite()
    s.oval('foam', (38, 44, 64, 64))                                                          # cloud
    s.oval('wing', (8, 32, 48, 66))                                                           # curled back
    s.poly('wing', [(48, 32), (61, 24), (54, 40)])                                            # ear
    s.oval('wing', (22, 20, 55, 48))                                                          # head
    s.tube('sky', [(39, 24), (36, -6), (4, -4), (8, 22)], 13, 2)                              # nightcap
    s.oval('gold', (2, 20, 14, 32))
    s.tube('foam', [(24, 33), (40, 39), (54, 29)], 3, 3)                                      # brim
    s.tube('wing', [(14, 52), (-4, 58), (26, 58)], 5, 3)                                      # tail
    s.oval('foam', (0, 55, 30, 72)); s.oval('foam', (22, 57, 54, 72))
    glow = stroke((28, 48), (24, 56), RAMPS['wing'][0])
    return s.render(glow, INK)

def stare(x, y):  # the swaying one's eye: a pale ring round a red heart
    ring = [(x + dx, y + dy, WHITE) for dx in range(-1, 3) for dy in range(-1, 3) if dx in (-1, 2) or dy in (-1, 2)]
    return ring + [(x + dx, y + dy, RED) for dx in (0, 1) for dy in (0, 1)] + stroke((x - 2, y - 3), (x + 3, y - 2), INK)

def mesmerine_front():  # #50: a hooded charmer swaying on its coils, a gold disc swinging from one hand
    s = Sprite()
    s.tube('wing', [(36, 58), (72, 66), (59, 38)], 5, 1)                                      # tail tip, up behind
    s.tube('wing', [(30, 58), (72, 54), (26, 44), (31, 28)], 5, 8)                            # swaying body
    s.tube('silk', [(43, 53), (44, 46), (32, 42), (30, 34)], 3, 4)                            # pale front
    s.poly('bloom', [(30, 38), (13, 31), (5, 16), (13, 4), (30, 0), (47, 3), (56, 15), (49, 31)])  # hood
    s.oval('gold', (8, 12, 17, 24)); s.oval('gold', (44, 11, 53, 23))                         # its false eyes
    s.oval('wing', (18, 6, 43, 32))                                                           # head
    s.oval('silk', (22, 21, 38, 32))                                                          # chin
    s.tube('wing', [(40, 37), (56, 38), (58, 28)], 3, 2)                                      # far arm, beckoning
    s.tube('wing', [(30, 38), (12, 33), (11, 42)], 3, 2)                                      # near arm
    s.tube('gold', [(11, 44), (12, 47), (12, 50)], 1, 1)                                      # chain
    s.oval('gold', (4, 49, 19, 63))                                                           # the disc
    glow = stare(23, 17) + stare(34, 16) + stroke((27, 27), (33, 26), INK)
    glow += [(x, y, INK) for x in (12, 13, 48, 49) for y in (17, 18)]
    glow += stroke((9, 53), (14, 53), INK) + stroke((14, 53), (14, 58), INK) + stroke((14, 58), (9, 58), INK) + [(9, 57, INK), (9, 56, INK), (10, 56, INK), (11, 56, INK)]  # spiral
    return s.render(glow, INK)

def mesmerine_back():
    s = Sprite()
    s.tube('wing', [(26, 60), (-8, 66), (6, 40)], 6, 1)                                       # tail tip
    s.tube('wing', [(34, 66), (2, 54), (44, 48), (34, 28)], 10, 9)                            # swaying body
    s.tube('wing', [(40, 42), (56, 36), (56, 44)], 4, 2)                                      # arm with the disc
    s.tube('gold', [(56, 45), (56, 48), (56, 50)], 1, 1)
    s.oval('gold', (49, 49, 63, 63))
    s.oval('wing', (23, 3, 47, 26))                                                           # head, over the hood's edge
    s.poly('bloom', [(35, 44), (16, 36), (6, 20), (13, 8), (26, 11), (36, 14), (46, 10), (58, 7), (63, 19), (54, 35)])  # hood
    s.oval('gold', (13, 16, 24, 30)); s.oval('gold', (45, 15, 56, 29))                        # false eyes
    glow = stroke((35, 18), (35, 40), RAMPS['bloom'][0]) + [(x, y, INK) for x in (18, 19, 50, 51) for y in (22, 23)]
    return s.render(glow, INK)

REDRAWN = {
    41: (velvetail_front, velvetail_back),
    42: (echomite_front, echomite_back),
    43: (duskwing_front, duskwing_back),
    44: (pebblet_front, pebblet_back),
    45: (bouldrum_front, bouldrum_back),
    46: (montarch_front, montarch_back),
    47: (brawlit_front, brawlit_back),
    48: (grapplor_front, grapplor_back),
    49: (dozzle_front, dozzle_back),
    50: (mesmerine_front, mesmerine_back),
}
