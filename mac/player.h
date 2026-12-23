// The cartridge player behind the Mac and iPhone apps: libmgba runs the ROM, the sound queue sets the pace.
#define SCREEN_W 240
#define SCREEN_H 160

int player_start(const char *rom, const char *save); // 1 when the game is running; save is made if it is not there
void player_run(int on);                             // 0 pauses the game and its sound, 1 carries on
void player_keys(unsigned mask);                     // the GBA key bits: A B SELECT START RIGHT LEFT UP DOWN R L
void player_frame(unsigned char *rgbx);              // copies out the last whole frame, SCREEN_W * SCREEN_H * 4 bytes
