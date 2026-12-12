# Atari MIDI interface artwork (1991) and Atari Artist loader

Status: **HARDWARE REFERENCE / GRAPHICS TOOL RESEARCH**. No original assets redistributed; permissions not established.

User-supplied Midi Interface(1).atr is an exact duplicate of the earlier Midi Interface.atr: 92176 bytes, 720 x 128-byte sectors, SHA-256 cf8a008c5f3066d704169d145d42a193fb0ffd4206de01e5dd68a74ff2d8e7c7. All 11 DOS directory entries extracted, with sector chain counts and file numbers verified.

| File | Bytes | Findings |
|---|---:|---|
| MIDICOMP.PIC | 4417 | Atari 8-bit MIDI IN/OUT component overlay, marked SAD (C) 1991 |
| MIDIPCB.PIC | 2520 | Matching 60 x 50 mm PCB foil artwork |
| PICLOADA | 2595 | Tokenized Atari BASIC Atari Artist Picture Loader, Version II Machine Code; embedded title credits Paul Lay 24/7/85 and modification by Alan Stratton |
| FIG1.PIC | 2109 | RAM bank display PCB |
| FIG2.PIC | 2317 | RAM bank display component overlay |
| FIG3.PIC | 1189 | RAM bank display symbol legend |
| DISPLAY.TXT | 6121 | Extended RAM Bank Number Display by Alan Stratton, for 130XE/RAMBO XL/320XE |
| INDICAT.PIC | 7680 | Raw screen-size picture, not decoded in this audit |
| DIS320.PIC | 7680 | Raw screen-size picture, not decoded in this audit |
| DOS.SYS | 4625 | DOS |
| DUP.SYS | 5126 | DOS utilities |

All five compressed PIC files have FF 80 C9 C7 signature and 26-byte Koala MicroIllustrator header, 40 bytes x 192 rows, ANTIC mode E. Independently decoded using run/literal compression; each produced exactly 7680 screen bytes and consumed its full file. MIDICOMP, MIDIPCB and FIG3 use column order; FIG1 and FIG2 row order. Grayscale previews MIDICOMP-decoded.png and MIDIPCB-decoded.png were supplied to the user in chat; they are not tracked in Git. The artwork shows optoisolated MIDI input and buffered output, an Atari serial interface connector and component references. It is a historical component overlay, not a validated schematic or safe Pico circuit. Do not infer a legacy protocol, clocking or shared-bus compatibility from the artwork. The SAD credit is preserved as printed; the MIDI artwork author's full identity is unconfirmed.

PICLOADA contains embedded machine-code DATA, compact picture loading and disk directory prompts. Useful inspiration for an independent native BASIC graphics loader, splash screens and help diagrams. Not MIDI communication code; no full detokenization or execution performed. DISPLAY.TXT/FIG1-3 are unrelated to MIDI, but useful for future 130XE extended-memory research. No new firmware or driver needed from this disk.

References:
- [Koala MicroIllustrator byte layout](https://old-file-viewer.bobpritchett.com/docs/atari-8-bit-picture-format) — used for independent decoding.
- [RECOIL](https://recoil.sourceforge.net/) — alternative retro graphics conversion tool, not used in this inspection.
- [Atarimania Atari MIDI FAQ](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55) — broader interface context; exact design not identified.
- [BASIC toolkit](../../README.md), [compatibility matrix](../../COMPAT.md).
