# D1 boot disk — experimental storage milestone

V0.1 and V0.2 remain the verified baseline. The new optional atari_sio_disk target combines their MIDI functionality with a single 720 x 128 byte ATR disk on SPI MicroSD. It identifies as MIDI 0.3, capability 3. General-purpose MIDI commands are not part of this storage preview. No hardware test or compile has yet been performed for the new target.

## Hardware

3V3 -> Pico physical 36, CS -> GP17 (22), MOSI -> GP19 (25), CLK -> GP18 (24), MISO -> GP16 (21), GND -> physical 23. Keep wires short. Use 3.3 V only, check rail during SD activity, and add 100 nF plus 10–47 uF local decoupling if necessary. Keep UART0 and the existing SIO circuit unchanged.

## Prepare the disk

Use a spare FAT32 MicroSD card and a known-good single-density Atari DOS 2.0S boot image (720 sectors, 92176 bytes total). A directory with this image is https://apps.irata.online/Atari_8-bit/DOS/ . Use a copy of your own DOS image or obtain one from that archive; DOS binaries are not redistributed in this repo. Rename the working copy BOOT.ATR and place in SD root. Never use your only copy. The helper tools/prepare_boot.py can insert our source listing as MIDITEST.LST into a standard DOS 2.0S image, preserving the original template.

## Build (PowerShell from repository root)

```powershell
git pull
git clone https://github.com/elehobica/pico_fatfs.git ..\pico_fatfs
cmake -S firmware -B build -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="$((Resolve-Path ..\pico_fatfs).Path)" -DATARI_DISK_WRITE=OFF
cmake --build build --target atari_sio_disk
```

First test read-only. Flash build/atari_sio_disk.uf2 using BOOTSEL. Power Pico first, allow several seconds for SD mount, then cold boot Atari without holding OPTION. Do not connect another D1. The LED is the existing power/execution indicator, not proof of SD mount. On BASIC READY type DOS to verify that DOS actually loaded (then return to BASIC via menu B). For a prepared image use ENTER "D:MIDITEST.LST". Page six must be free.

When read-only boot and listing succeed, enable writes deliberately:
```powershell
cmake -S firmware -B build -DATARI_DISK_WRITE=ON
cmake --build build --target atari_sio_disk
```
Flash again. Use only a backed-up expendable ATR. Boot and in BASIC:
```basic
ENTER "D:MIDITEST.LST"
SAVE "D:MIDITEST.BAS"
NEW
LOAD "D:MIDITEST.BAS"
RUN
```
Expected identification is 77 73 68 73 0 3 3 0. Cold reboot and LOAD again to prove persistence. C and U still use the existing scale/status protocol. No disk format command, no D2–D4, no high-speed SIO or hot removal. Every successful sector write calls f_sync; this is not a guarantee against power-loss corruption. W checks readback; P does not. Power down after disk activity stops. Back up the ATR on PC frequently.

References: https://github.com/elehobica/pico_fatfs (BSD-2-Clause, external checkout); https://www.atarimax.com/jindroush.atari.org/asio.html; https://x868k.com/retro/a8/atr.html.
