# Redraws of #41 VELVETAIL to #50 MESMERINE, built from legend.py's layered shapes.
# Not run on its own: legend.py imports it and adds these to REDRAWN, like redraw_2.py.
from legend import Sprite, RAMPS, stroke
from redraw_2 import eye, DEEP, DUSK, WHITE
from redraw_3 import MOSS, INK, NIGHT  # NIGHT: the dark line's outline

def velvetail_front():  # #41: sitting tall, a plush tail curled up the side, soft cone ears
    s = Sprite()
    s.tube('fur', [(40, 56), (60, 60), (60, 40), (48, 30)], 5, 3)                             # tail, curled up
    s.oval('plume', (54, 24, 64, 34))                                                         # tail tip
    s.oval('fur', (18, 34, 44, 60))                                                           # body
    s.tube('plume', [(26, 40), (30, 52), (30, 58)], 5, 3)                                     # chest fur
    s.poly('fur', [(14, 12), (16, 2), (26, 8)]); s.poly('fur', [(28, 10), (34, 0), (36, 14)])  # ears
    s.poly('bloom', [(18, 8), (19, 4), (23, 8)])                                              # inner ear
    s.oval('fur', (12, 10, 36, 38))                                                           # head
    s.oval('plume', (16, 24, 30, 36))                                                         # muzzle
    s.oval('fur', (20, 56, 34, 64))                                                           # feet
    glow = eye(17, 19, DUSK) + eye(27, 19, DUSK) + [(23, 28, DUSK)]
    return s.render(glow, DUSK)

def velvetail_back():
    s = Sprite()
    s.tube('fur', [(30, 60), (20, 46), (34, 30)], 14, 10)                                     # back
    s.tube('fur', [(40, 54), (58, 58), (60, 42)], 5, 3)                                       # tail, over the side
    s.oval('plume', (54, 38, 64, 48))                                                         # tail tip
    s.poly('fur', [(22, 12), (24, 0), (34, 8)]); s.poly('fur', [(38, 10), (46, 0), (46, 14)])  # ears
    s.oval('fur', (20, 8, 48, 34))                                                            # head
    s.tube('plume', [(28, 40), (32, 50), (30, 58)], 4, 3)                                     # nape fluff
    glow = stroke((32, 44), (30, 60), RAMPS['fur'][0])
    return s.render(glow, DUSK)

def echomite_front():  # #42: a round thing with no eyes worth mentioning, huge fan ears, squeaking
    s = Sprite()
    s.poly('fin', [(10, 30), (0, 8), (12, 4), (20, 24)])                                      # left ear fan
    s.poly('fin', [(40, 28), (46, 2), (58, 6), (50, 30)])                                     # right ear fan
    s.oval('stone', (14, 24, 48, 58))                                                         # body
    s.oval('plume', (18, 34, 44, 52))                                                         # pale belly
    s.oval('stone', (18, 54, 30, 62)); s.oval('stone', (36, 54, 48, 62))                      # feet
    glow = stroke((22, 36), (28, 36), DEEP) + stroke((34, 36), (40, 36), DEEP) + [(31, 44, DEEP), (32, 44, DEEP)]
    glow += stroke((54, 36), (60, 30), WHITE) + stroke((56, 42), (62, 40), WHITE)            # squeaks
    return s.render(glow, DEEP)

def echomite_back():
    s = Sprite()
    s.poly('fin', [(10, 24), (0, 8), (12, 2), (24, 18)])                                      # left ear fan
    s.poly('fin', [(42, 18), (54, 0), (60, 10), (48, 30)])                                    # right ear fan
    s.oval('stone', (12, 20, 52, 62))                                                         # body
    s.oval('plume', (28, 54, 36, 62))                                                         # tail puff
    glow = stroke((32, 30), (32, 52), RAMPS['stone'][0])
    return s.render(glow, DEEP)

def duskwing_front():  # #43: a small dark bird, wings swept down, flocking out of the dusk
    s = Sprite()
    s.poly('wing', [(36, 28), (52, 6), (62, 4), (58, 16), (46, 36)])                          # far wing
    s.poly('dusk', [(30, 40), (48, 44), (50, 56), (36, 52)])                                  # tail
    s.oval('dusk', (14, 26, 40, 50))                                                          # body
    s.poly('wing', [(20, 30), (6, 8), (0, 6), (4, 22), (0, 36), (12, 46), (24, 44)])          # near wing
    s.oval('dusk', (8, 30, 22, 42))                                                           # head
    s.poly('gold', [(7, 34), (0, 38), (8, 40)])                                               # beak
    s.tube('gold', [(26, 48), (24, 56), (20, 60)], 1, 1)                                      # feet
    glow = eye(12, 33, DUSK) + stroke((26, 22), (48, 8), RAMPS['wing'][2])
    return s.render(glow, DUSK)

def duskwing_back():
    s = Sprite()
    s.poly('wing', [(32, 30), (60, 14), (64, 30), (56, 52), (36, 46)])                        # right wing
    s.poly('wing', [(32, 30), (4, 14), (0, 30), (8, 52), (28, 46)])                           # left wing
    s.oval('dusk', (24, 20, 40, 52))                                                          # body
    s.oval('dusk', (24, 8, 40, 22))                                                           # head
    s.tube('bloom', [(32, 34), (32, 46)], 2, 2)                                               # back stripe
    glow = stroke((32, 30), (6, 16), RAMPS['wing'][2]) + stroke((32, 30), (60, 16), RAMPS['wing'][2])
    return s.render(glow, DUSK)

def pebblet_front():  # #44: a stout grumpy rock, moss on its head, stubby arms, does not find tripping funny
    s = Sprite()
    s.oval('stone', (12, 14, 52, 60))                                                         # rock body
    s.tube('stone', [(14, 40), (4, 48), (8, 56)], 6, 5); s.tube('stone', [(50, 40), (60, 48), (56, 56)], 6, 5)  # arms
    s.oval('char', (16, 56, 30, 62)); s.oval('char', (36, 56, 50, 62))                        # feet
    s.oval('leaf', (22, 8, 46, 18))                                                           # moss on top
    glow = eye(22, 32, DEEP) + eye(38, 32, DEEP) + stroke((26, 44), (36, 44), DEEP)
    glow += stroke((30, 22), (36, 30), RAMPS['char'][0])                                      # crack
    return s.render(glow, DEEP)

def pebblet_back():
    s = Sprite()
    s.oval('stone', (8, 10, 56, 62))                                                          # rock back
    s.oval('char', (14, 52, 50, 62))                                                          # shadowed base
    s.oval('leaf', (18, 4, 46, 18))                                                           # moss
    glow = stroke((18, 28), (26, 20), RAMPS['stone'][2])
    return s.render(glow, DEEP)

def bouldrum_front():  # #45: a round drum of rock with gold ridges, curled up, a face in the middle
    s = Sprite()
    s.oval('stone', (6, 6, 58, 58))                                                           # the ball
    for y in (18, 30, 42): s.tube('gold', [(10, y + 6), (32, y - 2), (54, y + 6)], 2, 2)      # ridges, like drum hoops
    s.oval('char', (14, 54, 28, 64)); s.oval('char', (36, 54, 50, 64))                        # feet
    glow = eye(20, 30, NIGHT) + eye(36, 30, NIGHT) + stroke((26, 40), (34, 40), NIGHT)
    glow += stroke((12, 16), (24, 9), RAMPS['stone'][2])
    return s.render(glow, NIGHT)

def bouldrum_back():
    s = Sprite()
    s.oval('stone', (6, 6, 58, 58))                                                           # the ball
    for y in (18, 30, 42): s.tube('gold', [(10, y + 6), (32, y - 2), (54, y + 6)], 2, 2)      # ridges
    glow = stroke((32, 8), (32, 56), RAMPS['stone'][0])
    return s.render(glow, NIGHT)

def montarch_front():  # #46: a dome of grass that is really a sleeper, snoring under a tuft of leaves
    s = Sprite()
    s.oval('hide', (4, 22, 60, 62))                                                           # the dome
    s.oval('leaf', (12, 10, 52, 34))                                                          # grass on top
    glow = stroke((18, 40), (24, 42), MOSS) + stroke((40, 42), (46, 40), MOSS) + stroke((28, 50), (36, 50), MOSS)
    glow += [(50, 24, WHITE), (52, 20, WHITE), (54, 16, WHITE)]                              # snore bubbles
    return s.render(glow, MOSS)

def montarch_back():
    s = Sprite()
    s.oval('hide', (4, 22, 60, 62))                                                           # the dome
    s.oval('leaf', (12, 10, 52, 34))                                                          # grass
    s.oval('leaf', (20, 2, 44, 14))                                                           # a bush on the top
    glow = stroke((14, 46), (24, 40), RAMPS['hide'][2])
    return s.render(glow, MOSS)

def brawlit_front():  # #47: a trainee boxer, guard up, a fighting stance at a tree trunk
    s = Sprite()
    s.tube('coat', [(40, 26), (54, 16), (54, 6)], 5, 4)                                       # far arm
    s.oval('char', (48, 0, 62, 12))                                                           # far glove
    s.poly('coat', [(18, 24), (42, 22), (46, 44), (40, 54), (22, 54), (16, 42)])              # torso
    s.tube('char', [(20, 48), (32, 50), (44, 48)], 3, 3)                                      # belt
    s.tube('coat', [(26, 52), (22, 60), (16, 63)], 5, 4); s.tube('coat', [(38, 52), (44, 60), (50, 62)], 5, 4)  # legs
    s.oval('plume', (18, 6, 42, 26))                                                          # face
    s.poly('char', [(18, 10), (24, 0), (40, 2), (42, 10)])                                    # hair
    s.tube('coat', [(18, 30), (8, 22), (14, 10)], 6, 5)                                       # near arm, guard up
    s.oval('char', (6, 2, 20, 14))                                                            # near glove
    glow = eye(22, 14, NIGHT) + eye(33, 14, NIGHT) + stroke((26, 22), (33, 21), NIGHT)
    return s.render(glow, NIGHT)

def brawlit_back():
    s = Sprite()
    s.poly('coat', [(16, 22), (44, 20), (48, 46), (40, 58), (20, 58), (14, 44)])              # back
    s.oval('char', (18, 2, 42, 24))                                                           # hair
    s.oval('char', (2, 16, 16, 30)); s.oval('char', (44, 14, 58, 28))                         # gloves
    s.tube('char', [(20, 46), (32, 48), (44, 46)], 3, 3)                                      # belt
    s.tube('coat', [(26, 56), (22, 62), (18, 63)], 5, 4); s.tube('coat', [(38, 56), (44, 62), (48, 63)], 5, 4)  # legs
    glow = stroke((30, 30), (32, 44), RAMPS['coat'][2])
    return s.render(glow, NIGHT)

def grapplor_front():  # #48: a hulking wrestler, arms flung wide, a gold belt over the middle
    s = Sprite()
    s.oval('hide', (22, 4, 44, 24))                                                           # head
    s.poly('hide', [(14, 22), (50, 22), (54, 46), (42, 56), (20, 56), (10, 44)])              # body
    s.tube('hide', [(16, 30), (4, 36), (4, 50)], 8, 6); s.oval('char', (0, 46, 10, 58))       # near arm and fist
    s.tube('hide', [(48, 30), (60, 36), (60, 50)], 8, 6); s.oval('char', (54, 46, 64, 58))    # far arm and fist
    s.tube('hide', [(24, 54), (20, 62), (14, 63)], 6, 5); s.tube('hide', [(40, 54), (44, 62), (50, 63)], 6, 5)  # legs
    s.tube('gold', [(14, 46), (32, 50), (50, 46)], 2, 2)                                      # belt
    glow = eye(26, 12, MOSS) + eye(36, 12, MOSS) + stroke((28, 19), (36, 19), MOSS)
    return s.render(glow, MOSS)

def grapplor_back():
    s = Sprite()
    s.poly('hide', [(14, 20), (50, 20), (56, 46), (44, 58), (20, 58), (8, 44)])              # back
    s.oval('hide', (22, 4, 44, 22))                                                           # head
    s.oval('char', (2, 36, 14, 50)); s.oval('char', (50, 36, 62, 50))                        # fists
    s.tube('gold', [(14, 46), (32, 50), (50, 46)], 2, 2)                                      # belt
    s.tube('hide', [(24, 54), (20, 62), (14, 63)], 6, 5); s.tube('hide', [(40, 54), (44, 62), (50, 63)], 6, 5)  # legs
    glow = stroke((32, 30), (34, 50), RAMPS['hide'][2])
    return s.render(glow, MOSS)

def dozzle_front():  # #49: a round sleeper in a nightcap, heavy lids, ZZZ floating up
    s = Sprite()
    s.oval('mint', (10, 14, 54, 58))                                                          # body
    s.poly('sky', [(12, 22), (20, 4), (40, 0), (54, 18), (44, 24), (22, 26)])                 # nightcap
    s.oval('plume', (40, 0, 48, 8))                                                           # tassel
    s.oval('mint', (14, 54, 26, 63)); s.oval('mint', (38, 54, 50, 63))                        # feet
    glow = stroke((18, 36), (28, 38), INK) + stroke((36, 38), (46, 36), INK)                  # heavy lids
    glow += stroke((30, 46), (34, 46), INK)                                                   # small mouth
    glow += [(54, 8, WHITE), (57, 4, WHITE), (60, 0, WHITE)]                                  # snore marks
    return s.render(glow, INK)

def dozzle_back():
    s = Sprite()
    s.oval('mint', (8, 12, 56, 60))                                                           # body
    s.poly('sky', [(12, 22), (20, 4), (40, 0), (54, 18), (44, 24), (22, 26)])                 # nightcap
    glow = stroke((32, 34), (32, 56), RAMPS['mint'][0])
    return s.render(glow, INK)

def mesmerine_front():  # #50: a swaying serpent with a gold pendulum on a string, eyes growing heavy
    s = Sprite()
    s.tube('thorn', [(32, 58), (18, 44), (40, 30), (24, 14)], 10, 6)                          # body in an S
    s.oval('thorn', (14, 6, 38, 26))                                                          # head
    s.poly('plume', [(28, 6), (34, -2), (38, 8)])                                             # crest
    s.tube('gold', [(48, 36), (52, 48), (50, 52)], 1, 1)                                      # string
    s.oval('gold', (44, 50, 58, 64))                                                          # pendulum
    glow = eye(20, 14, INK) + eye(30, 14, INK) + stroke((18, 22), (28, 22), INK)
    glow += stroke((46, 56), (54, 58), RAMPS['gold'][1])
    return s.render(glow, INK)

def mesmerine_back():
    s = Sprite()
    s.tube('thorn', [(32, 62), (44, 44), (22, 30), (38, 14)], 10, 6)                          # body
    s.oval('thorn', (26, 2, 50, 22))                                                          # head
    s.poly('plume', [(34, 4), (40, -2), (46, 8)])                                             # crest
    s.oval('gold', (30, 48, 42, 60))                                                          # pendulum, seen from behind
    glow = stroke((38, 40), (30, 54), RAMPS['thorn'][2]) + stroke((22, 30), (14, 44), RAMPS['thorn'][2])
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
