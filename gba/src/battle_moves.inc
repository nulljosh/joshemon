// ---------- moves with rules of their own, after Gen 3 (pret/pokeruby src/battle_script_commands.c)
// Per-side state lives in B.fx: protect, focus, seeds and the like belong to the creature out and clear when it
// leaves (new_side); MIST, REFLECT, LIGHT SCREEN and SAFEGUARD belong to the side and run out after 5 turns.
enum { MV_MIST = 54, MV_SURF = 57, MV_LEECH_SEED = 73, MV_STUN_SPORE = 78, MV_EARTHQUAKE = 89, MV_TELEPORT = 100, MV_LIGHT_SCREEN = 113,
  MV_HAZE = 114, MV_REFLECT = 115, MV_FOCUS_ENERGY = 116, MV_MIRROR_MOVE = 119, MV_SWIFT = 129, MV_REST = 156,
  MV_STRUGGLE = 165, MV_SPIDER_WEB = 169, MV_PROTECT = 182, MV_BELLY_DRUM = 187, MV_FORESIGHT = 193, MV_DETECT = 197,
  MV_ENDURE = 203, MV_MEAN_LOOK = 212, MV_HEAL_BELL = 215, MV_SAFEGUARD = 219, MV_MAGNITUDE = 222, MV_PSYCH_UP = 244,
  MV_SHADOW_BALL = 247, MV_NATURE_POWER = 267, MV_REFRESH = 287, MV_MUD_SPORT = 300, MV_AROMATHERAPY = 312,
  MV_ODOR_SLEUTH = 316, MV_BLOCK = 335, MV_WATER_SPORT = 346, MV_FLAIL = 175, MV_REVERSAL = 179,
  MV_SANDSTORM = 201, MV_RAIN_DANCE = 240, MV_SUNNY_DAY = 241, MV_HAIL = 258, MV_TORMENT = 259, MV_TAUNT = 269, MV_DISABLE = 50,
  MV_ENCORE = 227, MV_PERISH_SONG = 195, MV_SPIKES = 191, MV_BIDE = 117, MV_ATTRACT = 213 };
static u8 weather, wturns; // 0 none, 1 rain, 2 sun, 3 sand, 4 hail; wturns 0 means it never ends (DUNE ROAD)
static const char *const WX_UP[] = { "", "It started to rain!", "The sunlight got bright!", "A sandstorm brewed!", "It started to hail!" };
static const char *const WX_ON[] = { "", "Rain continues to fall.", "The sunlight is strong.", "The sandstorm rages.", "Hail continues to fall." };
static const char *const WX_END[] = { "", "The rain stopped.", "The sunlight faded.", "The sandstorm subsided.", "The hail stopped." };

static int fixed_damage(int id, const Mon *a, const Mon *d) { // the no-power moves that still hurt
  if (id == 12 || id == 32 || id == 90 || id == 329) return d->hp; // GUILLOTINE, HORN DRILL, FISSURE, SHEER COLD
  if (id == 68) return B.fx[a == B.m[ME] ? ME : FOE].took * 2; // COUNTER: twice the physical damage taken this turn
  if (id == 149) { int v = a->level * (ri(11) * 10 + 50) / 100; return v < 1 ? 1 : v; } // PSYWAVE
  if (id == 283) return d->hp > a->hp ? d->hp - a->hp : 0; // ENDEAVOR
  switch (id) { case 49: return 20; case 82: return 40; case 69: case 101: return a->level; case 162: return d->hp / 2 > 1 ? d->hp / 2 : 1; }
  return 0;
}
// MAGNITUDE rolls its power, FLAIL and REVERSAL grow as HP falls (sFlailHpScaleToPowerTable)
static int var_power(int id, const Mon *a) {
  if (id == MV_MAGNITUDE) {
    static const u8 P[] = { 10, 30, 50, 70, 90, 110, 150 }, C[] = { 5, 15, 35, 65, 85, 95, 100 };
    int r = ri(100), k = 0; while (r >= C[k]) k++;
    blen = 0; cat("MAGNITUDE "); cat_num(k + 4); cat("!"); bsay(buf); return P[k];
  }
  if (id == MV_FLAIL || id == MV_REVERSAL) { int n = 48 * a->hp / a->stats[0]; return n <= 1 ? 200 : n <= 4 ? 150 : n <= 9 ? 100 : n <= 16 ? 80 : n <= 32 ? 40 : 20; }
  return 0;
}
static int use_move(int side, Slot *mv);
static int call_move(int side, int id) { static Slot s; s.id = id; s.pp = 99; return use_move(side, &s); } // MIRROR MOVE, NATURE POWER
// PROTECT, DETECT, ENDURE: each success in a row halves the next one's odds, and moving last always fails
static int guard_ok(int side) {
  int n = B.fx[side].protn; if (n > 3) n = 3;
  int ok = !B.fx[side ^ 1].acted && (n == 0 || ri(1 << n) == 0);
  B.fx[side].protn = ok ? B.fx[side].protn + 1 : 0;
  return ok;
}
static void side_note(int side, const char *what) { blen = 0; label(side); cat(what); bsay(buf); }
// SPIKES (pokeruby: one layer): a creature that comes in on that side loses an eighth of its HP unless it flies or levitates
static int hazard(int side) {
  Mon *m = B.m[side];
  if (!B.fx[side].spikes || !m->hp || has_type(m, TYPE_FLYING) || abil(side) == AB_LEVITATE) return R_NONE;
  int dmg = m->stats[0] / 8; if (dmg < 1) dmg = 1;
  hit(side, dmg); bsayf(side, " is hurt by SPIKES!");
  return m->hp ? R_NONE : faint(side);
}
// why side can't choose move id this turn (TAUNT, TORMENT), or 0 when it can
static const char *blocked_by(int side, int id) {
  Fx *f = &B.fx[side];
  if (f->bide) return 0; // a BIDE in progress is locked in
  return f->taunt && taunt_blocks(id) ? "taunt" : f->torment && torment_blocks(id, f->last) ? "torment" : f->disable && id == f->disabled ? "disable" : f->encore && id != f->encored && id != MV_STRUGGLE ? "encore" : 0;
}
// returns -1 when the move isn't one of these, else the battle result
static int special_move(int side, int id) {
  Mon *a = B.m[side], *d = B.m[side ^ 1]; int o = side ^ 1; Fx *f = &B.fx[side], *g = &B.fx[o];
  switch (id) {
  case MV_PROTECT: case MV_DETECT: if (!guard_ok(side)) break; f->protect = 1; bsayf(side, " protected itself!"); return R_NONE;
  case MV_ENDURE: if (!guard_ok(side)) break; f->endure = 1; bsayf(side, " braced itself!"); return R_NONE;
  case MV_FOCUS_ENERGY: if (f->focus) break; f->focus = 1; bsayf(side, " is getting pumped!"); return R_NONE;
  case MV_REST:
    if (a->hp >= a->stats[0]) { bsayf(side, "'s HP is full!"); return R_NONE; }
    if (abil(side) == AB_INSOMNIA) break;
    a->status = ST_SLP; a->sleep = 3; B.tox[side] = 0; a->hp = a->stats[0]; drain(side); hud(side);
    bsayf(side, " slept and became healthy!"); return R_NONE;
  case MV_TELEPORT: if (B.tr || story_battle || f->trap) break; bsayf(side, " fled from battle!"); return R_RAN;
  case MV_HAZE: for (int s = 0; s < 2; s++) for (int i = 0; i < 8; i++) B.st[s][i] = 6; bsay("All STAT changes were eliminated!"); return R_NONE;
  case MV_BELLY_DRUM:
    if (a->hp <= a->stats[0] / 2 || B.st[side][1] >= 12) break;
    hit(side, a->stats[0] / 2); B.st[side][1] = 12; bsayf(side, " cut its own HP and maximized ATTACK!"); return R_NONE;
  case MV_PSYCH_UP: for (int i = 0; i < 8; i++) B.st[side][i] = B.st[o][i]; blen = 0; label(side); cat(" copied "); label(o); cat("'s stat changes!"); bsay(buf); return R_NONE;
  case MV_MIST: if (f->mist) break; f->mist = 5; side_note(side, " became shrouded in MIST!"); return R_NONE;
  case MV_REFLECT: if (f->refl) break; f->refl = 5; bsay("REFLECT raised DEFENSE!"); return R_NONE;
  case MV_LIGHT_SCREEN: if (f->light) break; f->light = 5; bsay("LIGHT SCREEN raised SP. DEF!"); return R_NONE;
  case MV_SAFEGUARD: if (f->safe) break; f->safe = 5; side_note(side, " is covered by a veil!"); return R_NONE;
  case MV_LEECH_SEED:
    if (g->seed || has_type(d, TYPE_GRASS)) { bsayf(o, " evaded the attack!"); return R_NONE; }
    g->seed = 1; bsayf(o, " was seeded!"); return R_NONE;
  case MV_FORESIGHT: case MV_ODOR_SLEUTH: g->fore = 1; blen = 0; label(side); cat(" identified "); label(o); cat("!"); bsay(buf); return R_NONE;
  case MV_TAUNT: if (g->taunt) break; g->taunt = 2; bsayf(o, " fell for the TAUNT!"); return R_NONE; // pokeruby: 2 end-of-turns, silent when it ends
  case MV_DISABLE: { // the foe's last move can't be picked for 4 turns; nothing to disable before it has moved
    int m = g->last; if (g->disable || !m || m == MV_STRUGGLE) break;
    g->disable = 4; g->disabled = m; blen = 0; label(o); cat("'s "); cat(MOVES[m].name); cat(" was disabled!"); bsay(buf); return R_NONE; }
  case MV_ENCORE: { // the foe must repeat its last move for 3 turns; it fails unless the foe still has that move with PP
    int m = g->last, k = 0; if (g->encore || !m || m == MV_STRUGGLE) break;
    while (k < 4 && !(d->moves[k].id == m && d->moves[k].pp)) k++;
    if (k == 4) break;
    g->encore = 3; g->encored = m; bsayf(o, " got an ENCORE!"); return R_NONE; } // ponytail: fixed 3 turns for now
  case MV_PERISH_SONG: // everyone out hears it and faints when the count runs out, 3 turns on; it fails when all of them already have it
    if ((!B.m[ME]->hp || f->perish) && (!B.m[FOE]->hp || g->perish)) break;
    for (int s = 0; s < 2; s++) if (B.m[s]->hp && !B.fx[s].perish) B.fx[s].perish = 3;
    bsay("All those who hear the song will faint in 3 turns!"); return R_NONE;
  case MV_ATTRACT: if (g->attract) break; g->attract = 1; bsayf(o, " fell in love!"); return R_NONE; // ponytail: no genders yet, so it always lands; lasts until it switches out
  case MV_TORMENT: if (g->torment) break; g->torment = 1; bsayf(o, " was subjected to TORMENT!"); return R_NONE; // lasts until it switches out
  case MV_SPIKES: if (g->spikes) break; g->spikes = 1; side_note(o, " had SPIKES scattered around its feet!"); return R_NONE;
  case MV_BIDE: // stores energy for two turns, then strikes back with twice the damage taken during them
    if (!f->bide) { f->bide = 2; f->hurt = 0; bsayf(side, " is storing energy!"); return R_NONE; }
    if (--f->bide) { bsayf(side, " is storing energy!"); return R_NONE; }
    if (!f->hurt || !d->hp) break;
    { int dmg = 2 * f->hurt; f->hurt = 0; if (dmg > d->hp) dmg = d->hp;
      bsayf(side, " unleashed its energy!"); hit(o, dmg); return d->hp ? R_NONE : faint(o); }
  case MV_MEAN_LOOK: case MV_SPIDER_WEB: case MV_BLOCK: if (g->trap) break; g->trap = 1; bsayf(o, " can't escape now!"); return R_NONE;
  case MV_MUD_SPORT: case MV_WATER_SPORT: f->sport |= id == MV_MUD_SPORT ? 1 : 2; bsay(id == MV_MUD_SPORT ? "ELECTRIC's power was weakened!" : "FIRE's power was weakened!"); return R_NONE;
  case MV_HEAL_BELL: case MV_AROMATHERAPY: {
    bsay(id == MV_HEAL_BELL ? "A bell chimed!" : "A soothing aroma wafted through the area!");
    Mon *team = side == ME ? S.party : B.tr ? B.tparty : &B.foe; int n = side == ME ? S.nparty : B.tr ? B.tr->nparty : 1;
    for (int i = 0; i < n; i++) team[i].status = team[i].sleep = 0;
    B.tox[side] = 0; hud(side); return R_NONE; }
  case MV_REFRESH:
    if (!(a->status == ST_PSN || a->status == ST_TOX || a->status == ST_PAR || a->status == ST_BRN)) break;
    a->status = 0; hud(side); bsayf(side, "'s status returned to normal!"); return R_NONE;
  case MV_MIRROR_MOVE: { int m = g->last; if (!m || m == MV_MIRROR_MOVE || MOVES[m].tgt) break; return call_move(side, m); }
  case MV_NATURE_POWER: { // sNaturePowerMoves: what the place turns it into
    int m = B.scene == SCENE_WATER ? MV_SURF : B.scene == SCENE_CAVE ? MV_SHADOW_BALL : B.scene == SCENE_INDOOR ? MV_SWIFT : mi->border == 'a' ? MV_EARTHQUAKE : mi->border == 'F' ? MV_SWIFT : MV_STUN_SPORE;
    blen = 0; cat("NATURE POWER turned into "); cat(MOVES[m].name); cat("!"); bsay(buf); return call_move(side, m); }
  case MV_RAIN_DANCE: case MV_SUNNY_DAY: case MV_SANDSTORM: case MV_HAIL: {
    int w = id == MV_RAIN_DANCE ? 1 : id == MV_SUNNY_DAY ? 2 : id == MV_SANDSTORM ? 3 : 4;
    if (weather == w) break;
    weather = w; wturns = 5; bsay(WX_UP[w]); return R_NONE; }
  default: return -1;
  }
  bsay("But it failed!"); return R_NONE;
}
// end of turn: LEECH SEED drains, the 5-turn side effects run out, this turn's guards drop
static int moves_end_of_turn(void) {
  if (weather && wturns && !--wturns) { bsay(WX_END[weather]); weather = 0; }
  else if (weather) { // ponytail: no weather abilities (SAND VEIL, SWIFT SWIM, RAIN DISH...), THUNDER, SOLARBEAM or WEATHER BALL tie-ins yet
    bsay(WX_ON[weather]);
    for (int s = 0; s < 2 && weather > 2; s++) {
      Mon *m = B.m[s];
      if (!m->hp || (weather == 3 ? has_type(m, TYPE_ROCK) || has_type(m, TYPE_GROUND) || has_type(m, TYPE_STEEL) : has_type(m, TYPE_ICE))) continue;
      int dmg = m->stats[0] / 16; if (dmg < 1) dmg = 1; if (dmg > m->hp) dmg = m->hp;
      hit(s, dmg); bsayf(s, weather == 3 ? " is buffeted by the sandstorm!" : " is pelted by HAIL!");
      if (!m->hp) { int r = faint(s); if (r) return r; }
    }
  }
  for (int s = 0; s < 2; s++) { // ponytail: only the player's side holds items; foes never do
    Mon *m = B.m[s]; if (!m->hp || m->hp >= m->stats[0] || m->held != ITEM_LEFTOVERS + 1) continue;
    int n = m->stats[0] / 16; if (n < 1) n = 1; if (n > m->stats[0] - m->hp) n = m->stats[0] - m->hp;
    m->hp += n; drain(s); hud(s); bsayf(s, " restored a little HP using its LEFTOVERS!");
  }
  for (int s = 0; s < 2; s++) {
    Fx *f = &B.fx[s]; f->protect = f->endure = f->acted = 0; f->took = 0; if (f->taunt) f->taunt--; if (f->encore) f->encore--;
    if (f->disable && !--f->disable) { blen = 0; label(s); cat("'s "); cat(MOVES[f->disabled].name); cat(" is no longer disabled!"); bsay(buf); }
    static const char *const OFF[] = { "'s MIST wore off!", "'s REFLECT wore off!", "'s LIGHT SCREEN wore off!", "'s SAFEGUARD wore off!" };
    u8 *t[4] = { &f->mist, &f->refl, &f->light, &f->safe };
    for (int k = 0; k < 4; k++) if (*t[k] && !--*t[k]) side_note(s, OFF[k]);
    Mon *m = B.m[s], *o = B.m[s ^ 1];
    if (f->perish && m->hp) { // PERISH SONG: the count falls each turn, and at 0 the creature faints
      blen = 0; label(s); cat("'s perish count fell to "); cat_num(--f->perish); cat("!"); bsay(buf);
      if (!f->perish) hit(s, m->hp);
      if (!m->hp) { int r = faint(s); if (r) return r; }
    }
    if (f->seed && m->hp && o->hp) {
      int dmg = m->stats[0] / 8; if (dmg < 1) dmg = 1; if (dmg > m->hp) dmg = m->hp;
      hit(s, dmg); o->hp = o->hp + dmg > o->stats[0] ? o->stats[0] : o->hp + dmg; drain(s ^ 1);
      bsayf(s, "'s health is sapped by LEECH SEED!");
      if (!m->hp) { int r = faint(s); if (r) return r; }
    }
  }
  return R_NONE;
}
