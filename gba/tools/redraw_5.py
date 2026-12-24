# Redraws of #31 SPLASHARE to #40 KITLET, built from legend.py's layered shapes.
# Not run on its own: legend.py imports it and adds these to REDRAWN, like redraw_2.py.
from legend import Sprite, RAMPS, stroke
from redraw_2 import eye, DEEP, DUSK, WHITE
from redraw_3 import MOSS, INK, RED  # also adds the dusk, grub, silk, wing and bloom ramps

def splashare_front():  # #31: a water hare in mid leap, ears streaming, air tail high
    s = Sprite()
    s.oval('foam', (40, 4, 63, 29))                                                           # the air tail
    s.tube('sky', [(22, 20), (36, 0), (50, 16)], 4, 2)                                        # far ear
    s.tube('sky', [(42, 36), (62, 40), (58, 56)], 7, 3)                                       # far hind leg
    s.tube('sky', [(20, 28), (38, 26), (46, 42)], 9, 11)                                      # body
    s.tube('plume', [(18, 32), (26, 42), (40, 46)], 5, 3)                                     # belly
    s.tube('sky', [(44, 42), (60, 56), (30, 59)], 9, 3)                                       # near hind leg, long
    s.tube('sky', [(24, 36), (10, 40), (5, 52)], 5, 3)                                        # fore paws, reaching
    s.tube('sky', [(20, 18), (26, -4), (62, 34)], 5, 2)                                       # near ear
    s.tube('bloom', [(24, 12), (34, 4), (50, 20)], 2, 1)
    s.oval('sky', (5, 14, 29, 36))                                                            # head
    s.poly('plume', [(2, 29), (10, 24), (21, 30), (14, 36), (5, 35)])                         # muzzle
    glow = eye(11, 22, DEEP) + [(2, 29, DEEP), (3, 29, DEEP)] + stroke((4, 33), (12, 33), DEEP)
    glow += stroke((46, 11), (44, 18), WHITE) + [(47, 10, WHITE), (48, 9, WHITE)]
    return s.render(glow, DEEP)

def splashare_back():
    s = Sprite()
    s.tube('sky', [(28, 22), (6, -2), (2, 34)], 6, 2)                                         # far ear
    s.tube('sky', [(26, 70), (20, 40), (40, 28)], 16, 9)                                      # back
    s.oval('sky', (28, 14, 54, 38))                                                           # head
    s.poly('plume', [(48, 25), (60, 30), (56, 36), (44, 36)])                                 # muzzle, turned away
    s.tube('sky', [(38, 20), (38, -6), (10, 12)], 6, 2)                                       # near ear
    s.tube('sky', [(42, 42), (58, 46), (58, 60)], 6, 3)                                       # fore leg
    s.oval('foam', (4, 40, 34, 68))                                                           # the air tail
    glow = stroke((36, 34), (32, 52), RAMPS['sky'][0]) + stroke((10, 50), (16, 44), WHITE)
    return s.render(glow, DEEP)

def finnet_front():  # #32: a slim fish leaping upstream, bent like a bow over its spray
    s = Sprite()
    s.poly('coat', [(46, 46), (63, 38), (56, 50), (62, 63), (42, 56)])                        # forked tail
    s.poly('fin', [(30, 12), (50, 2), (48, 12), (60, 16), (50, 28)])                          # back fin
    s.tube('otter', [(14, 24), (52, 2), (64, 36), (46, 52)], 12, 4)                           # arched body
    s.tube('plume', [(14, 30), (36, 20), (50, 34), (42, 50)], 6, 2)                           # pale belly
    s.oval('otter', (3, 17, 27, 39))                                                          # head
    s.poly('plume', [(3, 30), (14, 32), (24, 37), (12, 40), (5, 37)])                         # lower jaw
    s.poly('coat', [(24, 32), (20, 52), (30, 46), (36, 40)])                                  # side fin
    s.oval('fin', (2, 56, 24, 64)); s.oval('fin', (18, 59, 46, 64))                           # spray
    glow = eye(10, 25, DEEP) + stroke((3, 33), (14, 34), DEEP) + stroke((21, 22), (23, 35), RAMPS['otter'][0])
    glow += [(x, y, WHITE) for (x, y) in ((8, 50), (9, 49), (16, 46), (4, 45), (30, 54))]     # drops
    return s.render(glow, DEEP)

def finnet_back():
    s = Sprite()
    s.poly('coat', [(16, 48), (0, 34), (6, 52), (0, 63), (22, 60)])                           # tail
    s.tube('otter', [(14, 56), (8, 20), (30, 8), (46, 24)], 7, 15)                            # body
    s.poly('fin', [(14, 28), (10, 6), (20, 12), (28, 2), (36, 14), (28, 22)])                 # back fin
    s.oval('otter', (32, 14, 62, 44))                                                         # head
    s.poly('plume', [(52, 32), (62, 34), (56, 42), (44, 42)])                                 # jaw
    s.poly('coat', [(34, 38), (44, 62), (48, 50), (52, 42)])                                  # near side fin
    s.poly('coat', [(20, 34), (4, 22), (12, 40), (22, 44)])                                   # far side fin
    glow = stroke((40, 22), (36, 40), RAMPS['otter'][0]) + eye(52, 25, DEEP)
    return s.render(glow, DEEP)

def regalfin_front():  # #33: a great lance-nosed fish with a crown sail and a long veil of a tail
    s = Sprite()
    s.poly('coat', [(46, 38), (63, 14), (58, 34), (64, 40), (56, 46), (63, 63), (44, 50)])    # veil tail
    s.poly('coat', [(20, 24), (24, 6), (30, 14), (38, 0), (42, 12), (56, 4), (50, 30)])       # crown sail
    s.tube('body', [(20, 34), (38, 26), (52, 44)], 15, 5)                                     # body
    s.tube('plume', [(16, 41), (32, 44), (46, 44)], 7, 3)                                     # belly
    s.oval('body', (8, 20, 34, 46))                                                           # head
    s.poly('gold', [(0, 2), (18, 23), (12, 28)])                                              # the horn
    s.poly('plume', [(8, 36), (20, 39), (28, 45), (16, 48), (10, 44)])                        # heavy jaw
    s.poly('coat', [(28, 40), (22, 63), (34, 55), (36, 62), (42, 44)])                        # near fin
    s.tube('gold', [(27, 23), (34, 32), (28, 43)], 1, 1)                                      # gill plate
    glow = eye(16, 30, DEEP) + [(17, 30, RAMPS['coat'][1])] + stroke((9, 40), (20, 39), DEEP)
    glow += stroke((24, 20), (26, 9), RAMPS['gold'][1]) + stroke((34, 14), (38, 4), RAMPS['gold'][1]) + stroke((44, 18), (53, 8), RAMPS['gold'][1])
    return s.render(glow, DEEP)

def regalfin_back():
    s = Sprite()
    s.poly('coat', [(18, 46), (0, 22), (6, 44), (0, 50), (6, 56), (0, 64), (24, 62)])         # veil tail
    s.tube('body', [(18, 62), (20, 32), (40, 28)], 8, 17)                                     # back
    s.oval('body', (28, 14, 58, 46))                                                          # head
    s.poly('gold', [(52, 22), (64, 2), (58, 30)])                                             # the horn
    s.poly('coat', [(14, 34), (8, 10), (20, 18), (24, 0), (34, 14), (46, 4), (40, 24), (30, 38)])  # crown sail
    s.poly('plume', [(48, 38), (60, 38), (54, 48), (42, 48)])                                 # jaw
    s.poly('coat', [(36, 44), (54, 64), (50, 50), (58, 52), (46, 40)])                        # near fin
    glow = stroke((24, 32), (12, 14), RAMPS['gold'][1]) + stroke((28, 28), (26, 6), RAMPS['gold'][1]) + eye(50, 28, DEEP)
    return s.render(glow, DEEP)

def seaskip_front():  # #34: a gliding sea bird, all long narrow wing, banking into the wind
    s = Sprite()
    s.poly('sky', [(34, 28), (48, 10), (63, 2), (60, 8), (52, 22), (40, 36)])                 # far wing
    s.poly('char', [(52, 8), (63, 2), (56, 16)])                                              # far wingtip
    s.poly('plume', [(42, 38), (60, 40), (54, 44), (62, 50), (40, 46)])                       # tail
    s.tube('plume', [(20, 30), (32, 36), (46, 42)], 9, 5)                                     # body
    s.oval('plume', (10, 19, 30, 38))                                                         # head
    s.poly('sky', [(12, 24), (18, 18), (30, 20), (34, 27), (22, 25)])                         # cap
    s.poly('gold', [(1, 34), (12, 27), (15, 33)])                                             # beak
    s.tube('gold', [(34, 44), (36, 50), (44, 52)], 2, 1)                                      # tucked feet
    s.poly('sky', [(26, 34), (40, 34), (30, 48), (12, 58), (0, 63), (10, 50)])                # near wing
    s.poly('char', [(0, 63), (8, 53), (15, 56)])                                              # near wingtip
    glow = eye(16, 27, INK) + stroke((5, 33), (13, 31), INK) + stroke((31, 38), (10, 56), RAMPS['sky'][0])
    return s.render(glow, INK)

def seaskip_back():
    s = Sprite()
    s.poly('sky', [(26, 34), (10, 20), (0, 4), (16, 10), (38, 28)])                           # left wing
    s.poly('sky', [(38, 36), (50, 34), (63, 40), (63, 56), (52, 46), (36, 48)])               # right wing
    s.poly('char', [(0, 4), (14, 10), (8, 16)]); s.poly('char', [(63, 56), (63, 42), (55, 46)])  # wingtips
    s.tube('plume', [(28, 58), (30, 40), (40, 28)], 12, 8)                                    # body
    s.oval('plume', (31, 13, 53, 34))                                                         # head
    s.poly('sky', [(32, 20), (38, 12), (50, 15), (52, 22), (40, 20)])                         # cap
    s.poly('gold', [(50, 23), (63, 28), (50, 30)])                                            # beak
    s.poly('char', [(20, 52), (36, 54), (38, 64), (28, 58), (14, 64)])                        # tail
    glow = stroke((34, 36), (28, 52), RAMPS['plume'][0]) + eye(45, 23, INK)
    return s.render(glow, INK)

def pelicrest_front():  # #35: a heavy pelican, chest out, a huge pouched beak and a swept crest
    s = Sprite()
    s.tube('coat', [(38, 10), (50, -2), (62, 6)], 4, 1)                                       # crest
    s.tube('coat', [(38, 14), (54, 10), (60, 20)], 3, 1)
    s.tube('gold', [(32, 52), (32, 58), (28, 61)], 3, 2); s.tube('gold', [(48, 52), (50, 58), (46, 61)], 3, 2)  # legs
    s.poly('gold', [(16, 63), (28, 57), (34, 63)]); s.poly('gold', [(36, 63), (46, 57), (52, 63)])
    s.oval('plume', (22, 30, 58, 57))                                                         # body
    s.tube('plume', [(36, 40), (46, 28), (34, 16)], 9, 6)                                     # neck in an S
    s.oval('plume', (24, 6, 44, 24))                                                          # head
    s.poly('gold', [(1, 32), (6, 26), (28, 11), (32, 19)])                                    # upper beak
    s.poly('coat', [(2, 33), (32, 18), (36, 28), (32, 44), (20, 50), (8, 44)])                # pouch
    s.poly('sky', [(36, 32), (54, 30), (63, 46), (56, 44), (60, 54), (44, 50)])               # wing
    glow = eye(31, 13, INK) + stroke((4, 31), (30, 18), RAMPS['gold'][0]) + [(2, 33, INK), (2, 34, INK)]
    glow += stroke((42, 38), (56, 48), RAMPS['sky'][0])
    return s.render(glow, INK)

def pelicrest_back():
    s = Sprite()
    s.tube('coat', [(26, 12), (10, 0), (2, 12)], 4, 1)                                        # crest
    s.tube('coat', [(28, 18), (10, 14), (6, 28)], 3, 1)
    s.poly('gold', [(40, 14), (63, 30), (60, 36), (38, 24)])                                  # beak
    s.poly('coat', [(40, 24), (60, 35), (54, 46), (40, 42)])                                  # pouch
    s.oval('plume', (8, 34, 56, 74))                                                          # body
    s.tube('plume', [(30, 46), (20, 30), (34, 20)], 11, 7)                                    # neck
    s.oval('plume', (23, 8, 45, 28))                                                          # head
    s.poly('sky', [(14, 42), (30, 38), (36, 54), (24, 64), (22, 56), (10, 64), (6, 50)])      # left wing
    s.poly('sky', [(36, 40), (52, 40), (60, 54), (54, 64), (50, 56), (40, 62)])               # right wing
    glow = stroke((18, 46), (16, 58), RAMPS['sky'][0]) + stroke((46, 46), (50, 56), RAMPS['sky'][0])
    return s.render(glow, INK)

def sporet_front():  # #36: a little one peering out from under a cap far too big for it
    s = Sprite()
    s.tube('silk', [(32, 32), (34, 44), (32, 52)], 10, 13)                                    # body
    s.oval('silk', (16, 54, 30, 63)); s.oval('silk', (36, 54, 50, 63))                        # feet
    s.tube('silk', [(23, 44), (8, 46), (10, 54)], 4, 3); s.tube('silk', [(42, 44), (56, 40), (54, 32)], 4, 3)  # arms
    s.poly('coat', [(1, 34), (6, 16), (20, 3), (40, 1), (56, 12), (63, 30), (48, 27), (32, 32), (16, 29)])  # cap, tipped
    s.oval('silk', (14, 9, 23, 16)); s.oval('silk', (34, 6, 46, 13)); s.oval('silk', (49, 18, 56, 24))  # spots
    s.poly('leaf', [(34, 4), (40, 0), (52, 1), (44, 6)])                                      # sprout
    glow = eye(24, 39, MOSS) + eye(36, 38, MOSS) + stroke((30, 47), (35, 46), MOSS)
    glow += [(x, y, WHITE) for (x, y) in ((4, 42), (5, 42), (59, 40), (60, 39), (58, 50), (8, 8))]  # spores
    return s.render(glow, MOSS)

def sporet_back():
    s = Sprite()
    s.tube('silk', [(32, 38), (32, 52), (32, 70)], 11, 18)                                    # body
    s.tube('silk', [(20, 48), (6, 52), (8, 60)], 5, 3); s.tube('silk', [(44, 48), (58, 46), (58, 36)], 5, 3)  # arms
    s.poly('coat', [(0, 36), (8, 16), (24, 3), (44, 3), (58, 18), (63, 38), (46, 34), (32, 42), (16, 35)])  # cap
    s.oval('silk', (16, 12, 28, 21)); s.oval('silk', (39, 17, 49, 27))                        # spots
    s.poly('leaf', [(30, 6), (20, 0), (10, 2), (20, 8)])                                      # sprout
    glow = stroke((32, 46), (32, 62), RAMPS['silk'][0])
    return s.render(glow, MOSS)

def fungrapple_front():  # #37: a low, wide fighter lunging behind one enormous fist
    s = Sprite()
    s.tube('silk', [(46, 30), (62, 34), (56, 20)], 6, 4)                                      # far arm, cocked
    s.oval('char', (48, 10, 63, 25))
    s.tube('silk', [(40, 42), (60, 46), (58, 60)], 8, 5)                                      # back leg
    s.tube('silk', [(34, 26), (38, 36), (42, 42)], 10, 9)                                     # torso, leaning in
    s.tube('silk', [(36, 44), (24, 46), (28, 60)], 8, 5)                                      # front leg
    s.oval('char', (18, 56, 36, 64)); s.oval('char', (48, 56, 63, 64))                        # feet
    s.oval('silk', (22, 15, 44, 36))                                                          # head
    s.poly('coat', [(8, 22), (16, 8), (32, 1), (48, 5), (56, 20), (44, 18), (32, 22), (20, 18)])  # cap
    s.oval('leaf', (20, 8, 28, 13)); s.oval('leaf', (37, 6, 47, 12))                          # spots
    s.tube('leaf', [(26, 38), (36, 44), (48, 40)], 3, 3)                                      # belt
    s.tube('silk', [(30, 34), (20, 48), (14, 40)], 6, 6)                                      # near arm
    s.oval('char', (1, 29, 23, 51))                                                           # the fist
    glow = eye(26, 25, MOSS) + eye(36, 24, MOSS) + stroke((28, 31), (35, 30), MOSS)
    glow += stroke((7, 34), (7, 45), MOSS) + stroke((12, 33), (12, 46), MOSS) + stroke((17, 34), (17, 45), MOSS)  # knuckles
    return s.render(glow, MOSS)

def fungrapple_back():
    s = Sprite()
    s.tube('silk', [(20, 36), (2, 42), (8, 28)], 7, 5)                                        # left arm
    s.oval('char', (1, 18, 17, 34))
    s.tube('silk', [(28, 70), (26, 46), (34, 32)], 16, 12)                                    # back
    s.oval('silk', (24, 15, 48, 38))                                                          # head
    s.poly('coat', [(10, 24), (18, 9), (34, 1), (50, 6), (60, 22), (46, 24), (34, 30), (22, 24)])  # cap
    s.oval('leaf', (20, 10, 29, 16)); s.oval('leaf', (40, 9, 50, 17))                         # spots
    s.tube('silk', [(40, 38), (56, 50), (52, 40)], 7, 6)                                      # right arm
    s.oval('char', (41, 27, 63, 49))                                                          # the fist
    s.tube('leaf', [(14, 56), (28, 62), (44, 56)], 3, 3)                                      # belt
    glow = stroke((31, 40), (27, 56), RAMPS['silk'][0])
    return s.render(glow, MOSS)

def delvit_front():  # #38: a hunched grub-digger, ridged back, two big shovel claws
    s = Sprite()
    s.tube('dusk', [(48, 46), (62, 48), (60, 61)], 4, 2)                                      # far legs
    s.tube('dusk', [(38, 50), (48, 56), (44, 62)], 4, 2)
    s.oval('stone', (20, 12, 62, 54))                                                         # humped back
    s.tube('dusk', [(24, 44), (40, 54), (56, 46)], 6, 3)                                      # underside
    s.oval('stone', (8, 22, 36, 48))                                                          # head
    s.tube('dusk', [(16, 26), (10, 8), (2, 12)], 2, 1); s.tube('dusk', [(26, 24), (28, 6), (40, 3)], 2, 1)  # feelers
    s.tube('dusk', [(34, 42), (32, 54), (30, 56)], 5, 4)                                      # far arm
    s.poly('gold', [(24, 52), (38, 50), (42, 63), (36, 58), (32, 64), (28, 58), (20, 63)])    # far claw
    s.tube('dusk', [(20, 42), (4, 40), (10, 50)], 6, 5)                                       # near arm
    s.poly('gold', [(2, 46), (17, 47), (18, 60), (13, 54), (9, 63), (6, 54), (0, 58)])        # near claw
    glow = eye(13, 32, DUSK) + eye(25, 31, DUSK) + stroke((14, 41), (24, 41), DUSK)
    glow += stroke((34, 15), (42, 48), RAMPS['stone'][0]) + stroke((46, 14), (52, 48), RAMPS['stone'][0])  # ridges
    return s.render(glow, DUSK)

def delvit_back():
    s = Sprite()
    s.tube('dusk', [(18, 46), (2, 48), (6, 34)], 6, 5)                                        # arms
    s.tube('dusk', [(46, 44), (62, 46), (58, 30)], 6, 5)
    s.poly('gold', [(0, 36), (2, 20), (7, 30), (11, 18), (14, 36)])                           # claws
    s.poly('gold', [(50, 32), (53, 14), (57, 26), (62, 16), (63, 34)])
    s.oval('stone', (20, 12, 46, 36))                                                         # head
    s.tube('dusk', [(26, 16), (18, -2), (8, 6)], 2, 1); s.tube('dusk', [(40, 16), (48, -2), (58, 6)], 2, 1)  # feelers
    s.oval('stone', (8, 28, 56, 74))                                                          # humped back
    glow = stroke((32, 30), (32, 63), RAMPS['stone'][0])
    glow += stroke((14, 42), (50, 42), RAMPS['stone'][0]) + stroke((10, 53), (54, 53), RAMPS['stone'][0])
    return s.render(glow, DUSK)

def cicadusk_front():  # #39: the grown cicada, wide head, four long glassy wings in a blur
    s = Sprite()
    s.poly('silk', [(30, 24), (44, 4), (58, 0), (62, 8), (50, 20), (36, 32)])                 # far wings
    s.poly('silk', [(34, 30), (56, 22), (63, 28), (58, 36), (40, 38)])
    s.tube('dusk', [(30, 36), (20, 46), (12, 46)], 3, 1); s.tube('dusk', [(36, 42), (32, 54), (22, 58)], 3, 1)  # legs
    s.tube('dusk', [(42, 44), (46, 56), (40, 63)], 3, 1)
    s.tube('dusk', [(24, 26), (40, 38), (56, 58)], 11, 2)                                     # body to a point
    s.oval('dusk', (6, 14, 32, 34))                                                           # wide head
    s.oval('grub', (3, 17, 13, 28)); s.oval('grub', (24, 12, 34, 23))                         # bulging eyes
    s.tube('grub', [(22, 34), (34, 40), (46, 52)], 2, 1)                                      # bright band
    s.poly('silk', [(28, 30), (40, 28), (62, 42), (64, 52), (54, 54), (38, 42)])              # near wing
    glow = stroke((31, 31), (58, 49), RAMPS['silk'][0]) + stroke((34, 22), (56, 4), RAMPS['silk'][0])  # veins
    glow += [(6, 21, WHITE), (7, 21, RED), (27, 16, WHITE), (28, 16, RED)] + stroke((13, 30), (20, 31), DUSK)
    return s.render(glow, DUSK)

def cicadusk_back():
    s = Sprite()
    s.tube('dusk', [(32, 34), (30, 48), (32, 63)], 11, 3)                                     # abdomen
    s.oval('dusk', (19, 12, 45, 34))                                                          # head
    s.oval('grub', (15, 14, 25, 25)); s.oval('grub', (39, 14, 49, 25))                        # eyes
    s.poly('silk', [(27, 30), (12, 12), (0, 6), (0, 18), (10, 28), (26, 38)])                 # fore wings
    s.poly('silk', [(37, 30), (52, 12), (63, 6), (63, 18), (54, 28), (38, 38)])
    s.poly('silk', [(28, 34), (10, 40), (4, 58), (14, 64), (24, 54), (31, 40)])               # long hind wings
    s.poly('silk', [(36, 34), (54, 40), (60, 58), (50, 64), (40, 54), (33, 40)])
    glow = stroke((26, 33), (3, 11), RAMPS['silk'][0]) + stroke((38, 33), (60, 11), RAMPS['silk'][0])
    glow += stroke((27, 38), (13, 58), RAMPS['silk'][0]) + stroke((37, 38), (51, 58), RAMPS['silk'][0])
    return s.render(glow, DUSK)

def kitlet_front():  # #40: twisted round in a circle, pouncing at the tip of its own tail
    s = Sprite()
    s.tube('fur', [(42, 46), (70, 30), (44, -6), (16, 12)], 7, 3)                             # tail, curled overhead
    s.oval('plume', (10, 6, 22, 18))                                                          # the tuft it wants
    s.tube('fur', [(28, 46), (42, 40), (50, 48)], 10, 11)                                     # body, rump up
    s.tube('fur', [(50, 48), (64, 60), (46, 61)], 6, 3)                                       # hind leg
    s.tube('fur', [(26, 50), (18, 60), (8, 61)], 5, 3)                                        # fore leg on the ground
    s.poly('fur', [(9, 34), (7, 17), (21, 29)]); s.poly('fur', [(28, 28), (43, 19), (38, 38)])  # ears
    s.poly('bloom', [(11, 30), (10, 22), (17, 29)]); s.poly('bloom', [(31, 30), (39, 24), (36, 34)])
    s.oval('fur', (8, 25, 38, 52))                                                            # head
    s.oval('plume', (11, 40, 28, 52))                                                         # muzzle
    s.tube('fur', [(32, 50), (40, 36), (30, 20)], 4, 3)                                       # paw swiping up
    s.oval('plume', (26, 16, 35, 24))
    glow = eye(15, 36, DUSK) + eye(26, 35, DUSK)
    glow += [(19, 43, DUSK), (20, 43, DUSK), (20, 44, DUSK)] + stroke((17, 48), (23, 47), DUSK)
    return s.render(glow, DUSK)

def kitlet_back():
    s = Sprite()
    s.tube('fur', [(26, 70), (26, 48), (34, 34)], 16, 11)                                     # back
    s.poly('fur', [(23, 22), (20, 3), (36, 14)]); s.poly('fur', [(40, 14), (56, 5), (52, 27)])  # ears
    s.oval('fur', (22, 11, 52, 40))                                                           # head
    s.oval('plume', (43, 27, 55, 38))                                                         # cheek, turned away
    s.tube('fur', [(22, 60), (-6, 48), (0, 12), (18, 10)], 7, 3)                              # tail
    s.oval('plume', (12, 5, 22, 15))                                                          # tuft
    s.tube('fur', [(40, 44), (58, 48), (58, 36)], 5, 4)                                       # paw
    glow = stroke((33, 40), (29, 60), RAMPS['fur'][0])
    return s.render(glow, DUSK)

REDRAWN = {
    31: (splashare_front, splashare_back),
    32: (finnet_front, finnet_back),
    33: (regalfin_front, regalfin_back),
    34: (seaskip_front, seaskip_back),
    35: (pelicrest_front, pelicrest_back),
    36: (sporet_front, sporet_back),
    37: (fungrapple_front, fungrapple_back),
    38: (delvit_front, delvit_back),
    39: (cicadusk_front, cicadusk_back),
    40: (kitlet_front, kitlet_back),
}
