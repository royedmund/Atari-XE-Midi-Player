# D1 boot disk — experimental storage milestone

V0.1 and V0.2 remain the verified baseline. The new optional atari_sio_disk target combines their MIDI functionality with a single 720 x 128 byte ATR disk on SPI MicroSD. It identifies as MIDI 0.3, capability 3. General-purpose MIDI commands are not part of this storage preview. No hardware test or compile has yet been performed for the new target.

## Hardware

3V3 -> Pico physical 36, CS -> GP17 (22), MOSI -> GP19 (25), CLK -> GP18 (24), MISO -> GP16 (21), GND -> physical 23. Keep wires short. Use 3.3 V only, check rail during SD activity, and add 100 nF plus 10–47 uF local decoupling if necessary. Keep UART0 and the existing SIO circuit unchanged.

## Prepare the disk — DOS XE V1.00 (preferred)

The operator supplied `DOS_XE_v1.00_1988_Atari.atr` and the 1988 Atari DOS XE: XF551 Disk Drive Owner's Manual. The ATR was inspected on 12 December 2026 AEDT: magic 96 02, 92176 bytes, 5760 paragraphs, 720 sectors of 128 bytes, header bytes 8–15 all zero. SHA-256: `37725b0397d6a2160915e7807c2c0eb7c77e63e98aaa5dba44184dce4a978a57`. These checks establish compatible geometry, not a successful DOS boot.

Keep the original untouched and copy the image to a spare FAT32 card as `BOOT.ATR` in its root. Example in PowerShell (replace F: with the actual SD drive):
```powershell
Copy-Item ".\DOS_XE_v1.00_1988_Atari.atr" "F:\BOOT.ATR"
```
DOS XE owns its internal filesystem. Do not run the DOS 2.0S-specific tools/prepare_boot.py on DOS XE. The DOS image and manual are not redistributed here. A DOS 2.0S image and the listing-injection helper remain an alternative for debugging, not the primary target.

## Build (PowerShell from repository root)

```powershell
git pull
git clone https://github.com/elehobica/pico_fatfs.git ..\pico_fatfs
cmake -S firmware -B build -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="$((Resolve-Path ..\pico_fatfs).Path)" -DATARI_DISK_WRITE=OFF
cmake --build build --target atari_sio_disk
```

First test read-only. Flash build/atari_sio_disk.uf2 using BOOTSEL. Power Pico first, allow several seconds for SD mount, then cold boot Atari without holding OPTION. Do not connect another D1. The LED is the existing power/execution indicator, not proof of SD mount. On BASIC READY type DOS to verify that DOS XE loaded. Inspect the directory and use its Exit to BASIC option to return. Try loading an existing BASIC program if present (the manual mentions WELCOME.BAS; its presence in this image has not been verified). DOS XE may need additional drive configuration or PERCOM support; investigate if boot fails.

When read-only boot and file access succeed, enable writes deliberately:
```powershell
cmake -S firmware -B build -DATARI_DISK_WRITE=ON
cmake --build build --target atari_sio_disk
```
Flash again. Use only a backed-up expendable ATR. Boot and in BASIC test with a small program before risking a longer listing:
```basic
NEW
10 PRINT "PICO DISK TEST"
SAVE "D1:DISKTEST.BAS"
NEW
LOAD "D1:DISKTEST.BAS"
RUN
LIST "D1:DISKTEST.LST"
NEW
ENTER "D1:DISKTEST.LST"
RUN
```
Once verified, save the existing MIDI test program as D1:MIDITEST.BAS and D1:MIDITEST.LST. DOS XE manual chapter 8 (printed pp. 95–100) covers tokenized SAVE/LOAD and text LIST/ENTER; chapter 2 (pp. 11–19) covers boot and drive configuration.
For the existing MIDI diagnostic (after re-entering it), expected identification is 77 73 68 73 0 3 3 0. Cold reboot and LOAD again to prove persistence. C and U still use the existing scale/status protocol. No disk format command, no D2–D4, no high-speed SIO or hot removal. Every successful sector write calls f_sync; this is not a guarantee against power-loss corruption. W checks readback; P does not. Power down after disk activity stops. Back up the ATR on PC frequently.

References: https://github.com/elehobica/pico_fatfs (BSD-2-Clause, external checkout); https://www.atarimax.com/jindroush.atari.org/asio.html; https://x868k.com/retro/a8/atr.html.
