# Storage and MIDI architecture

## Current experimental milestone

A separate `atari_sio_disk` build now implements fixed D1: using a canonical 720-sector, 128-byte `BOOT.ATR` on FAT32 MicroSD. Status, read and optional put/write-with-verify are implemented in source; writes are disabled by default, explicitly enabled only after the read-only boot test. The new target has not yet been compiled or hardware validated. See [boot disk setup](boot-disk.md). The previously validated V0.2 target remains available.

## Revised priority

Use the supplied DOS XE V1.00 single-density ATR first. Validate boot, directory access, SAVE/LOAD, LIST/ENTER and cold-reboot persistence before any new MIDI commands. D1:–D4: follows V0.3; general-purpose MIDI is now V0.5. DOS 2.0S image seeding is an optional fallback only. See [session checkpoint](session-checkpoint.md).

## Longer-term design

- FAT32 MicroSD with /ATARI, /GAMES, /APPS, /MIDI and /CONFIG directories.
- Boot an existing DOS ATR mounted as D1:. Use separate ATRs for D2:–D4:; never claim an unmounted drive or an address used by another physical peripheral.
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
