# D1 boot disk — experimental storage milestone

V0.1 and V0.2 remain the verified baseline. The new optional atari_sio_disk target combines their MIDI functionality with a single 720 x 128 byte ATR disk on SPI MicroSD. It identifies as MIDI 0.3, capability 3. General-purpose MIDI commands are not part of this storage preview. The target compiled and booted DOS XE on physical XEGS hardware on 12 December 2026 AEDT. Directory access and combined MIDI regression subsequently passed; V0.3.4 initial writes passed on the combined updater target.

## Hardware

3V3 -> Pico physical 36, CS -> GP17 (22), MOSI -> GP19 (25), CLK -> GP18 (24), MISO -> GP16 (21), GND -> physical 23. Keep wires short. Use 3.3 V only, check rail during SD activity, and add 100 nF plus 10–47 uF local decoupling if necessary. Keep UART0 and the existing SIO circuit unchanged.

## Prepare the disk — DOS XE V1.00 (preferred)

The operator supplied `DOS_XE_v1.00_1988_Atari.atr` and the 1988 Atari DOS XE: XF551 Disk Drive Owner's Manual. The ATR was inspected on 12 December 2026 AEDT: magic 96 02, 92176 bytes, 5760 paragraphs, 720 sectors of 128 bytes, header bytes 8–15 all zero. SHA-256: `37725b0397d6a2160915e7807c2c0eb7c77e63e98aaa5dba44184dce4a978a57`. These checks established compatible geometry before the later successful physical boot.

Keep the original untouched and copy the image to a spare FAT32 card as `BOOT.ATR` in its root. Example in PowerShell (replace F: with the actual SD drive):
```powershell
Copy-Item ".\DOS_XE_v1.00_1988_Atari.atr" "F:\BOOT.ATR"
```
DOS XE owns its internal filesystem. Do not run the DOS 2.0S-specific tools/prepare_boot.py on DOS XE. The DOS image and manual are not redistributed here. A DOS 2.0S image and the listing-injection helper remain an alternative for debugging, not the primary target.

## Build (PowerShell from repository root)

```powershell
git pull
# Clone once from D:\Downloads, if absent:
# git clone https://github.com/elehobica/pico_fatfs.git D:\Downloads\pico_fatfs
cmake -S firmware -B build-disk -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="D:/Downloads/pico_fatfs" -DATARI_DISK_WRITE=OFF
cmake --build build-disk --target atari_sio_disk
```

First test read-only. Flash build-disk/atari_sio_disk.uf2 using BOOTSEL. Power Pico first, allow several seconds for SD mount, then cold boot Atari without holding OPTION. Do not connect another D1. The LED is the existing power/execution indicator, not proof of SD mount. On BASIC READY type DOS to verify that DOS XE loaded. Inspect the directory and use its Exit to BASIC option to return. Try loading an existing BASIC program if present (the manual mentions WELCOME.BAS; its presence in this image has not been verified). DOS XE may need additional drive configuration or PERCOM support; investigate if boot fails.

When read-only boot and file access succeed, enable writes deliberately:
```powershell
cmake -S firmware -B build-disk -DATARI_DISK_WRITE=ON
cmake --build build-disk --target atari_sio_disk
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
Prefer preparing the test program and MIDI diagnostics in Altirra x64 on Windows, using a disposable DOS XE ATR; avoid manual entry on the physical XEGS. Keep the master boot image read-only by default when the four-drive design is implemented. DOS XE manual chapter 8 (printed pp. 95–100) covers tokenized SAVE/LOAD and text LIST/ENTER; chapter 2 (pp. 11–19) covers boot and drive configuration.
For the existing MIDI diagnostic (after loading it from a prepared ATR), expected identification is 77 73 68 73 0 3 3 0. Cold reboot and LOAD again to prove persistence. C and U still use the existing scale/status protocol. No disk format command, no D2–D4, no high-speed SIO or hot removal. Every successful sector write calls f_sync; this is not a guarantee against power-loss corruption. W checks readback; P does not. Power down after disk activity stops. Back up the ATR on PC frequently.

References: https://github.com/elehobica/pico_fatfs (BSD-2-Clause, external checkout); https://www.atarimax.com/jindroush.atari.org/asio.html; https://x868k.com/retro/a8/atr.html.

## Hardware commissioning — 12 December 2026 AEDT

- The initial DOS command entered Self Test. A temporary local LED diagnostic reported a mount failure.
- The operator subsequently supplied a photograph of the physical XEGS displaying DOS XE DISK OPERATING SYSTEM, COPYRIGHT 1988 ATARI CORP., VERSION 01.00, MAIN MENU. Boot success is confirmed; the exact mount-failure cause is unknown; local LED diagnostic flashes on mount failure.
- Directory inspection and initial writable BASIC SAVE/LOAD subsequently passed. No long BASIC listing entry is required.
- Temporary local LED changes are not part of this documentation commit; preserve the locally tested UF2 and inspect the local diff before replacing it.

## V0.3.4 — writable ATR hardware milestone (12 December 2026 AEDT)

V0.3.3 combined MIDI regression passed on the physical XEGS: SIO identification 77 73 68 73 0 3 7 3, initial USB_WAIT, audible C-major playback after reconnecting the LEKATO USB device, and final USB_DONE response 85 83 66 33 3 0 0 0 (SIO status 1). DOS XE directory access and BASIC ENTER from the repaired ATASCII listing passed. Under read-only V0.3.3, SAVE returned error 144.

V0.3.4 was compiled with ATARI_DISK_WRITE=ON, ATARI_UPDATE_FLASH=ON and ATARI_UPDATE_TBYB=ON. The operator used the SD update workflow and then demonstrated ENTER "D1:MIDITEST.LST", SAVE "D1:MIDITEST.BAS", LIST, NEW and LOAD "D1:MIDITEST.BAS" without errors. Initial writable ATR operation is hardware-confirmed. The second firmware update is operator-reported and consistent with the change in write behaviour; explicit version identification and physical slot verification remain pending. Cold-boot saved-file persistence, LIST to disk, V0.3.4 MIDI regression and failed-trial recovery remain to be tested.

### BASIC listing transfer lesson

A PC text listing must use ATASCII EOL $9B for Atari BASIC ENTER. Windows CR/LF imports caused LOAD error 21 and ENTER followed by an empty LIST. The working ATR was repaired outside the emulator and the corrected MIDITEST.LST loaded and ran on the physical XEGS. Preserve binary transfers of ATASCII listings; do not redistribute the copyrighted DOS XE boot image.

The V0.3.4 SAVE created a native tokenised MIDITEST.BAS on the disk. Next cold boot, LOAD it and RUN to confirm version and persistence. Use the combined updater build from [firmware-update.md](firmware-update.md), not a new manual BOOTSEL flash.

## Four-drive starter set — prepared offline

[Disk preparation, manifest and reproduction instructions](four-drive-starter.md) for BOOT.ATR, DEV.ATR, MUSIC.ATR and WORK.ATR. Host structure checks passed; emulator and physical multi-drive operation remain unverified. Private images are organised locally under DISKS; Git tracks the catalogue and validation tools. Main firmware remains D1-only; the separate file-transfer-v040 branch implements experimental four-drive support, pending hardware validation.

## Disk library

All new ATR outputs belong under [DISKS/staging](../DISKS/README.md). Keep private boot images and archived versions local, then deploy a selected image to the SD root as BOOT.ATR. Existing DOS 2.0S examples are historical; use the explicit output argument to direct new builds to staging.
