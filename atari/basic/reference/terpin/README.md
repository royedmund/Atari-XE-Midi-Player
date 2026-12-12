# Christopher Terpin — Atari MIDI Interface (1989/1991)

**Status: PORT REQUIRED — historical reference only.** See [porting issue #1](https://github.com/royedmund/Atari-XE-Midi-Player/issues/1).

Original author Christopher Terpin, created June 1989 and revised March 1991. The assembly listing explicitly declares itself public domain (lines 0130–0190). Thank you to Christopher for sharing the source.

[MIDI.ASM](MIDI.ASM) is the exact original 12,026-byte ATASCII file extracted from the user-supplied Homemade MIDI Interface ATR (97 DOS sectors). SHA-256: 0c0b61c6d557f3903611d3ac4dee0e934497c6c6788c42e34463bd14740476d5. Git blob SHA-1: 4ec5d874891a4e361600bdf75ca06533c40cc440. Original line terminators $9B and embedded $90 byte are preserved; use an ATASCII-aware editor. To obtain a readable UTF-8 study copy locally (not a buildable port), run from the repo root:

    python -c "from pathlib import Path; p=Path('atari/basic/reference/terpin/MIDI.ASM'); p.with_suffix('.txt').write_text(p.read_bytes().decode('latin-1').replace(chr(155),chr(10)).replace(chr(144),'[$90]'),encoding='utf-8')"

The same disk contains MIDI.BAS (5443 bytes, tokenized BASIC recorder) and MIDIHW.TXT (3243 bytes, hardware article). Their independent redistribution terms have not been established, so neither is included. No original binaries or disk images are included.

## Original API

USR(39168,ASC("I")) installs V:; C restores normal serial I/O; R takes a recording buffer address; P takes start/end playback addresses. The CIO V: handler implements PUT; GET/status/special entries are not implemented. The original controls POKEY serial registers and interrupt vectors directly and uses $FF as a timing marker. Do not load or execute it against the Pico shared SIO bus. Its memory placement, bounds checks and timing assumptions are not suitable as-is.

## Native port plan

- Preserve source unchanged and implement a separate native driver using OS SIOV and the versioned Pico protocol at $6D/unit 1.
- Design native M: OPEN/CLOSE/PUT/GET/STATUS and explicit flush semantics; do not claim original V: or legacy M: compatibility. Negotiate capabilities and keep raw MIDI sessions separate from disk/player/updater. Use bounded buffers, retry-safe batching and flow control; never call SIO from IRQ.
- Coordinate send/receive with MIDIMON input development. Pico core 1 owns USB and timestamps; core 0 serves SIO/storage. Implement error reporting, overflow, all-notes-off/panic and disconnect handling.
- Write original BASIC demos and recorder, then recording/playback, load/save, overdub and SMF export. Keep GOSUB toolkit available.
- Validate emulator and physical XEGS with note on/off, channel messages, input, queue limits, abort, repeated open/close, disk access and existing player/update regression. No firmware or BOOT.ATR changes in this archival commit.

Sources: [historical interface](https://atari8.com/hardware/diy-midi-interface), [BASIC toolkit](../../README.md), [compatibility research](../../COMPAT.md), [MIDIMON roadmap](../../../../docs/midimon-roadmap.md).
