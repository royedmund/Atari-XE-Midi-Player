# Storage and MIDI architecture

## Current experimental milestone

A separate `atari_sio_disk` build now implements fixed D1: using a canonical 720-sector, 128-byte `BOOT.ATR` on FAT32 MicroSD. Status, read and optional put/write-with-verify are implemented in source; writes are disabled by default, explicitly enabled only after the read-only boot test. The target has compiled and booted DOS XE on physical XEGS hardware; directory access, writes and persistence are not yet verified. See [boot disk setup](boot-disk.md). The previously validated V0.2 target remains available.

## Revised priority

Use the supplied DOS XE V1.00 single-density ATR first. Boot is verified. Validate directory access, SAVE/LOAD, LIST/ENTER and cold-reboot persistence (V0.3.1) before any new MIDI commands. D1:–D4: follows V0.3; general-purpose MIDI is now V0.5. DOS 2.0S image seeding is an optional fallback only. See [session checkpoint](session-checkpoint.md).

## Agreed four-drive layout (V0.4)

| Drive | ATR image | Purpose | Planned access |
|---|---|---|---|
| D1: | BOOT.ATR | DOS XE and system utilities | Read-only by default |
| D2: | DEV.ATR | Development and diagnostics | Read/write |
| D3: | MUSIC.ATR | MIDI files and compositions | Read/write |
| D4: | WORK.ATR | General-purpose writable storage | Read/write |

Use these exact filenames at the FAT32 root. Initially each ATR is single-density 720 x 128 bytes (90 KiB data). Mount independently; missing or invalid images must not disable other drives. Device IDs are $31–$34. D1: is read-only by default; D2:–D4: writable after validation, honouring image protection. Larger geometry support is V0.4.1. These are design requirements, not implemented features.

Reserve UPDATE/ at the FAT32 root for project-specific firmware packages; PICOUPD.XEX lives inside BOOT.ATR initially, then DEV.ATR. See [firmware updater design](firmware-update.md) (V0.3.2, proposed).

## Development workflow

Use Altirra x64 on Windows 11 Pro to prepare and edit DOS-compatible ATR images and test software before transferring them to MicroSD. Keep master images backed up. Import diagnostics into a working copy of BOOT.ATR until D2: support is implemented, then move development utilities to DEV.ATR. Prefer ready-to-run BASIC or XEX diagnostics and minimal keyboard entry on real hardware. Power down the Pico before exchanging the card; emulator success does not verify real SIO, SD or MIDI hardware.

## Longer-term design

- FAT32 MicroSD with /ATARI, /GAMES, /APPS, /MIDI and /CONFIG directories.
- Boot BOOT.ATR as D1:. Use DEV.ATR, MUSIC.ATR and WORK.ATR for D2:–D4:; never claim an unmounted drive or an address used by another physical peripheral.
- Initial ATR support: canonical 128- and 256-byte sector layouts (first three sectors 128 bytes). Reject malformed/truncated/padded layouts not explicitly supported. Read-only initially; report write protection and never alter files. Disk status/read and write rejection must follow SIO timing.
- ATR files are sector images; plain XEX files on FAT32 do not automatically become Atari DOS files. Initially place applications in a bootable ATR. Later add file browsing/virtual disks.
- Core 0 owns filesystem and SIO; use bounded requests from core 1. Before playback, load a MIDI file into an owned buffer (initial design limit 128 KiB, subject to measurement). Never hold SIO locks while parsing or scheduling. Core 1 owns native USB host and MIDI timing. Use explicit buffer ownership and bounded queues. No SD streaming until tested.
- Proposed Atari MIDI commands: identify, list files, select, play, status, stop/panic; define exact frames after SIO disk boot. Keep legacy block upload optional. Use file identifiers instead of untrusted arbitrary paths.
- Test first using a known-good read-only DOS ATR; then directory listing, file load, disk swap and no response to other devices. Later test SD removal, corrupted files, USB disconnect and concurrent disk access during playback.

## Standalone code

firmware/atr.c calculates geometry and byte offsets only; firmware/sio_disk.c now uses it for the experimental D1 target. Run native C unit tests (see tests/atr_test.c). General geometry and multi-drive write support remain deferred.

## References

- https://x868k.com/retro/a8/atr.html
- https://www.atarimax.com/jindroush.atari.org/asio.html
- https://github.com/woj76/a8-pico-sio (GPL-3.0, reference only; no code imported)
