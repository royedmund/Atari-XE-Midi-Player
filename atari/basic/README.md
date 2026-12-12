# MiDi PICO BASIC developer toolkit — preview 0.1

Original GOSUB routines for the native Pico SIO device $6D/unit 1. No firmware change, no legacy MIDIMATE emulation. The user-supplied MIDI Music System ATR was inspected (18 files: DOS.SYS, DUP.SYS, AUTORUN.SYS, 12 HLP files, three MUS compositions). No separately named BASIC program/listing was present; the executable was not reverse engineered. Channel assignment, phrases, tempo, note entry and keyboard transpose are useful design references. The public-domain Terpin assembly is archived separately as a historical reference; no original BASIC recorder or third-party binaries are redistributed.

## Getting started

Run from repository root: `python tools/export_basic_sdk.py`.

Binary-import the generated basic-sdk/MIDIDEMO.LST into a backed-up ATR using Altirra. Preserve ATASCII $9B line endings. In Atari BASIC:

    NEW
    ENTER "D1:MIDIDEMO.LST"
    RUN
    SAVE "D1:MIDIDEMO.BAS"

MIDISD.LST is a second complete program for numbered SONG1.MID–SONG9.MID files in the Pico FAT32 MIDI folder. To write your own program, use lines 1–8999 with END before the library, ENTER "D1:MIDILIB.LST" to merge, and call GOSUB 9000 once per run. GitHub BAS files are ASCII listings, not tokenized files; use ENTER with the exported LST and SAVE to make a tokenized BAS.

| GOSUB | Purpose | Parameters |
|---|---|---|
| 9000 | Initialize helper | None |
| 9100 | Generic documented SIO read | C command, A AUX1, Z length 1–40 |
| 9200 | Identify | None |
| 9300 | USB state | None |
| 9400 | Built-in C-major scale | None |
| 9500 | Load numbered SD song | A=1–9 |
| 9600 | Start loaded song | None |
| 9700 | Player status | None |
| 9800 | Stop SD player | None |

S=1 means successful transport and expected signature (9100 only checks transport); -1 invalid input; -2 unexpected signature; otherwise OS SIO status. Only read reply bytes when S=1. Response starts at 1568, state at 1572. PLAY reply offsets 4–7: state, error, song, USB. States 0 idle, 1 loading, 2 loaded, 3 playing, 4 done, 5 stopped, 6 error. Poll 9700 until loaded before play. Stop is SD-player stop, not raw MIDI panic. Check identity and capability bits before optional calls (USB $01, SD $08). See [SD protocol](../../docs/sd-midi-player.md), [directory](../../docs/midi-directory.md), [metadata](../../docs/midipico-panel.md).

The helper reserves page six 1536–1607 (code 1536–1549, buffer 1568–1607), writes DCB 768–779, uses global variables C,A,Z,S,MI. AUX2=0. SIO is synchronous; don't call in interrupts or use undocumented/updater commands. A successful reply is not proof of sound. No compatibility with other programs using these addresses assumed.

## Next: raw MIDI and musical utilities (proposed)

Provide Note On/Off, program change, CC, pitch bend, panic and input polling. Channel 1–16; notes/velocity/CC/program 0–127; GM display programs 1–128; bend 0–16383 (center 8192). Raw send requires a native firmware transport with bounded queues, flow control, retry deduplication and error/panic handling; share input design with [MIDIMON](../../docs/midimon-roadmap.md). No new command IDs assigned. The Pico should schedule timing-sensitive patterns. Examples: chords, scales, drum patterns, joystick instrument, keyboard monitor, game sound effects. THRU off by default. No raw MIDI output or input implemented by this preview.

## Historical concepts to incorporate

The [historical concept integration roadmap](../../docs/historical-concepts.md) links the original projects to proposed BASIC musical helpers, buffered CIO access, recording, phrase editing, storage inspection and graphics utilities. These are independent native implementations planned after transport qualification, not bundled legacy dependencies.

## Other projects worth studying

See [historical and developer references](REFERENCES.md) and [uploaded disk inventory and compatibility matrix](COMPAT.md). Terpin's public-domain assembly driver and tokenized BASIC recorder are the strongest additional API references; no legacy driver is presently compatible without adaptation.

## Verification

Static listing order and length checks only; not executed in emulator or on hardware. Test identity, USB, scale, SD load/play/status/stop and error cases before putting on the working BOOT.ATR. Preserve existing firmware and disk image.

## Terpin native port — planned

[Historical public-domain source and porting notes](reference/terpin/README.md) | [PORT issue #1](https://github.com/royedmund/Atari-XE-Midi-Player/issues/1). Original driver is not compatible with native Pico SIO; do not execute it on the shared bus.

## Resource catalogue

[Collected tools, applications, files and resource catalogue](../../docs/resources.md) — central index of disk filenames, directory inventories, development tools and compatibility tasks.
