# MIDICar port — DOS XE and direct SD checkpoint

## Bench result (12 December 2026)

User's original MCPMATE.XEX from the new compatibility disk loads the MIDIMATE 2.0a driver and displays the MIDICar UI. It reports I/O Error #97 and 0KB. This is not evidence of successful MIDIMATE communication. No clock hardware attached and V0.3.7 firmware unchanged.

The supplied bundle is a development binary: first segment $2000-$2155, loader $3000-$35D7, INITAD $3000, later data/code segments $23CA-$28C1, $2D08-$32CF, $8000-$BAE1, $0400-$048E, RUNAD $891E. The current upstream source does not necessarily match that binary; do not binary-patch using current source addresses.

## Investigation

- [Current directory source](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/includes/getdirectory.inc) uses optional DESCRIPT.ION and falls back to CIO OPEN mode 6 for D: wildcard listings. [Current path](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/asms/filestr/getCurrentDirectory.a65) uses XIO 48 (SpartaDOS style). Inspect each returned raw CIO status independently. Decimal 97 is below the normal CIO error range (128-255); exact cause not established. The original full compatibility ATR has no .MID files and the Pico FAT32 MIDI directory is not visible through DOS XE.
- [Memory constant](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/const.inc) has BASEMEM_FREE=0; [load logic](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/midfile/loadmid.inc) and [bank boundary routine](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/midfile/asms/memory_bound_check.a65) rely on extended RAM; correcting the display constant alone is not a loader fix. On a 64K machine the reported available space can be zero. Direct SD backend avoids allocating SMF content on the Atari.
- [MIDI init](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/midfile/midfiles.pas) calls driver start with IRQ disabled. [Main init](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/includes/init.inc) disables ROM and sets custom interrupts. A native driver must not call SIOV from that environment. For the direct SD port, keep the original OS ROM and IRQ/NMI/serial configuration active, disable the local SMF scheduler, and rework UI/keyboard/DLI initialization to use OS-compatible hooks. Do not assume turning ROM back on alone restores safe SIO.

## Delivered SD driver

Build with Python 3 from the repo: `python .\tools\build_picosd.py`. Produces tools/PICOSD.DRV, 461-byte load-only XEX with no RUNAD or INITAD. It is an independent SD transport ABI, not the original six-entry MIDICar driver. Code at $2000-$218A, response $2300-$2337. The application must reserve these areas and verify its actual MEMLO and memory map before loading. Standalone diagnostic embeds a relocated copy at $4800 with buffer $4B00. No new firmware needed.

| Offset | Call | Input |
|---|---|---|
| 0 | identify I | none |
| 3 | refresh D | none |
| 6 | entry D | A = 1..64 |
| 9 | load N | A = 1..64 |
| 12 | play P | none |
| 15 | stop X | none |
| 18 | status Q | none |
| 21 | tracker T | none |

On return C=1 and A=0 means structurally valid reply (not proof of successful playback). C=0 A=raw SIO error, $F1 invalid index, $F2 ROM off or IRQ masked, $F3 wrong signature/capability/count/index, $E1-$E3 directory errors. X/Y and DCB clobbered; decimal mode cleared on I/O. Not reentrant. OS ROM and original interrupts/POKEY must already be active; guard cannot verify all interrupt vectors. Do not call in IRQ/NMI. Inspect PLAY state/error/USB separately. Poll Q after N; P only when loaded, X then Q to verify stop. T is sampled telemetry, not audio amplitude.

## Port adapter

atari/picosd.pas is an initial independent MAD Pascal adapter providing directory refresh, entry names, nonblocking-at-application-level load/play state machine (each SIO call remains synchronous), stop confirmation and tracker fetch. Source only; not compiled with MAD Pascal and not yet linked with MIDICar. The caller must retain OS serial/interrupt configuration, poll Service at approximately eight frames, and avoid overwriting PicoReply before consuming it. Future changes: map the original MIDICar UI list/selection to directory indices, replace loadSong and ProcessMIDI paths, map controls and telemetry, remove unsupported local tempo/pause/seek until firmware supports them. No changes to the original upstream repository. Credit GSoftwareDevelopment and preserve upstream MIT terms if incorporating code.

## Diagnostic disk

Conversation deliverable BOOT-PICOSD.ATR is a new copy with DOSPROBE.XEX, local TEST.MID (original three notes), PICOSD.DRV, original MCPMATE.XEX, existing MIDIPLAY.XEX/PICOUPD.XEX/MIDITEST.BAS and required DOS XE files. All retained and supplied application files verified byte-for-byte, allocation/map checks pass; 154 free 250-byte data blocks before further directory/map allocations. The earlier disk containing all three bundles is unchanged. No private DOS XE or third-party binaries committed. Separate source archive contains the probe and mocked test code.

Boot diagnostic image, run D1:DOSPROBE.XEX, photograph screen before keypress. It reports MEMLO/MEMTOP; directory OPEN/GET, missing-description OPEN and TEST.MID OPEN in hexadecimal raw CIO status; then native identify and directory result codes plus hex entry count. Expected healthy CIO OPEN/GET $01, missing description often $AA, TEST.MID $01; driver result $00. Exact DOS XE statuses require hardware verification. Run MCPMATE.XEX after probe to compare with a genuine local MIDI file present, but do not attempt playback on unimplemented legacy hardware. V0.3.7 native playback remains available. Keep all prior backups.

Mocked 6502 tests passed for eight native transport calls, index and environment guards, invalid signature/capability, directory errors, SIO timeout and diagnostic output. Not an Atari emulator or actual DOS validation. No new firmware built; full MIDICar GUI integration, raw MIDI driver, and MIDIMATE hardware emulation remain unimplemented.
