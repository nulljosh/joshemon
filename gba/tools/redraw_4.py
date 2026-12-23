# Redraws of #21 HUSKNUT to #30 BUBBUN, built from legend.py's layered shapes.
# Not run on its own: legend.py imports it and adds these to REDRAWN, like redraw_2.py.
from legend import Sprite, RAMPS, stroke
from redraw_2 import eye, DEEP, WHITE
from redraw_3 import MOSS, INK, RED  # also adds the grub, silk, wing and bloom ramps

def husknut_front():  # #21: cross-legged under a split nut cap, playing a long pipe
    s = Sprite()
    s.poly('leaf', [(32, 26), (58, 34), (50, 40), (63, 52), (44, 50), (40, 60)])              # leaf cape
    s.tube('grub', [(32, 30), (36, 40), (34, 50)], 9, 11)                                     # body
    s.tube('grub', [(36, 50), (60, 48), (40, 61)], 7, 4)                                      # far leg, folded
    s.tube('grub', [(30, 52), (4, 50), (30, 61)], 7, 4)                                       # near leg, folded
    s.oval('grub', (13, 8, 43, 35))                                                           # head
    s.poly('char', [(12, 20), (13, 8), (24, 1), (36, 1), (27, 10), (22, 17)])                 # the cap, split in two
    s.poly('char', [(31, 9), (41, 3), (51, 10), (52, 25), (42, 18)])
    s.tube('stone', [(12, 29), (30, 38), (60, 58)], 2, 4)                                     # the pipe
    s.tube('grub', [(40, 34), (52, 42), (42, 47)], 4, 3)                                      # far arm
    s.tube('grub', [(24, 34), (8, 44), (24, 38)], 4, 3)                                       # near arm
    glow = eye(20, 21, MOSS) + eye(32, 20, MOSS) + [(x, y, MOSS) for (x, y) in ((33, 40), (39, 44), (46, 48))]  # finger holes
    glow += stroke((48, 36), (60, 50), RAMPS['leaf'][0])
    return s.render(glow, MOSS)

def husknut_back():
    s = Sprite()
    s.tube('stone', [(40, 30), (52, 32), (63, 42)], 2, 4)                                     # the pipe
    s.tube('grub', [(28, 70), (26, 48), (32, 34)], 17, 10)                                    # back
    s.oval('grub', (18, 8, 50, 37))                                                           # head
    s.poly('char', [(16, 26), (17, 10), (28, 2), (32, 10), (33, 32), (24, 32)])               # cap halves
    s.poly('char', [(35, 10), (40, 2), (52, 10), (53, 27), (44, 33), (37, 30)])
    s.poly('leaf', [(20, 34), (44, 36), (60, 58), (46, 56), (42, 64), (30, 56), (16, 64), (14, 52), (4, 56)])
    s.tube('grub', [(40, 40), (58, 46), (50, 36)], 5, 3)                                      # arm
    glow = stroke((31, 38), (30, 54), RAMPS['leaf'][0])
    return s.render(glow, MOSS)

def oakenshade_front():  # #22: a tall old wind spirit, leaf cloak blown wide, a leaf fan raised
    s = Sprite()
    s.poly('leaf', [(22, 24), (44, 22), (63, 30), (54, 36), (63, 48), (52, 49), (60, 63), (40, 57), (30, 63), (20, 56), (4, 62), (14, 40)])  # cloak
    s.tube('char', [(30, 28), (34, 40), (32, 54)], 8, 9)                                      # trunk
    s.tube('char', [(28, 52), (22, 56), (20, 61)], 5, 4); s.tube('char', [(38, 52), (44, 56), (46, 61)], 5, 4)  # legs
    s.oval('grub', (20, 7, 42, 29))                                                           # face
    s.poly('silk', [(19, 21), (30, 25), (43, 20), (42, 34), (36, 32), (37, 46), (29, 40), (24, 49), (23, 35), (17, 33)])  # beard
    s.poly('char', [(16, 16), (12, 2), (23, 8), (31, 0), (39, 8), (52, 1), (46, 17), (31, 11)])  # branching crown
    s.tube('char', [(38, 34), (54, 34), (54, 22)], 4, 3)                                      # far arm
    s.poly('leaf', [(54, 24), (44, 14), (48, 4), (55, 10), (61, 2), (63, 16)])                # the fan
    s.tube('char', [(24, 34), (8, 36), (8, 48)], 5, 3)                                        # near arm
    glow = eye(24, 17, MOSS) + eye(34, 16, MOSS) + [(25, 17, RED), (35, 16, RED)]
    glow += stroke((55, 22), (55, 9), RAMPS['leaf'][0]) + stroke((8, 56), (20, 36), RAMPS['leaf'][0])
    return s.render(glow, MOSS)

def oakenshade_back():
    s = Sprite()
    s.tube('char', [(42, 36), (58, 34), (56, 22)], 5, 3)                                      # arm
    s.poly('leaf', [(56, 24), (45, 13), (49, 3), (55, 10), (61, 2), (63, 17)])                # the fan
    s.oval('grub', (20, 8, 45, 32))                                                           # head
    s.poly('silk', [(40, 22), (52, 26), (48, 36), (38, 32)])                                  # beard, blowing past
    s.poly('char', [(17, 18), (12, 2), (24, 9), (32, 0), (40, 9), (52, 4), (46, 19), (32, 13)])
    s.poly('leaf', [(20, 26), (44, 26), (60, 44), (52, 46), (63, 63), (46, 58), (36, 64), (26, 56), (12, 64), (12, 52), (0, 54), (10, 40)])
    glow = stroke((32, 30), (31, 56), RAMPS['leaf'][0]) + stroke((31, 38), (14, 50), RAMPS['leaf'][0]) + stroke((32, 38), (52, 52), RAMPS['leaf'][0])
    return s.render(glow, MOSS)

def swiftlet_front():  # #23: a little bird with its chest puffed, shouting upward
    s = Sprite()
    s.poly('char', [(42, 42), (63, 30), (56, 42), (63, 46), (44, 52)])                        # forked tail
    s.tube('gold', [(28, 52), (26, 58), (22, 61)], 2, 2); s.tube('gold', [(40, 52), (42, 58), (40, 61)], 2, 2)  # legs
    s.poly('gold', [(12, 63), (20, 58), (28, 63)]); s.poly('gold', [(34, 63), (40, 58), (48, 63)])
    s.oval('sky', (14, 24, 52, 56))                                                           # body
    s.oval('sky', (9, 12, 39, 40))                                                            # head
    s.poly('sky', [(22, 16), (36, 2), (33, 13), (46, 9), (34, 22)])                           # crest
    s.oval('plume', (12, 32, 36, 55))                                                         # puffed chest
    s.poly('char', [(3, 24), (18, 24), (16, 36), (6, 34)])                                    # open mouth
    s.poly('gold', [(0, 8), (20, 20), (10, 26)])                                              # upper beak
    s.poly('gold', [(2, 41), (8, 31), (20, 31)])                                              # lower beak
    s.poly('char', [(32, 32), (52, 28), (60, 16), (56, 36), (46, 46), (34, 42)])              # wing, flicked up
    glow = eye(21, 23, INK) + stroke((38, 36), (50, 33), RAMPS['char'][2])
    return s.render(glow, INK)

def swiftlet_back():
    s = Sprite()
    s.oval('sky', (12, 30, 50, 70))                                                           # back
    s.oval('sky', (22, 13, 50, 40))                                                           # head
    s.poly('sky', [(28, 18), (16, 2), (30, 12), (32, 2), (40, 16)])                           # crest
    s.poly('gold', [(46, 20), (62, 10), (52, 26)]); s.poly('gold', [(47, 31), (62, 36), (48, 37)])  # beak, open
    s.oval('plume', (40, 34, 52, 54))                                                         # chest, seen past the wing
    s.poly('char', [(26, 38), (8, 32), (1, 18), (2, 42), (14, 56), (30, 52)])                 # wings
    s.poly('char', [(36, 40), (56, 36), (63, 24), (60, 46), (46, 56), (34, 50)])
    s.poly('char', [(22, 54), (36, 54), (40, 63), (30, 59), (16, 63)])                        # tail
    glow = stroke((31, 40), (29, 52), RAMPS['sky'][0])
    return s.render(glow, INK)

def gustwing_front():  # #24: a falcon in a dive, wings swept high, talons first
    s = Sprite()
    s.poly('char', [(34, 26), (44, 8), (63, 0), (58, 10), (63, 14), (54, 20), (58, 26), (42, 36)])  # far wing
    s.poly('char', [(46, 40), (63, 42), (56, 46), (62, 54), (42, 48)])                        # tail
    s.tube('sky', [(20, 30), (34, 30), (46, 44)], 10, 7)                                      # body
    s.tube('plume', [(18, 36), (28, 42), (42, 48)], 6, 3)                                     # breast
    s.tube('gold', [(32, 46), (30, 54), (20, 56)], 3, 2); s.tube('gold', [(42, 48), (44, 58), (36, 61)], 3, 2)  # legs
    s.poly('gold', [(8, 54), (22, 52), (20, 56), (12, 63), (16, 56)])                         # talons
    s.poly('gold', [(26, 59), (38, 58), (34, 64), (32, 61), (24, 64)])
    s.oval('sky', (7, 23, 30, 44))                                                            # head
    s.poly('gold', [(9, 32), (1, 40), (3, 48), (8, 40), (15, 41)])                            # hooked beak
    s.poly('sky', [(24, 34), (16, 14), (2, 2), (12, 4), (10, 0), (24, 8), (26, 2), (36, 16), (40, 34), (32, 42)])  # near wing
    glow = eye(13, 31, INK) + [(14, 31, RED)] + stroke((10, 6), (30, 30), RAMPS['sky'][0]) + stroke((20, 8), (34, 28), RAMPS['sky'][0])
    return s.render(glow, INK)

def gustwing_back():
    s = Sprite()
    s.poly('sky', [(24, 34), (10, 22), (0, 2), (10, 8), (10, 2), (20, 14), (34, 28)])         # wings in a high V
    s.poly('sky', [(38, 32), (52, 16), (63, 0), (62, 12), (56, 12), (58, 22), (50, 22), (50, 40)])
    s.tube('sky', [(28, 66), (26, 46), (40, 28)], 13, 9)                                      # back
    s.oval('sky', (31, 14, 53, 34))                                                           # head
    s.poly('gold', [(49, 20), (61, 24), (62, 34), (56, 28), (48, 29)])                        # beak
    s.poly('char', [(24, 40), (6, 36), (0, 22), (2, 44), (12, 54), (26, 54)])                 # wing coverts
    s.poly('char', [(38, 40), (54, 34), (63, 18), (60, 42), (50, 52), (36, 54)])
    s.poly('plume', [(20, 54), (36, 54), (42, 64), (28, 58), (12, 64)])                       # tail band
    glow = stroke((38, 34), (30, 52), RAMPS['sky'][0])
    return s.render(glow, INK)

def mindle_front():  # #25: a timid thing curled up, peering over the tail it hides behind
    s = Sprite()
    s.tube('wing', [(24, 24), (2, 14), (4, 38)], 7, 2); s.tube('wing', [(40, 22), (64, 10), (60, 36)], 7, 2)  # drooping ears
    s.oval('wing', (16, 30, 50, 62))                                                          # body
    s.oval('wing', (15, 14, 49, 44))                                                          # head
    s.oval('silk', (21, 26, 43, 43))                                                          # face
    s.tube('bloom', [(48, 52), (38, 30), (16, 46)], 9, 6)                                     # tail held up as a screen
    s.tube('bloom', [(48, 52), (36, 66), (8, 56)], 9, 2)
    s.oval('silk', (17, 41, 27, 49)); s.oval('silk', (34, 36, 44, 44))                        # hands gripping it
    s.oval('bloom', (28, 9, 36, 19))                                                          # sensing bead
    glow = eye(25, 31, INK) + eye(36, 30, INK) + [(31, 12, WHITE), (31, 13, WHITE)]
    return s.render(glow, INK)

def mindle_back():
    s = Sprite()
    s.tube('wing', [(24, 24), (0, 18), (6, 44)], 8, 2); s.tube('wing', [(40, 24), (64, 14), (58, 42)], 8, 2)
    s.oval('wing', (10, 32, 54, 72))
    s.oval('wing', (15, 13, 49, 45))
    s.oval('bloom', (27, 8, 37, 19))
    s.tube('bloom', [(34, 58), (64, 60), (52, 30)], 9, 3)                                     # tail
    glow = stroke((32, 22), (31, 54), RAMPS['wing'][0])
    return s.render(glow, INK)

def psyrene_front():  # #26: floating upright, ribbons rippling around it
    s = Sprite()
    s.tube('sky', [(28, 34), (0, 24), (6, 44), (2, 58)], 4, 1)                                # ribbons
    s.tube('sky', [(36, 32), (66, 40), (44, 2), (62, 2)], 4, 1)
    s.tube('wing', [(32, 30), (30, 46), (48, 48), (38, 63)], 9, 1)                            # body tapering to a wisp
    s.tube('silk', [(30, 30), (28, 40), (34, 48)], 5, 2)
    s.tube('wing', [(26, 32), (12, 36), (14, 24)], 3, 2); s.tube('wing', [(38, 32), (50, 28), (48, 18)], 3, 2)  # arms
    s.tube('bloom', [(28, 14), (44, -2), (58, 18)], 7, 2)                                     # long hair lock
    s.oval('wing', (19, 7, 43, 30))                                                           # head
    s.oval('silk', (21, 14, 37, 29))                                                          # face
    s.poly('bloom', [(17, 18), (22, 3), (36, 4), (44, 16), (32, 12), (24, 14)])               # fringe
    glow = eye(23, 20, INK) + eye(32, 19, INK) + [(29, 9, WHITE), (6, 14, WHITE), (7, 14, WHITE), (54, 54, WHITE), (55, 54, WHITE)]
    return s.render(glow, INK)

def psyrene_back():
    s = Sprite()
    s.tube('sky', [(28, 38), (-4, 36), (20, 10), (2, 4)], 4, 1)
    s.tube('sky', [(36, 40), (62, 48), (50, 56), (62, 62)], 4, 1)
    s.tube('wing', [(32, 30), (28, 50), (36, 72)], 9, 12)                                     # back
    s.tube('wing', [(24, 34), (8, 44), (8, 32)], 4, 2); s.tube('wing', [(40, 34), (56, 40), (56, 26)], 4, 2)
    s.oval('wing', (20, 8, 46, 33))
    s.tube('bloom', [(32, 14), (26, 34), (44, 46), (34, 60)], 11, 2)                          # hair down the back
    glow = stroke((31, 18), (30, 34), RAMPS['bloom'][0])
    return s.render(glow, INK)

def oraclea_front():  # #27: a tall seer in a bell robe under a gold ring, palms open
    s = Sprite()
    for k in range(2): s.tube('gold', [(10, 24), (8 + k, -8), (56, -6), (54, 24)], 2, 2)      # the ring
    s.poly('wing', [(25, 27), (39, 27), (46, 44), (60, 63), (46, 59), (38, 64), (28, 59), (18, 64), (4, 62), (18, 44)])  # robe
    s.poly('silk', [(29, 30), (35, 30), (40, 58), (32, 63), (24, 58)])                        # front panel
    s.tube('wing', [(27, 32), (10, 34), (7, 44)], 4, 6); s.tube('wing', [(37, 32), (54, 34), (57, 44)], 4, 6)  # sleeves
    s.oval('silk', (2, 43, 12, 51)); s.oval('silk', (52, 43, 62, 51))                         # hands
    s.oval('silk', (22, 9, 42, 31))                                                           # head
    s.poly('bloom', [(20, 22), (19, 10), (32, 3), (45, 10), (44, 22), (38, 13), (32, 17), (26, 13)])  # hood
    s.poly('gold', [(27, 30), (37, 30), (32, 38)])                                            # clasp
    glow = stroke((25, 21), (29, 22), INK) + stroke((35, 22), (39, 21), INK) + stroke((30, 27), (34, 27), INK)  # eyes shut
    glow += [(x, y, (120, 250, 240)) for (x, y) in ((32, 16), (31, 17), (32, 17), (33, 17), (32, 18))]   # third eye
    glow += [(x, y, WHITE) for x in (6, 7, 56, 57) for y in (38, 39)]
    return s.render(glow, INK)

def oraclea_back():
    s = Sprite()
    for k in range(2): s.tube('gold', [(8, 28), (6 + k, -8), (58, -6), (56, 28)], 2, 2)
    s.poly('wing', [(24, 26), (40, 26), (50, 46), (63, 64), (1, 64), (14, 46)])
    s.tube('wing', [(26, 32), (6, 34), (5, 48)], 5, 7); s.tube('wing', [(38, 32), (58, 34), (59, 48)], 5, 7)
    s.oval('silk', (22, 10, 42, 30))
    s.poly('bloom', [(19, 26), (20, 10), (32, 3), (44, 10), (45, 26), (38, 34), (32, 52), (26, 34)])  # hood down the back
    glow = stroke((32, 8), (32, 44), RAMPS['bloom'][0]) + stroke((22, 54), (18, 63), RAMPS['wing'][0]) + stroke((42, 54), (46, 63), RAMPS['wing'][0])
    return s.render(glow, INK)

def jellink_front():  # #28: a small jelly tipped to one side, trailing hooked threads
    s = Sprite()
    for (a, b, c) in (((16, 34), (2, 46), (10, 62)), ((26, 38), (34, 50), (22, 63)), ((38, 36), (32, 52), (46, 62)), ((48, 30), (64, 44), (58, 58))):
        s.tube('wing', [a, b, c], 3, 1)                                                       # stinging threads
        s.oval('wing', (c[0] - 3, c[1] - 3, c[0] + 2, c[1] + 2))
    s.tube('fin', [(18, 24), (30, 30), (48, 20)], 14, 13)                                     # bell
    s.oval('fin', (10, 2, 50, 36))
    s.tube('foam', [(9, 31), (30, 45), (56, 25)], 4, 3)                                       # frilled rim
    s.oval('foam', (18, 7, 30, 14))                                                           # sheen
    glow = eye(21, 25, DEEP) + eye(35, 22, DEEP) + stroke((29, 31), (34, 29), DEEP)
    return s.render(glow, DEEP)

def jellink_back():
    s = Sprite()
    for (a, b, c) in (((14, 36), (0, 48), (6, 60)), ((26, 40), (36, 52), (20, 62)), ((40, 40), (30, 54), (44, 62)), ((50, 34), (64, 46), (56, 60))):
        s.tube('wing', [a, b, c], 4, 1)
    s.oval('fin', (6, 4, 58, 46))
    s.tube('foam', [(6, 32), (32, 52), (58, 30)], 4, 4)
    s.oval('foam', (34, 9, 46, 17))
    glow = stroke((24, 10), (20, 36), RAMPS['fin'][0]) + stroke((34, 22), (34, 40), RAMPS['fin'][0])
    return s.render(glow, DEEP)

def medusail_front():  # #29: a broad jelly riding high under a tall sail, long arms whipping
    s = Sprite()
    for (a, b, c, d) in (((14, 42), (0, 52), (12, 56), (2, 63)), ((24, 46), (36, 56), (12, 58), (20, 63)),
                         ((40, 46), (26, 56), (52, 58), (40, 63)), ((50, 42), (66, 48), (46, 58), (62, 63))):
        s.tube('wing', [a, b, c, d], 3, 1)
    s.poly('bloom', [(20, 26), (26, 8), (44, 0), (62, 2), (56, 10), (60, 18), (52, 20), (54, 30)])  # sail
    s.oval('fin', (4, 18, 58, 50))                                                            # bell
    s.tube('foam', [(4, 37), (30, 56), (58, 35)], 4, 4)                                       # frill
    s.tube('wing', [(12, 25), (28, 17), (46, 23)], 2, 2)                                      # crown band
    glow = eye(17, 34, DEEP) + eye(35, 33, DEEP) + [(18, 34, RED), (36, 33, RED)] + stroke((24, 42), (34, 41), DEEP)
    glow += stroke((30, 18), (44, 3), RAMPS['bloom'][0]) + stroke((40, 20), (56, 6), RAMPS['bloom'][0])
    return s.render(glow, DEEP)

def medusail_back():
    s = Sprite()
    for (a, b, c, d) in (((14, 46), (0, 54), (14, 58), (4, 63)), ((28, 50), (40, 56), (18, 60), (26, 63)),
                         ((40, 50), (28, 56), (50, 60), (40, 63)), ((52, 46), (66, 52), (46, 58), (60, 63))):
        s.tube('wing', [a, b, c, d], 4, 1)
    s.oval('fin', (2, 20, 62, 56))
    s.tube('foam', [(3, 42), (32, 62), (61, 40)], 4, 4)
    s.poly('bloom', [(18, 36), (20, 12), (36, 0), (60, 2), (52, 10), (56, 20), (46, 22), (48, 36), (34, 40)])  # sail
    glow = stroke((26, 34), (40, 5), RAMPS['bloom'][0]) + stroke((36, 34), (52, 6), RAMPS['bloom'][0])
    return s.render(glow, DEEP)

def bubbun_front():  # #30: a rabbit bobbing on a big air-filled tail, ears up like paddles
    s = Sprite()
    s.oval('foam', (30, 28, 63, 61))                                                          # the air tail
    s.tube('sky', [(18, 24), (4, 14), (10, 2)], 5, 4); s.tube('sky', [(26, 22), (34, 6), (48, 4)], 5, 4)  # ears
    s.tube('bloom', [(15, 18), (9, 12), (11, 5)], 2, 1); s.tube('bloom', [(29, 17), (35, 9), (44, 6)], 2, 1)
    s.tube('sky', [(22, 36), (26, 46), (32, 52)], 9, 11)                                      # body
    s.oval('plume', (14, 40, 32, 58))                                                         # chest
    s.oval('sky', (6, 18, 36, 45))                                                            # head
    s.oval('plume', (7, 33, 27, 45))                                                          # muzzle
    s.tube('sky', [(18, 46), (8, 46), (8, 52)], 3, 3)                                         # near paw
    s.oval('sky', (6, 55, 28, 64)); s.oval('sky', (30, 56, 48, 64))                           # feet
    glow = eye(12, 30, DEEP) + eye(24, 29, DEEP) + [(16, 36, DEEP), (17, 36, DEEP), (17, 37, DEEP)] + stroke((13, 40), (21, 40), DEEP)
    glow += stroke((52, 33), (58, 40), WHITE) + [(53, 33, WHITE), (54, 34, WHITE)]
    return s.render(glow, DEEP)

def bubbun_back():
    s = Sprite()
    s.tube('sky', [(24, 22), (8, 14), (10, 1)], 6, 4); s.tube('sky', [(40, 22), (48, 4), (60, 8)], 6, 4)
    s.oval('sky', (10, 34, 54, 72))                                                           # back
    s.oval('sky', (17, 14, 49, 43))                                                           # head
    s.oval('plume', (43, 29, 54, 40))                                                         # cheek, turned away
    s.oval('foam', (14, 40, 50, 70))                                                          # the air tail
    glow = stroke((20, 47), (26, 43), WHITE) + stroke((32, 24), (32, 36), RAMPS['sky'][0])
    return s.render(glow, DEEP)

REDRAWN = {
    21: (husknut_front, husknut_back),
    22: (oakenshade_front, oakenshade_back),
    23: (swiftlet_front, swiftlet_back),
    24: (gustwing_front, gustwing_back),
    25: (mindle_front, mindle_back),
    26: (psyrene_front, psyrene_back),
    27: (oraclea_front, oraclea_back),
    28: (jellink_front, jellink_back),
    29: (medusail_front, medusail_back),
    30: (bubbun_front, bubbun_back),
}
