# Atari-initiated MicroSD firmware updates (V0.3.2 proposal)

Goal: leave the LEKATO USB MIDI OTG cable and Atari SIO wiring connected during routine updates. Power down to exchange the MicroSD, copy the project's update package from Windows, boot normally and run PICOUPD.XEX from Atari DOS. No network, TinyUSB, additional hardware, or manual BASIC entry. A one-time BOOTSEL installation of the update-capable firmware/partition layout is required; retain BOOTSEL as emergency recovery. Current V0.3 firmware does not support flashing from SD.

## Inspiration and references

Troy Schrapel's Pico9918 configurator demonstrates host-initiated firmware updates through its native interface, UF2 validation, confirmation and progress. Its configurator supports RP2040/RP2350 images and stages cartridge-banked UF2 blocks in VRAM; the Pico's flash handler programs the blocks. Our Atari instead sends control requests via SIO while the Pico reads the file directly from FAT32.

- https://github.com/visrealm/pico9918
- https://github.com/visrealm/pico9918/blob/main/configtool/src/menu-firmware.bas
- https://github.com/visrealm/pico9918/blob/main/src/flash.c
- https://github.com/visrealm/pico9918/blob/main/LICENSE_FIRMWARE.md (MIT, retain notice if code is reused)
- https://github.com/raspberrypi/pico-examples/tree/master/pico_w/wifi/ota_update (RP2350 A/B update and try-before-you-buy; adapt transport to SD rather than Wi-Fi)
- https://www.raspberrypi.com/documentation/pico-sdk/runtime.html (bootrom APIs)
- https://www.raspberrypi.com/documentation/pico-sdk/high_level.html (flash-safe execution)
- https://github.com/raspberrypi/picotool
- https://github.com/raspberrypi/pico-sdk/blob/master/src/common/boot_uf2_headers/include/boot/uf2.h

Independent implementation; no upstream code copied. Pico9918's direct flash replacement is inspiration, not a safe drop-in for our two-core XIP firmware.

## SD layout

```text
BOOT.ATR             D1: DOS XE/system tools, read-only by default
DEV.ATR              D2: development/diagnostics (V0.4)
MUSIC.ATR            D3: MIDI library (V0.4)
WORK.ATR             D4: writable work storage (V0.4)
UPDATE/
    ATARISIO.UF2      project-specific partition-compatible update
    ATARISIO.MAN      proposed manifest: product, target, version, length, SHA-256
```

Keep PICOUPD.XEX inside BOOT.ATR initially, then DEV.ATR (optionally keep a recovery copy on D1:). The raw UF2 is outside the Atari disk image, so it does not consume Atari RAM or ATR space. An arbitrary existing UF2 or image for a different project is not an approved update. No auto-update merely because a file is present.

## Target workflow

1. Back up working images, power off Pico/Atari, copy update files to SD on Windows and safely eject. Reinsert with power off.
2. Boot DOS XE, launch PICOUPD.XEX from the Machine Language Access Menu. Program identifies device and requests preflight.
3. Display installed/candidate version, compatibility, integrity, and error status. Require deliberate user confirmation (e.g. Y). Cancel must not write anything.
4. Pico flushes pending ATR writes, stops new disk writes and MIDI playback, quiesces USB/core 1 safely. The Atari utility is already resident in RAM, with no further DOS overlays required.
5. Pico writes only inactive firmware partition and verifies readback. SIO replies must be bounded; do not keep a single SIO transaction open for the entire update. Schedule small steps between status polls, or use an explicitly documented maintenance phase with LED status and reconnect logic.
6. Reboot into trial image. Verify critical initialization, including SIO/SD and local health checks, before accepting trial. Confirm the new version from Atari. Do not reapply the same candidate automatically. Preserve the prior working image for recovery.

## Flash architecture

Prefer RP2350 bootrom-supported A/B application partitions rather than erase/program the running XIP image. Raspberry Pi's OTA example documents the mechanism and try-before-you-buy, but this project needs its own partition/linker setup and compatible update artifacts. Confirm actual board capacity, flash partition offsets/permissions, linker limits, image version selection, boot flags and rollback before hardware testing. No OTP changes or secure-boot provisioning planned. Trial acceptance must fit the ROM watchdog; design a bounded local self-test and test rollback. A/B reduces risk; it is not a guarantee. Keep BOOTSEL recovery available.

Use SDK bootrom partition-aware flash APIs and flash-safe execution with multicore coordination, including correct SRAM residency and IRQ handling. Never execute XIP code or read XIP data while flash is inaccessible; ensure core 1 and USB cannot access flash then. SD reads and flash operations are distinct phases. Protect active partition, partition table, boot metadata and all unrelated flash. Use controlled power-loss tests on expendable hardware before enabling writes.

Preflight must check every UF2 block (magic, flags, family, payload, count/sequence, addresses, overlap, destination bounds, image metadata and hash). RP2350 Arm-S family 0xe48bff59; handle picotool's optional RP2350-E10 absolute block explicitly and never treat its address as a normal application write. Reject unsupported layouts; use only partition-compatible artifacts generated by our build. Manifest SHA-256 detects accidental corruption, not authenticity; project identity and format checks plus trusted release distribution are required, with signature verification a possible later enhancement. Verify the exact image to be programmed and readback; avoid time-of-check/time-of-use mismatch. Fail closed on missing file, invalid image, SD error, power instability or unquiesced core. Maintain a recovery route independent of Atari disk access.

## SIO control protocol (proposed, not implemented)

Existing device $6D unit 1, nominal 19200 baud, OS SIOV. Existing I command (8 bytes) remains compatible. Reserve capability bit $04 for update preflight. Initial read-only prototype can query I on current firmware and must not send new commands unless the capability is set. Proposed commands are reserved pending implementation and collision review:

| Command | Purpose |
|---|---|
| $46 F | Firmware preflight request / status snapshot (device to Atari, 16 bytes, AUX=0) |
| $47 G | Confirm/start a previously validated update (session token and confirmation; frame TBD) |
| $48 H | Status/progress query (frame TBD) |
| $4A J | Cancel before irreversible action or request reboot when staged (frame TBD) |

Proposed F reply: bytes 0–3 ASCII FWUP; 4 protocol version (1); 5 state (0 no candidate, 1 validating, 2 candidate valid, 3 rejected, 4 busy); 6 error; 7 flags reserved; 8–10 installed major/minor/patch; 11–13 candidate major/minor/patch; 14–15 reserved. F must be read-only/idempotent and may initiate bounded validation; no erase/program. Destructive commands remain unimplemented until reviewed, with separate session and confirmation checks, retries and reboot recovery.

## Staged delivery

- V0.3.1: verify directory and writable ATR persistence first, preserve baseline.
- V0.3.2a: build Atari utility, verify existing identification, implement read-only F preflight and validate real SDK UF2 files with negative fixtures (wrong family/product, malformed block, truncated image, duplicate/overlapping address, bad hash, missing SD).
- V0.3.2b: prove partition selection, safe flash operations, readback and trial boot/recovery on bench; test power loss and rejected candidates before exposing G.
- V0.3.2c: deliver tested disk utility on prepared ATR; test two consecutive updates with OTG cable attached, DOS boot and MIDI regression, rollback and BOOTSEL rescue.
- V0.4: agreed four-drive structure, with updater available from DEV.ATR.

## Initial Atari utility source

[atari/picoupd.c](../atari/picoupd.c) is a read-only client prototype. It uses the existing SIO I command, reports the installed version and refuses to send F to firmware without the update capability. It has no programming command. Build from repo root:

```powershell
cl65 -t atari -O -o PICOUPD.XEX atari/picoupd.c atari/sio.s
```

Import the XEX into a disposable DOS XE ATR in Altirra and test against the real Pico. The source is uncompiled in this session; no tested XEX, ready-made ATR, partition layout or flash-capable firmware is supplied yet. Keep the locally proven V0.3 UF2/source unchanged until the local diagnostic diff is captured.
