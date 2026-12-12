# Atari-initiated MicroSD firmware updates — V0.3.3 hardware pass

## Acknowledgement

Special thanks to **[Troy Schrapel (visrealm)](https://github.com/visrealm)** and his [PICO9918 project](https://github.com/visrealm/pico9918). Troy's PICO9918 Configurator demonstrated firmware updates initiated by a vintage host computer, directly inspiring our Atari-based updater. Thank you, Troy, for sharing this excellent work with the retrocomputing community. Our implementation uses Atari SIO and FAT32 MicroSD instead of the PICO9918 VDP interface; no upstream source was copied.

- [PICO9918 Configurator](https://github.com/visrealm/pico9918#configurator)
- [PICO9918 firmware menu](https://github.com/visrealm/pico9918/blob/main/configtool/src/menu-firmware.bas)
- [PICO9918 flash handler](https://github.com/visrealm/pico9918/blob/main/src/flash.c)
- [Raspberry Pi RP2350 OTA example](https://github.com/raspberrypi/pico-examples/tree/master/pico_w/wifi/ota_update)
- [Picotool 2.3.0 documentation](https://github.com/raspberrypi/picotool/blob/2.3.0/README.md)

## Hardware commissioning — 12 December 2026 AEDT

Real Atari XEGS, DOS XE V1.00, Pico 2 RP2350 A2 with 4 MiB flash, SDK 2.3.0, GCC 15.2.1, Picotool 2.3.0. Altirra x64 4.40 was used to copy PICOUPD.XEX into a working BOOT.ATR; save virtual read/write changes before closing the emulator. Emulator identification failure was expected. Physical V0.3 identification returned 000.003.000 and no updater capability.

Initial V0.3.2 trial image failed to boot (LED off; Atari DOS command entered Self Test). Picotool confirmed both partitions, verified the ROM hash and read back slot A byte-for-byte. Rebuilding the initial V0.3.2 image with TBYB disabled and explicitly loading partition 0 restored the LED and DOS XE boot. No hardware change was required.

The Atari utility subsequently identified V0.3.2, discovered V0.3.3, programmed and verified the inactive image, and requested reboot. After confirmation, it identified V0.3.3 and rejected the already-installed package with error 003. Operator confirmed cold boot succeeded. OTG remained connected during the Atari-controlled update. Combined USB MIDI regression, second consecutive update, and controlled rollback remain untested.

## SD layout

    BOOT.ATR             D1: DOS XE, containing PICOUPD.XEX
    UPDATE/
        ATARISIO.UPD     project-generated update package

D1 writes are disabled by default. Keep a backup of the ATR. D2–D4 are planned. UPD is outside the ATR and is read directly by the Pico; it is not an arbitrary UF2.

## Build and provision

Commands are single-line PowerShell from the repo root. The CMake TBYB option below captures the successful local correction; the new option itself has not yet been rebuilt on the bench. Keep the working V0.3 UF2 and full flash backup. Do not repeat provisioning on an already working V0.3.3 device.

    $picotool = "$env:USERPROFILE\.pico-sdk\picotool\2.3.0\picotool\picotool.exe"
    cmake -S firmware -B build-updater -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="D:/Downloads/pico_fatfs" -DATARI_BUILD_UPDATER=ON -DATARI_UPDATE_FLASH=ON -DATARI_UPDATE_TBYB=OFF -DATARI_DISK_WRITE=OFF -DATARI_FW_MAJOR=0 -DATARI_FW_MINOR=3 -DATARI_FW_PATCH=2
    cmake --build build-updater --target atari_sio_updater
    & $picotool info -a .\build-updater\atari_sio_updater.uf2
    & $picotool partition create --verbose .\firmware\atari_partitions.json .\build-updater\atari_partitions.uf2
    & $picotool uf2 combine .\build-updater\atari_partitions.uf2 .\build-updater\atari_sio_updater.uf2 .\build-updater\ATARI-V032-INSTALL.uf2 --partition 0

Verify addresses and hashes before programming. In BOOTSEL, save full flash using picotool save -a -v; then picotool load -v -x with the combined installer. Combined initial installation with TBYB disabled is the intended procedure, not yet tested as a single operation; the partition table was installed during the first attempt and the successful correction was an explicit picotool load -v -p 0 of the non-trial V0.3.2 UF2. Do not use the standalone UF2 to overwrite the partition table. Check the LED and DOS boot before updating.

    cmake -S firmware -B build-update-033 -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="D:/Downloads/pico_fatfs" -DATARI_BUILD_UPDATER=ON -DATARI_UPDATE_FLASH=ON -DATARI_UPDATE_TBYB=ON -DATARI_DISK_WRITE=OFF -DATARI_FW_MAJOR=0 -DATARI_FW_MINOR=3 -DATARI_FW_PATCH=3
    cmake --build build-update-033 --target atari_sio_updater
    & $picotool info -a .\build-update-033\atari_sio_updater.bin
    python .\tools\package_update.py .\build-update-033\atari_sio_updater.bin .\build-update-033\UPDATE\ATARISIO.UPD

Tested candidate package: 114688-byte padded payload, 48-byte header, 114736 bytes total; payload SHA256 0b442b73c9691988ba515d9c049e696f6718e8b979227a9b10007fc2f46b5eb8. Hash may differ on rebuild. Power off before exchanging MicroSD. Run D1:PICOUPD.XEX from DOS XE Machine Language Access Menu > Run a Binary File. Confirm flash and reboot separately with Y then RETURN. Do not interrupt power during programming. Re-run to confirm installed version; cold boot again.

## Implementation and limits

Partition table at flash base; slot A 0x10010000–0x1010FFFF, slot B 0x10110000–0x1020FFFF, each 1 MiB. RP2350-E10 absolute UF2 workaround is handled by Picotool, not the SD updater. ROM version encodes minor*256 + patch (0.770, 0.771). UPD header contains ATUP2350 magic, three version bytes, format 1, little-endian payload size, SHA-256; image padded to 4096 bytes and limited to 256 KiB. SHA-256 detects corruption, not authenticity. Use only trusted project builds. Flash code selects the inactive partition using boot ROM APIs, pauses core 1, programs first sector last, reads back each sector and requests flash-update reboot. Trial acceptance follows local SD mount and core initialisation; broader health checks and deliberate failed-trial recovery remain to be tested. Explicit buy can invalidate the previous image; do not promise permanent rollback after acceptance. Retain BOOTSEL recovery. No OTP changes planned.

## SIO control protocol

Device $6D, unit 1, 19200 baud. I returns 8 bytes (MIDI, major, minor, capabilities, patch); update capability $04. F ($46, AUX 0) initiates preflight; G ($47, AUX $A55A) confirms programming; H ($48, AUX 0) polls/advances; J ($4A, AUX $A55A) requests reboot after staging. Replies 16 bytes: FWUP, protocol 1, state, error, percent, installed version (3), candidate version (3), flash enabled, reserved. States 0 none, 1 checking, 2 valid, 3 rejected, 4 writing, 5 staged, 6 failed. Errors: 1 file, 2 format, 3 version (not newer), 4 hash, 5 partition, 6 core, 7 flash, 8 verify, 9 disabled, 10 boot. No automatic update on file presence.

The checked-in atari/picoupd.c remains the earlier read-only prototype; the hardware-tested PICOUPD.XEX was built separately using a Python 6502 generator and is not yet archived here. Do not rebuild the C prototype expecting the tested UI. Next: archive exact client source and evidence, MIDI regression, V0.3.4 second update, UI refinements, V0.3.5 writable ATR, V0.4 four drives.
