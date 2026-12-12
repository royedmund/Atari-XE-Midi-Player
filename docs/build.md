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

## Next session

The V0.3 MicroSD disk target compiled and booted DOS XE on physical XEGS hardware. Use the separate build-disk directory and the [DOS XE boot disk setup](boot-disk.md) for controlled writable testing. The final local diagnostic diff has not been captured. Keep the V0.2 UF2 available for rollback.
