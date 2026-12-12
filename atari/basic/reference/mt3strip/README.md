# MIDITrack III Track Stripper and Builder — Charles Faris

Status: **FORMAT RESEARCH / IMPORT UTILITY CANDIDATE**. Inspected 13 December 2026 AEDT. No original BASIC program, disk image or music redistributed; independent licensing remains unverified.

## Input and method

Midi Track III Track Stripper -basic(1).atr is a byte-identical duplicate of Midi Track III Track Stripper -basic.atr: 92176 bytes, 720 x 128-byte sectors, SHA-256 a47ad72b1edb7c2454d5cbcdeeb8c1aef4c7b35b16713740f3b3162b1187fd2e. Extracted HOOK.BAS (9827 bytes, 79 sectors) and decoded the 114 BASIC lines before the saved current-statement pointer. The file contains additional trailing saved data (2959 bytes), not interpreted as executable lines. Static analysis only; no original program executed.

Menu: A directory, B receive track from MT3 disk into RAM, C send track to MT3 disk, D initialize new disk; drives 1–8 selectable. Author attribution in line 13. The program is a track transfer utility, not a MIDI player. Other files: DOS.SYS (4625), DUP.SYS (5126), RAMDISK.COM (1152), AUTORUN.SYS (152).

## Disk format findings

The program directly calls Atari OS DSKINV ($E453, via a five-byte USR wrapper on page six) using disk read command $52 and write $57. It reads raw sectors, not ordinary DOS files. It does not use the native Pico MIDI device $6D; ordinary disk SIO is the relevant transport. Its disk writes and initialization are potentially destructive: never use on an original or working BOOT.ATR. No emulator or physical compatibility test.

| Sector | Interpretation inferred from BASIC |
|---|---|
| 241 | Sequence name/display data |
| 242 | Sixteen eight-byte track name/display fields |
| 243 | Additional data; purpose unverified |
| 244 | Track table and allocation metadata |
| 245 onward | Data area (some pointers refer to later sectors) |

Sector 244 zero-based offsets 2–33 contain 16 little-endian track start addresses, offsets 34–65 contain 16 little-endian lengths. BASIC lines 220–246 use sector = 241 + floor(address / 128), intra-sector offset = address mod 128. Lines 311–332 also update fields at offsets 66–67 and 126–127, but allocation semantics are not fully established. Header first two bytes are FF FF in the earlier MT3 image. This is a preliminary interpretation of the program, not a full format spec.

## Cross-check against earlier Midi Track III.atr

Read the earlier mounted 92176-byte image directly without modifying it. Sector 244 contains FF FF, and the tables give, e.g.:

| Track | Start (decimal) | Length (bytes) | First sector | Offset |
|---|---:|---:|---:|---:|
| 2 | 512 | 14 | 245 | 0 |
| 3 | 526 | 323 | 245 | 14 |
| 8 | 849 | 9494 | 247 | 81 |
| 6 | 0 | 0 | — | — |

Track 2 end equals track 3 start (526); track 3 end equals track 8 start (849). These are encouraging structural checks. Raw extracted bytes are proprietary track data, not verified Standard MIDI events. Timing, compression, channel routing, event semantics and allocation rules remain to be researched.

## Proposed work

1. Independent read-only Python MT3 inspection/extraction utility with sector bounds and overlap validation; export raw tracks plus metadata, not a claimed MIDI conversion.
2. Use synthetic test tracks made in an emulator and compare against MIDI output; derive event encoding and tempo, then consider MT3-to-SMF conversion for MiDi PICO Player.
3. Optional native Atari BASIC disk-inspection example using documented OS calls; do not copy original unlicensed code. Use read-only disk copies and verify ordinary disk SIO behavior before adding any write support.
4. Retain this alongside [SEQ2MID research](../midiseq/README.md), not as a replacement for native MIDI transport or MIDIMON.

Reference for BASIC token decoding: [bw-atari8-tools bas.h](https://slackware.uk/~urchlay/repos/bw-atari8-tools/tree/bas.h?h=0.2.1&id=d4942ad6efac89f7228264d8c124c0ae9c47245f), [atariconv](https://github.com/mistalro/atariconv) (alternative tool reference, not used). No external tool code incorporated.
