# Redraws of #7 SPLASHKIT, #8 RIVOTTER, #9 TIDELORD and #10 NIBBIT, built from legend.py's layered shapes.
# Not run on its own: legend.py imports it and adds these to REDRAWN. Kept apart because legend.py is at the file size limit.
from legend import Sprite, RAMPS, stroke

RAMPS.update({  # cool colours only; shadows lean violet, light leans cyan
    'otter': [(40, 48, 104), (56, 96, 152), (96, 160, 192)],
    'stone': [(80, 80, 120), (128, 140, 168), (192, 204, 220)],
    'fur': [(96, 88, 136), (144, 156, 184), (200, 212, 232)],
})

DEEP = (12, 20, 52)    # the river line's outline
DUSK = (36, 24, 60)    # NIBBIT's outline
WHITE = RAMPS['plume'][2]

def eye(x, y, line):  # a narrow eye under a slanted brow
    return stroke((x - 1, y - 2), (x + 3, y - 1), line) + [(x, y, WHITE), (x + 1, y, line), (x + 2, y, line), (x + 1, y + 1, line)]

def nose(x, y):  # nose and the mouth under it
    return [(x, y, DEEP), (x + 1, y, DEEP), (x + 2, y, DEEP), (x + 1, y + 1, DEEP)] + stroke((x - 2, y + 4), (x + 1, y + 2), DEEP) + stroke((x + 1, y + 2), (x + 4, y + 4), DEEP)

def whiskers(x, y, dx):  # three whiskers leaving (x, y), to the side dx points
    return [p for dy in (-3, 0, 3) for p in stroke((x, y + dy // 3), (x + dx, y + dy), DEEP)]

def splashkit_front():  # #7: floating on its back, juggling pebbles
    s = Sprite()
    s.tube('otter', [(46, 48), (66, 50), (58, 20)], 8, 3)                                      # tail, curled up out of the water
    s.tube('otter', [(20, 42), (34, 50), (48, 47)], 12, 10)                                    # body lying back
    s.tube('plume', [(22, 41), (34, 46), (45, 43)], 7, 4)                                      # belly
    s.oval('fin', (39, 30, 49, 42)); s.oval('fin', (49, 34, 59, 45))                           # webbed hind feet
    s.tube('otter', [(36, 45), (44, 36), (42, 27)], 4, 3)                                      # far arm
    s.oval('otter', (3, 17, 12, 27)); s.oval('otter', (23, 14, 32, 24))                        # ears
    s.oval('otter', (3, 18, 31, 44))                                                           # head
    s.oval('plume', (6, 31, 25, 43))                                                           # muzzle
    s.tube('otter', [(24, 46), (33, 42), (32, 28)], 4, 3)                                      # near arm
    s.oval('stone', (29, 14, 39, 23)); s.oval('stone', (40, 2, 51, 12)); s.oval('stone', (52, 10, 60, 18))  # pebbles
    s.oval('fin', (0, 51, 40, 63)); s.oval('fin', (24, 53, 64, 64))                            # the river
    glow = eye(9, 28, DEEP) + eye(20, 27, DEEP) + nose(13, 34) + whiskers(10, 37, -5) + whiskers(22, 37, 7)
    glow += stroke((6, 57), (18, 57), WHITE) + stroke((40, 59), (54, 59), WHITE)
    return s.render(glow, DEEP)

def splashkit_back():
    s = Sprite()
    s.tube('otter', [(20, 58), (-6, 58), (8, 26)], 8, 3)                                       # tail
    s.tube('otter', [(28, 70), (24, 48), (34, 32)], 17, 10)                                    # back
    s.tube('otter', [(40, 42), (56, 46), (56, 30)], 5, 3)                                      # arm, tossing
    s.oval('otter', (22, 11, 31, 21)); s.oval('otter', (45, 13, 54, 23))                       # ears
    s.oval('otter', (23, 13, 52, 39))                                                          # back of the head
    s.oval('plume', (43, 28, 55, 37))                                                          # cheek, turned away
    s.oval('stone', (53, 17, 63, 26)); s.oval('stone', (44, 3, 54, 12)); s.oval('stone', (30, 0, 39, 8))  # pebbles
    glow = stroke((35, 40), (28, 62), RAMPS['otter'][0]) + whiskers(48, 32, 6)
    return s.render(glow, DEEP)

def rivotter_front():  # #8: upright behind its dam, a driftwood pole held across its chest
    s = Sprite()
    s.tube('otter', [(40, 48), (64, 52), (56, 24)], 10, 4)                                     # tail
    s.tube('otter', [(26, 30), (34, 40), (32, 54)], 9, 13)                                     # body
    s.tube('plume', [(25, 33), (29, 42), (28, 54)], 5, 7)                                      # chest
    s.poly('fin', [(20, 8), (28, 0), (28, 7), (40, 3), (34, 16)])                              # head crest
    s.oval('otter', (10, 7, 36, 31))                                                           # head
    s.oval('plume', (9, 20, 28, 32))                                                           # muzzle
    s.tube('stone', [(4, 52), (30, 40), (60, 12)], 4, 3)                                       # the pole
    s.tube('stone', [(46, 25), (48, 18), (45, 12)], 2, 1)                                      # a broken branch on it
    s.tube('otter', [(22, 33), (10, 38), (16, 46)], 5, 4)                                      # near arm, gripping low
    s.tube('otter', [(40, 34), (50, 34), (44, 27)], 5, 4)                                      # far arm, gripping high
    s.tube('stone', [(0, 60), (30, 54), (52, 62)], 4, 3)                                       # the dam
    s.tube('stone', [(14, 63), (38, 58), (64, 52)], 4, 4)
    glow = eye(14, 17, DEEP) + eye(25, 16, DEEP) + nose(16, 23) + whiskers(15, 26, -5) + whiskers(25, 26, 8)
    return s.render(glow, DEEP)

def rivotter_back():
    s = Sprite()
    s.tube('stone', [(2, 10), (26, 36), (62, 46)], 3, 4)                                       # the pole, in front of it
    s.tube('otter', [(26, 70), (22, 46), (34, 28)], 17, 9)                                     # back
    s.tube('otter', [(36, 40), (52, 52), (56, 42)], 6, 4)                                      # arm
    s.poly('fin', [(34, 10), (26, 0), (38, 5), (44, 0), (46, 10)])                             # head crest
    s.oval('otter', (25, 7, 50, 31))                                                           # back of the head
    s.oval('plume', (42, 20, 54, 30))                                                          # cheek, turned away
    s.tube('otter', [(20, 62), (-4, 56), (8, 30)], 10, 4)                                      # tail
    glow = stroke((34, 33), (26, 60), RAMPS['otter'][0]) + whiskers(46, 24, 7)
    return s.render(glow, DEEP)

def tidelord_front():  # #9: a heavy river king, its paddle tail raised over its head like a wave
    s = Sprite()
    s.tube('otter', [(44, 52), (70, 44), (64, -2), (34, 8)], 10, 5)                            # tail, up and over
    s.poly('fin', [(40, 3), (26, 0), (14, 4), (22, 8), (18, 16), (30, 14), (40, 14)])          # tail paddle
    s.tube('stone', [(46, 48), (52, 56), (56, 61)], 6, 5)                                      # far leg
    s.tube('otter', [(30, 34), (36, 42), (36, 54)], 13, 15)                                    # body
    s.tube('plume', [(27, 40), (30, 48), (30, 58)], 6, 7)                                      # chest
    s.poly('fin', [(10, 26), (2, 40), (14, 38), (14, 48), (26, 42), (32, 50), (38, 40), (48, 42), (40, 28)])  # mane like a breaking wave
    s.oval('otter', (8, 16, 38, 39))                                                           # head
    s.oval('plume', (8, 28, 30, 41))                                                           # muzzle
    s.tube('otter', [(20, 44), (6, 48), (9, 59)], 7, 5)                                        # near arm
    s.tube('otter', [(42, 44), (56, 46), (44, 58)], 8, 5)                                      # far arm
    s.oval('stone', (2, 55, 18, 64)); s.oval('stone', (36, 55, 52, 64))                        # clawed fists
    glow = eye(13, 24, DEEP) + eye(27, 23, DEEP) + nose(17, 31) + whiskers(14, 35, -5) + whiskers(27, 35, 10)
    glow += stroke((6, 60), (6, 63), DEEP) + stroke((11, 60), (11, 63), DEEP) + stroke((41, 60), (41, 63), DEEP) + stroke((46, 60), (46, 63), DEEP)
    return s.render(glow, DEEP)

def tidelord_back():
    s = Sprite()
    s.tube('otter', [(30, 70), (28, 46), (36, 28)], 20, 11)                                    # back
    s.tube('otter', [(44, 40), (62, 44), (58, 58)], 8, 6)                                      # arm
    s.poly('fin', [(22, 30), (12, 46), (26, 42), (28, 54), (38, 44), (48, 52), (48, 40), (60, 40), (50, 28)])  # mane
    s.oval('otter', (24, 9, 52, 33))                                                           # back of the head
    s.oval('plume', (44, 22, 58, 33))                                                          # cheek, turned away
    s.tube('otter', [(22, 62), (-12, 50), (0, -4), (30, 6)], 11, 5)                            # tail, up and over
    s.poly('fin', [(24, 3), (38, 0), (50, 4), (42, 8), (46, 16), (34, 13), (24, 14)])          # tail paddle
    glow = stroke((37, 36), (30, 62), RAMPS['otter'][0]) + whiskers(50, 27, 7)
    return s.render(glow, DEEP)

def nibbit_front():  # #10: a crouching garden thief, one ear up and one flopped, a leaf in its paws
    s = Sprite()
    s.oval('plume', (50, 38, 63, 51))                                                          # tail
    s.tube('fur', [(28, 25), (36, 2), (60, 12)], 6, 2)                                         # flopped ear
    s.oval('fur', (24, 31, 56, 60))                                                            # body
    s.oval('fur', (37, 40, 58, 61))                                                            # haunch
    s.oval('fur', (36, 55, 61, 64))                                                            # long hind foot
    s.tube('fur', [(20, 28), (10, 16), (12, 1)], 6, 3)                                         # raised ear
    s.tube('thorn', [(17, 24), (11, 15), (12, 5)], 2, 1)                                       # inside of the ear
    s.oval('fur', (7, 21, 37, 47))                                                             # head
    s.oval('plume', (8, 35, 28, 48))                                                           # cheeks
    s.poly('leaf', [(14, 46), (2, 49), (3, 58), (14, 60), (26, 52)])                           # the stolen leaf
    s.tube('fur', [(32, 46), (28, 54), (20, 53)], 4, 3)                                        # paws holding it
    s.oval('fur', (20, 56, 34, 63))
    glow = eye(12, 31, DUSK) + eye(26, 30, DUSK) + [(16, 38, DUSK), (17, 38, DUSK), (18, 38, DUSK), (17, 39, DUSK)]
    glow += stroke((17, 40), (17, 42), DUSK) + [(15, 43, WHITE), (16, 43, WHITE), (18, 43, WHITE), (19, 43, WHITE), (15, 44, WHITE), (19, 44, WHITE)]  # teeth
    glow += stroke((4, 56), (20, 50), RAMPS['leaf'][0])
    return s.render(glow, DUSK)

def nibbit_back():
    s = Sprite()
    s.tube('fur', [(28, 28), (6, 8), (4, 34)], 6, 2)                                           # flopped ear
    s.oval('fur', (8, 34, 50, 76))                                                             # back
    s.tube('fur', [(42, 29), (54, 16), (52, 1)], 7, 3)                                         # raised ear
    s.oval('fur', (20, 19, 50, 46))                                                            # back of the head
    s.oval('plume', (41, 33, 55, 44))                                                          # cheek, turned away
    s.poly('leaf', [(50, 42), (62, 38), (63, 50), (54, 54), (46, 48)])                         # the stolen leaf
    s.oval('fur', (36, 46, 56, 70))                                                            # haunch
    s.oval('plume', (9, 48, 28, 64))                                                           # tail
    glow = stroke((51, 46), (61, 41), RAMPS['leaf'][0]) + stroke((34, 47), (30, 58), RAMPS['fur'][0])
    return s.render(glow, DUSK)

REDRAWN = {
    7: (splashkit_front, splashkit_back),
    8: (rivotter_front, rivotter_back),
    9: (tidelord_front, tidelord_back),
    10: (nibbit_front, nibbit_back),
}
