# Initial diagnostic build

Requires cc65 (Atari target), Raspberry Pi Pico SDK with Pico 2 support, Arm GCC, CMake and Ninja. Run from repository root in PowerShell. The V0.1 Pico firmware and Atari BASIC identification test passed on physical hardware. The Atari C/XEX build has not been confirmed.

Atari:
```powershell
cl65 -t atari -O -o MIDITEST.XEX atari/miditest.c atari/sio.s
```

Pico (set PICO_SDK_PATH to your existing SDK directory first):
```powershell
cmake -S firmware -B build -G Ninja -DPICO_BOARD=pico2
cmake --build build --target atari_sio_test
```

Copy build/atari_sio_test.uf2 to the Pico 2 in BOOTSEL mode. Transfer MIDITEST.XEX to an Atari DOS disk image and launch it. Initially test on an isolated SIO bus after verifying the hardware interface, then test with disk hardware. The diagnostic has no USB host and will not make sound. Expected result: SIO STATUS: $01, MIDI DEVICE V0.1, IDENTIFICATION PASSED. A timeout indicates the peripheral did not respond or the bus configuration is wrong. Scope /COMMAND, DATA OUT, and DATA IN to debug. Never wire push-pull UART TX directly to the shared DATA IN line.

For testing without DOS or cc65, use the [Atari BASIC listing](../atari/MIDITEST.BAS). The separate V0.2 target was also compiled and successfully tested for audible USB MIDI scale playback. See [USB MIDI scale test](usb-scale-test.md) for the build and BASIC commands.

## Combined storage and updater

V0.3 DOS XE boot and V0.3.2 to V0.3.3 Atari-controlled SD firmware update have passed on real hardware. See [firmware update procedure](firmware-update.md) for exact build flags, initial non-trial baseline, trial candidates, partition provisioning and SD packaging. Keep the working local builds and full-flash backup. The CMake ATARI_UPDATE_TBYB option defaults OFF; explicitly set ON for subsequent trial candidates. Combined V0.3.3 MIDI regression and initial V0.3.4 writable ATR SAVE/LOAD passed. The V0.3.4 build used ATARI_DISK_WRITE=ON and ATARI_UPDATE_TBYB=ON; see the exact commands and hash in the firmware update procedure. Cold-boot file persistence and explicit installed-version identification remain to be tested.
