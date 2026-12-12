# MIDI Sequencer V1.15 — Maciej Sygit (1993)

Status: **DEFERRED / PORT REQUIRED / FORMAT RESEARCH**.

- [Issue #2: native Pico SIO port](https://github.com/royedmund/Atari-XE-Midi-Player/issues/2)
- [Issue #3: independent SEQ2MID converter](https://github.com/royedmund/Atari-XE-Midi-Player/issues/3)

## Preserved reference identity

User-supplied Midi Sequencer.atr and Midi Sequencer(1).atr are byte-identical: 133136 bytes including the 16-byte ATR header; 1040 x 128-byte sectors (enhanced density). SHA-256: 1afede9eb7514bc160e15081a874f19033232926c3988c95502cb4e0429e54ce. Keep originals privately and use copies for experimentation. Neither the original ATR, executable, example music nor schematic is redistributed here; licence/source availability remain unverified.

Directory entries: SEQ.COM, ZLACZE.PIC, DOS.SYS, FCOPY.COM, ALWAYS.SEQ, ENOLA.SEQ, ORLEANS.SEQ, S1.SEQ, S2.SEQ, S3.SEQ, S4.SEQ. No separately named assembly/BASIC source was identified. Current fixed single-density Pico disk support is not sufficient to assume direct mounting.

## Prior inspection findings (provisional)

The previous executable inspection identified apparent pattern/song editing, tempo, meter, MIDI program and keyboard note entry; no runtime validation. Candidate addresses for further disassembly: $9400 entry, $AB1A motor control, $AC85 CIO, $AF0E file signature check, $B808/$B831 POKEY setup, $B853 serial transmission. These are research leads, not validated patch offsets. Original ZLACZE.PIC depicts an output-only interface using a 74LS04 and motor control; do not copy electrical design without review.

Prior inspection found common SEQ signature B3 A5 B1. Note, timing and pattern record layout remains unknown. Do not treat speculative header fields as a format specification.

## Port approach

Wait for native raw MIDI transport and MIDIMON development; coordinate with [Terpin/CIO issue #1](https://github.com/royedmund/Atari-XE-Midi-Player/issues/1). Use emulator tracing and controlled tests to identify original MIDI output boundaries and timing assumptions. Design a separate native buffered transport using OS SIOV, $6D/unit 1, with capabilities, flow control, retry safety and panic. Preserve existing disk, player, updater and USB ownership. No direct POKEY legacy serial access on the shared bus. Verify legal permissions before distributing a patch or executable.

Independently document SEQ using original test patterns and compare converter output to emulator traces; use synthetic public test fixtures, not supplied compositions. A Python SEQ2MID converter and native BASIC pattern editor are future development opportunities, not delivered features.

Reference: [Atarimania Atari MIDI FAQ](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55), [compatibility matrix](../../COMPAT.md), [MIDIMON roadmap](../../../../docs/midimon-roadmap.md).
