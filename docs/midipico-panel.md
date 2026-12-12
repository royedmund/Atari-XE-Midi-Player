# V0.3.9 status and counter — hardware milestone

Firmware candidate from panel-v039 (fab6d69), now integrated into main after the physical panel/metadata demonstration. C11 metadata helper and mocked 6502 tests were previously reported passing. The V0.3.9 build and package logs, exact installed version, audio and cold boot have not been supplied; do not claim a complete hardware regression pass.

M ($4D) is a 40-byte SIO read, device $6D/unit 1, AUX1 channel 1–16, AUX2 zero. I capability bit $80. META (4), elapsed MM:SS (5), total MM:SS (5), progress 0–20 (1), channel echo (1), instrument label (24 ASCII padded). T and V unchanged. Total measured during the existing tempo-aware SMF validation pass; elapsed uses the Pico monotonic playback clock, clamped to total. Existing 20-minute and 64 KiB song limits unchanged. GM1 names reflect successfully sent Program Change messages and observed bank select; no Program Change means unknown. Nonzero bank is labelled BANKED PROGRAM; channel 10 assumes GM drums. External synth mode and actual patch may differ. No pause, seek or SysEx added.

Separately supplied MIDIPICO-PANEL-source.zip contains Atari build generator, resources, licence and tests, plus patch script equivalent to this firmware branch. BOOT-PANEL.ATR and MIDIPICO-PANEL.XEX are separate conversation deliverables. The client uses a full-width glyph, decimal channels, status/counter, progress, selected-channel names, compact framed ten-row browser and old firmware fallback. Original combined browser/monitor remains future work. Atari source archive and physical display photo not yet imported into GitHub. No private DOS XE binaries committed.

Build in a separate directory using previous CMake options, ATARI_FW_PATCH=9 (ROM 0.777 expected); inspect with picotool before packaging. Preserve working V0.3.8 and existing local diagnostics.

## Physical hardware evidence — 13 December 2026 AEDT

The operator supplied a close-up of the physical XEGS/Sony Trinitron and a wider bench photograph. The close-up shows SONG2.MID, PLAYING, USB 002, elapsed 00:36 / 02:43, a partially filled progress bar and CH 01 ACOUSTIC GRAND PIANO. All 16 decimal channel labels, continuous rules and segmented meters are present. The new M metadata fields are visibly populated. The wider photograph also shows the open Atari hardware and bench supply. A photograph cannot establish audible playback quality, timing accuracy, the exact firmware version or successful updater readback. The original photographs and source archive are available as separate conversation files and not yet uploaded into GitHub.

### Remaining refinement / regression checklist

- Improve alignment of decimal labels 10–16 and highlight selected channel.
- Remove duplicate playback and USB status; improve graphical progress indicator.
- Restore combined browser/monitor layout; test compact browser on hardware.
- Pause/resume/repeat/next song; investigate larger MIDI files separately.
- Verify installed I version 0.3.9 and capability $FF, updater result, cold boot, complete song, audible playback, stop, channel selection, directory access and ATR read/write.
- Preserve the operator's local sio_test.c changes, player-demo files and tested V0.3.8/V0.3.9 packages.

### Delivered artifact identity (SHA-256)

| File | SHA-256 |
|---|---|
| MIDIPICO-PANEL-source.zip | 106c10e81ce254d2cad98c379142f30c21ee87b419f1b3108feac9e23f118b91 |
| MIDIPICO-PANEL.XEX | 8f0ebc8abe95c0e4b26d3f4973468ed795355c98cd88df005ed0979db6c14542 |
| PXL_20261212_140030688.webp | 5be8cdbabfdae679edfb377c8a8ee8cd0e550e04a7c6a0eb334472e27ca3f4b0 |
| PXL_20261212_140139262.webp | 3408b2ec2325fcffc384ab84537962fed8c201c3899d6a0509206b33f05b8827 |
