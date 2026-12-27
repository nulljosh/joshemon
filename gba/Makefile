# Joshemon cartridge: make -> build/joshemon.gba. Needs arm-none-eabi-gcc (brew) and a host cc.
# The painter (tools/paint.c) draws every map and person from data/world.c into build/maps.c first.
CC = arm-none-eabi-gcc
OBJCOPY = arm-none-eabi-objcopy
CFLAGS = -mcpu=arm7tdmi -mthumb -mthumb-interwork -O2 -Wall -ffreestanding -fno-builtin -nostdlib -fno-strict-aliasing
LDFLAGS = -mcpu=arm7tdmi -nostdlib -T gba.ld -Wl,--gc-sections -Wl,--no-warn-rwx-segments
MGBA = /opt/homebrew/Cellar/mgba/0.10.5_2
OBJ = $(patsubst src/%.c,build/%.o,$(wildcard src/*.c)) build/maps.o build/world.o build/dex.o build/art.o build/crt0.o

build/joshemon.gba: build/joshemon.elf
	$(OBJCOPY) -O binary $< $@
	python3 tools/gbafix.py $@

build/joshemon.elf: $(OBJ)
	$(CC) $(LDFLAGS) -o $@ $^ -lgcc

build/%.o: src/%.c $(wildcard src/*.inc) src/gba.h src/rules.h $(wildcard data/*.h) build/maps.h build/samples.c
	$(CC) $(CFLAGS) -c $< -o $@

build/%.o: data/%.c $(wildcard data/*.h) $(wildcard data/parts/*.inc) build/songs.inc
	$(CC) $(CFLAGS) -c $< -o $@

# the baked creature, scene and title art is kept gzipped (data/art.c.gz) and unpacked here; tools/legend.py edits it in place
build/art.c: data/art.c.gz
	@mkdir -p build
	gunzip -c $< > $@

build/art.o: build/art.c $(wildcard data/*.h)
	$(CC) $(CFLAGS) -I data -c $< -o $@

build/songs.inc: $(wildcard music/songs*.py) tools/compose.py
	python3 tools/compose.py

build/maps.o: build/maps.c build/maps.h
	$(CC) $(CFLAGS) -I data -c $< -o $@

build/maps.c build/maps.h: build/paint
	build/paint build

build/paint: tools/paint.c $(wildcard tools/parts/*.inc) data/world.c $(wildcard data/parts/*.inc) data/world.h build/songs.inc
	@mkdir -p build
	cc -O2 -I data tools/paint.c data/world.c -o $@ -lm

build/samples.c: tools/samples.py
	@mkdir -p build
	python3 tools/samples.py > $@

build/crt0.o: crt0.s
	$(CC) -mcpu=arm7tdmi -c $< -o $@

build/rules_test: tools/rules_test.c src/rules.c data/dex.c $(wildcard data/parts/*.inc) data/dex.h
	@mkdir -p build
	cc -I data tools/rules_test.c src/rules.c data/dex.c -o $@

build/warps_test: tools/warps_test.c data/world.c $(wildcard data/parts/*.inc) data/world.h build/songs.inc
	@mkdir -p build
	cc -I data tools/warps_test.c data/world.c -o $@

# the battle, menu and field code (main.c and every .inc) compiled with the host cc, so test fails when it doesn't build; never linked or run
build/main_host.o: src/main.c $(wildcard src/*.inc) src/gba.h src/rules.h $(wildcard data/*.h) build/maps.h build/samples.c
	cc -ffreestanding -fno-builtin -I data -c src/main.c -o $@

test: build/rules_test build/warps_test build/main_host.o
	build/rules_test
	build/warps_test

build/gbarun: tools/gbarun.c
	clang -O2 -I$(MGBA)/include -L$(MGBA)/lib -lmgba -Wl,-rpath,$(MGBA)/lib $< -o $@

# mGBA's source and the settings both apps build its core with: only the core, as a static library, with nothing from brew
MGBA_CORE = -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
	-DLIBMGBA_ONLY=ON -DBUILD_STATIC=ON -DBUILD_SHARED=OFF -DUSE_FFMPEG=OFF -DUSE_ZLIB=OFF -DUSE_MINIZIP=OFF -DUSE_LIBZIP=OFF \
	-DUSE_LZMA=OFF -DUSE_PNG=OFF -DUSE_SQLITE3=OFF -DUSE_ELF=OFF -DUSE_EDITLINE=OFF -DUSE_EPOXY=OFF -DUSE_DISCORD_RPC=OFF

build/mgba-src:
	@mkdir -p build
	git clone --depth 1 -b 0.10.5 https://github.com/mgba-emu/mgba.git $@

# make mac -> build/Joshemon.app: the SwiftUI shell in ../mac with mGBA's core and the cartridge inside, for any Apple silicon Mac on macOS 12 or later.
# Needs Xcode's command line tools, cmake and the network the first time
MAC = arm64-apple-macos12.0
MAC_MGBA = build/mgba-mac
mac: build/Joshemon.app

# brew's Lua and the Mac's OpenGL would be found here and need linking; the game uses neither
$(MAC_MGBA)/libmgba.a: | build/mgba-src
	cmake -S build/mgba-src -B $(MAC_MGBA) -DCMAKE_OSX_DEPLOYMENT_TARGET=12.0 $(MGBA_CORE) \
		-DENABLE_SCRIPTING=OFF -DBUILD_GL=OFF -DBUILD_GLES2=OFF -DBUILD_GLES3=OFF
	cmake --build $(MAC_MGBA)

build/Joshemon.app: build/joshemon.gba $(MAC_MGBA)/libmgba.a $(wildcard ../mac/*) ../brand/icon-1024.png
	rm -rf $@
	mkdir -p $@/Contents/MacOS $@/Contents/Resources
	clang -target $(MAC) -O2 -Wall -Ibuild/mgba-src/include -I$(MAC_MGBA)/include -c ../mac/player.c -o build/mac_player.o
	swiftc -target $(MAC) -O -parse-as-library -import-objc-header ../mac/player.h ../mac/Game.swift ../mac/JoshemonApp.swift build/mac_player.o -L$(MAC_MGBA) -lmgba -framework AudioToolbox -framework Foundation -o $@/Contents/MacOS/Joshemon
	cp ../mac/Info.plist $@/Contents/Info.plist
	cp build/joshemon.gba $@/Contents/Resources/joshemon.gba
	cp build/mgba-src/LICENSE $@/Contents/Resources/mGBA-LICENSE.txt
	sips -s format icns ../brand/icon-1024.png --out $@/Contents/Resources/Joshemon.icns

# make mac-zip -> build/Joshemon-mac.zip: the Mac app as one file, to attach to a GitHub release
mac-zip: build/Joshemon-mac.zip

build/Joshemon-mac.zip: build/Joshemon.app
	rm -f $@
	ditto -c -k --keepParent $< $@

# make ios -> build/ios/Joshemon.app for the iPhone simulator on an Apple silicon Mac: the touch pad app in ../ios, with mGBA's core built from source and linked in.
# Needs Xcode, cmake and the network the first time
IOS_SDK = iphonesimulator
IOS = arm64-apple-ios15.0-simulator
IOS_MGBA = build/mgba-ios
IOS_APP = build/ios/Joshemon.app
IOS_ICON = build/ios-icon.xcassets
ios: $(IOS_APP)

# make iphone -> build/iphone/Joshemon.app: the same app built for a real iPhone. It is not signed, so a phone will not open it until it is
iphone:
	$(MAKE) ios IOS_SDK=iphoneos IOS=arm64-apple-ios15.0 IOS_MGBA=build/mgba-iphone IOS_APP=build/iphone/Joshemon.app

$(IOS_MGBA)/libmgba.a: | build/mgba-src
	cmake -S build/mgba-src -B $(IOS_MGBA) -DCMAKE_SYSTEM_NAME=iOS -DCMAKE_OSX_SYSROOT=$(IOS_SDK) -DCMAKE_OSX_DEPLOYMENT_TARGET=15.0 $(MGBA_CORE)
	cmake --build $(IOS_MGBA)

$(IOS_APP): build/joshemon.gba $(IOS_MGBA)/libmgba.a $(wildcard ../ios/*) ../mac/Game.swift ../mac/player.c ../mac/player.h $(IOS_ICON)/AppIcon.appiconset/icon.png
	rm -rf $@
	mkdir -p $@
	xcrun -sdk $(IOS_SDK) clang -target $(IOS) -O2 -Wall -Ibuild/mgba-src/include -I$(IOS_MGBA)/include -c ../mac/player.c -o build/$(IOS_SDK)_player.o
	xcrun -sdk $(IOS_SDK) swiftc -target $(IOS) -O -parse-as-library -import-objc-header ../mac/player.h ../mac/Game.swift ../ios/JoshemonApp.swift build/$(IOS_SDK)_player.o -L$(IOS_MGBA) -lmgba -framework AudioToolbox -framework Foundation -o $@/Joshemon
	cp ../ios/Info.plist $@/Info.plist
	cp ../ios/PrivacyInfo.xcprivacy $@/PrivacyInfo.xcprivacy
	cp build/joshemon.gba $@/joshemon.gba
	cp build/mgba-src/LICENSE $@/mGBA-LICENSE.txt
	xcrun actool $(abspath $(IOS_ICON)) --compile $(abspath $@) --platform $(IOS_SDK) --minimum-deployment-target 15.0 \
		--target-device iphone --app-icon AppIcon --output-partial-info-plist $(abspath build/ios-icon.plist)

# the App Store takes the icon only from an asset catalog, and only with no see-through corners
$(IOS_ICON)/AppIcon.appiconset/icon.png: ../brand/icon-1024.png ../ios/AppIcon.json tools/flaticon.py
	mkdir -p $(@D)
	cp ../ios/AppIcon.json $(@D)/Contents.json
	python3 tools/flaticon.py $< $@

# QA builds: -DQA_FIELD (every badge but the newest, BIKE, rod; START+L+R+B starts at LUMEN ISLE) and -DQA_EVO
build/qa_field.gba: $(OBJ) src/main.c
	$(CC) $(CFLAGS) -DQA_FIELD -I build -c src/main.c -o build/qa_field.o
	$(CC) $(LDFLAGS) -o build/qa_field.elf build/qa_field.o $(filter-out build/main.o,$(OBJ)) -lgcc
	$(OBJCOPY) -O binary build/qa_field.elf $@
	python3 tools/gbafix.py $@

build/qa_juke.gba: $(OBJ) src/main.c
	$(CC) $(CFLAGS) -DQA_JUKE -I build -c src/main.c -o build/qa_juke.o
	$(CC) $(LDFLAGS) -o build/qa_juke.elf build/qa_juke.o $(filter-out build/main.o,$(OBJ)) -lgcc
	$(OBJCOPY) -O binary build/qa_juke.elf $@

# -DQA_REAL on top: six creatures at 54 to 56 in the LEAGUE lobby, real damage and PP, to check the league is fair
build/qa_real.gba: $(OBJ) src/main.c
	$(CC) $(CFLAGS) -DQA_FIELD -DQA_REAL -I build -c src/main.c -o build/qa_real.o
	$(CC) $(LDFLAGS) -o build/qa_real.elf build/qa_real.o $(filter-out build/main.o,$(OBJ)) -lgcc
	$(OBJCOPY) -O binary build/qa_real.elf $@

# -DQA_DIPLOMA on top: a CHAMPION with all 105 caught, to see PROF. CEDAR's DIPLOMA
# -DQA_FX: at the first battle, every type's move animation plays in turn (TYPE order), for a recording
build/qa_fx.gba: $(OBJ) src/main.c
	$(CC) $(CFLAGS) -DQA_FIELD -DQA_FX -I build -c src/main.c -o build/qa_fx.o
	$(CC) $(LDFLAGS) -o build/qa_fx.elf build/qa_fx.o $(filter-out build/main.o,$(OBJ)) -lgcc
	$(OBJCOPY) -O binary build/qa_fx.elf $@
	python3 tools/gbafix.py $@

# -DQA_FIELD -DQA_WILD=N: every wild creature is species N; START+L+R+SELECT starts on ROUTE 2. MOVES=182,156,73,222 gives the lead those four (make build/qa_wild.gba WILD=12), to see an ability fire
WILD ?= 12
build/qa_wild.gba: $(OBJ) src/main.c FORCE
	$(CC) $(CFLAGS) -DQA_FIELD -DQA_WILD=$(WILD) $(if $(MOVES),-DQA_MOVES=$(MOVES)) -I build -c src/main.c -o build/qa_wild.o
	$(CC) $(LDFLAGS) -o build/qa_wild.elf build/qa_wild.o $(filter-out build/main.o,$(OBJ)) -lgcc
	$(OBJCOPY) -O binary build/qa_wild.elf $@
	python3 tools/gbafix.py $@

build/qa_dip.gba: $(OBJ) src/main.c
	$(CC) $(CFLAGS) -DQA_FIELD -DQA_DIPLOMA -I build -c src/main.c -o build/qa_dip.o
	$(CC) $(LDFLAGS) -o build/qa_dip.elf build/qa_dip.o $(filter-out build/main.o,$(OBJ)) -lgcc
	$(OBJCOPY) -O binary build/qa_dip.elf $@
qa: build/joshemon.gba build/qa_field.gba build/gbarun

clean:
	rm -f build/*.o build/*.elf build/*.gba build/maps.c build/maps.h build/paint build/rules_test build/warps_test
	rm -rf build/Joshemon.app build/Joshemon-mac.zip build/ios build/iphone build/ios-icon.xcassets build/ios-icon.plist

.PHONY: mac mac-zip ios iphone
FORCE:
