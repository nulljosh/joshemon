// The cartridge player behind the Mac and iPhone apps, on mGBA's libmgba (MPL-2.0), set up the way gba/tools/gbarun.c does it.
// The sound queue asks for samples and frames run until there are enough, so sound and speed never drift apart.
#include <AudioToolbox/AudioToolbox.h>
#include <fcntl.h>
#include <pthread.h>
#include <stdatomic.h>
#include <string.h>
#include <mgba-util/vfs.h>
#include <mgba/core/core.h>
#include <mgba/core/config.h>
#include <mgba/core/blip_buf.h>
#include "player.h"

enum { RATE = 32768, CHUNK = 512, BUFFERS = 3 };

static struct mCore *core;
static color_t drawing[SCREEN_W * SCREEN_H], shown[SCREEN_W * SCREEN_H]; // the core draws in one, the window reads the other
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static atomic_uint keys;
static AudioQueueRef queue;

static void run_frame(void) {
  core->setKeys(core, atomic_load(&keys));
  core->runFrame(core);
  pthread_mutex_lock(&lock);
  memcpy(shown, drawing, sizeof shown);
  pthread_mutex_unlock(&lock);
}

static void fill(void *user, AudioQueueRef q, AudioQueueBufferRef b) {
  short *out = b->mAudioData; int got = 0;
  for (;;) {
    int n = blip_read_samples(core->getAudioChannel(core, 0), out + got * 2, CHUNK - got, 1);
    blip_read_samples(core->getAudioChannel(core, 1), out + got * 2 + 1, CHUNK - got, 1);
    got += n;
    if (got >= CHUNK) break;
    run_frame();
  }
  b->mAudioDataByteSize = CHUNK * 4;
  AudioQueueEnqueueBuffer(q, b, 0, NULL);
}

int player_start(const char *rom, const char *save) {
  core = mCoreFind(rom);
  if (!core || !core->init(core)) return 0;
  mCoreInitConfig(core, NULL);
  core->setVideoBuffer(core, drawing, SCREEN_W);
  if (!mCoreLoadFile(core, rom)) return 0;
  struct VFile *sav = VFileOpen(save, O_CREAT | O_RDWR);
  if (!sav || !core->loadSave(core, sav)) return 0; // no game at all beats one that cannot save
  core->reset(core);
  core->setAudioBufferSize(core, 2048);
  for (int c = 0; c < 2; c++) blip_set_rates(core->getAudioChannel(core, c), core->frequency(core), RATE);

  AudioStreamBasicDescription f = {
    .mSampleRate = RATE, .mFormatID = kAudioFormatLinearPCM,
    .mFormatFlags = kAudioFormatFlagIsSignedInteger | kAudioFormatFlagIsPacked,
    .mBytesPerPacket = 4, .mFramesPerPacket = 1, .mBytesPerFrame = 4, .mChannelsPerFrame = 2, .mBitsPerChannel = 16,
  };
  if (AudioQueueNewOutput(&f, fill, NULL, NULL, NULL, 0, &queue)) return 0;
  for (int i = 0; i < BUFFERS; i++) {
    AudioQueueBufferRef b;
    if (AudioQueueAllocateBuffer(queue, CHUNK * 4, &b)) return 0;
    fill(NULL, queue, b);
  }
  return AudioQueueStart(queue, NULL) == 0;
}

void player_run(int on) {
  if (!queue) return;
  if (on) AudioQueueStart(queue, NULL);
  else AudioQueuePause(queue);
}

void player_keys(unsigned mask) { atomic_store(&keys, mask); }

void player_frame(unsigned char *rgbx) {
  pthread_mutex_lock(&lock);
  memcpy(rgbx, shown, sizeof shown);
  pthread_mutex_unlock(&lock);
}
