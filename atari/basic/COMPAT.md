# Atari MIDI software — compatibility and disk research

Reviewed 13 December 2026 AEDT. Eight supplied ATRs, plus the original MIDI Music System ATR; the two MMS images are byte-identical (SHA-256 6ed82a6f0f4bf5450c37a1ca5af43ee1e5c2fb7b636887aa714076c3057a95ff). Read ATR headers and DOS-style directory sectors 361–368; extracted selected files using sector chains. This is source/file inspection, not emulator execution or hardware validation. No disk images, binaries or music files are redistributed. Terpin's explicitly public-domain assembly is archived separately.

| Supplied disk | Observed files / evidence | Candidate use |
|---|---|---|
| Home Made Midi Interface | MIDIHW.TXT, MIDI.BAS (tokenized, 5443 bytes), MIDI.ASM (12026 bytes) | Highest priority: BASIC-facing recorder/driver design |
| Midi Track III Track Stripper -basic | HOOK.BAS (tokenized, 9827 bytes), RAMDISK.COM, AUTORUN.SYS | Track/sector extraction research; attribution Charles Faris; verify actual logic, formats and rights |
| Midi Music System -basic | AUTORUN.SYS, 12 HLP files, MAPLE.MUS, BEE.MUS, VALKYRIE.MUS, DOS.SYS, DUP.SYS | Phrase editing, channel/voice assignment, tempo, composition UI; no separately named BASIC listing |
| Midi Pattern Editor 2.3 | MPE2V3.COM, MIDITSO1.COM, MIDITSO2.COM, CAP and MPE examples | Pattern sequencing and format research |
| Midi Sequencer | SEQ.COM, ZLACZE.PIC, FCOPY.COM, SEQ examples | Sequencing and file-format research |
| Midi Master | MPLAY, APLAY, DXV, CZV, SPLIT, SEQ, DX7V, MASTER and AMS/MC/CZ/DX/SEQ data files | Sequencing, keyboard splitting and synth patch tools; verify each format |
| Midi Interface | MIDICOMP.PIC, MIDIPCB.PIC, PICLOADA, FIG1–3.PIC, DISPLAY.TXT and other pictures | Historical interface artwork; DISPLAY.TXT concerns extended RAM bank display, not MIDI |
| Midi Track III | Bootable-looking nonstandard boot data; DOS directory sectors do not contain a recognizable DOS 2-style directory | Investigate in Altirra with a read-only copy; filesystem and executable not identified |

The 90 KB images are 720 x 128-byte sectors; MIDI Pattern Editor and MIDI Sequencer are 1040 x 128-byte sectors (enhanced density). The current Pico fixed single-density disk implementation cannot be assumed to mount enhanced-density images. DOS-style directory inspection is not validation of all file chains or bootability. Use copies and emulator before testing on physical Atari.

## Christopher Terpin — original BASIC-facing MIDI driver

The supplied MIDIHW.TXT identifies the original March 1991 Usenet posting. MIDI.ASM identifies Christopher Terpin (1989, revised 1991) and explicitly declares the assembly source public domain. MIDI.BAS contains recorder menu strings and embedded machine-code DATA. Its separate licence was not established.

The assembly documents a USR entry at 39168 ($9900), with commands I (install V: CIO handler), C (restore normal serial I/O), R (record to buffer), P (play buffer). BASIC writes MIDI via PUT on an open V: channel. Its direct POKEY registers and serial interrupt handling are specific to that original interface, not the Pico protocol. Do not execute its raw serial driver against a live shared SIO bus. Retain attribution if adapting public-domain source; do not infer permission for the entire disk. The original assembly is now preserved in [reference/terpin](reference/terpin/README.md).

For our own API: keep GOSUB transport available, then consider a separate native CIO handler for BASIC OPEN/PUT/GET and a safe buffered USR interface. Negotiate device capabilities, bound buffers, serialize SIO access, expose queue/overflow status, keep timing on the Pico and preserve disk/update operations. No assignment of new device IDs or command bytes in this checkpoint.

## Compatibility categories

| Project / family | Current relation to PicoSIO |
|---|---|
| Native BASIC toolkit, native MiDi PICO Player | Existing private SIO read/player protocol; toolkit itself still needs hardware tests |
| MIDICar Player | Native SD driver prototype, existing project checkpoint; original MIDIMATE bundle not confirmed compatible |
| MIDIMuse/MIDIMON | Native input adaptation in experimental midimon-v040 branch; original M: handler requires legacy transport |
| Terpin recorder, MIDI Music System, MIDITrack III, Track Stripper, MIDI Master, MIDI Sequencer, MPE | Atari 8-bit research/porting candidates; exact original hardware or file API must be established per program; none verified on PicoSIO |
| MIDI-SIO / MyTek SIO2MIDI | Driver/electrical compatibility references; original legacy mode not implemented |
| MidiJoy / RASTER Music Tracker | Inspiration for performance and UI, not native Pico MIDI protocol |
| David Snow Atari ST/Falcon programs | Algorithmic composition reference only, different computer platform |

Next: inspect Terpin's public-domain assembly API and tokenized BASIC recorder further; design native send/receive shared with MIDIMON. Investigate HOOK.BAS and MIDITrack III file layout, then pattern and sequencer import. Keep existing working firmware unchanged until bench tests. See [BASIC toolkit](README.md), [project links](REFERENCES.md), [MIDIMON roadmap](../../docs/midimon-roadmap.md), [compatibility checkpoint](../../docs/picosio-midi-compatibility.md).


## Terpin native port — planned

[Historical public-domain source and porting notes](reference/terpin/README.md) | [PORT issue #1](https://github.com/royedmund/Atari-XE-Midi-Player/issues/1). Original driver is not compatible with native Pico SIO; do not execute it on the shared bus.

## MIDI Sequencer V1.15 — deferred port

[Research and preservation notes](reference/midiseq/README.md) | [PORT #2](https://github.com/royedmund/Atari-XE-Midi-Player/issues/2) | [SEQ2MID research #3](https://github.com/royedmund/Atari-XE-Midi-Player/issues/3). Native raw MIDI transport is a prerequisite; original executable and music are not redistributed.

## Resource catalogue

[Collected tools, applications, files and resource catalogue](../../docs/resources.md) — central index of disk filenames, directory inventories, development tools and compatibility tasks.

## MIDITrack III Track Stripper and Builder

[Charles Faris — decoded BASIC and preliminary disk format findings](reference/mt3strip/README.md). Read-only MT3 extraction/conversion candidate; original application uses ordinary raw disk SIO, not MIDI output. No port or converter implemented.

## MIDI Master — research candidate

[Application inventory, disk integrity findings and porting opportunities](reference/midimaster/README.md). The earlier two copies show systematic sector corruption; replacement MIDI Master(2).atr passes all eight application XEX structure checks. Runtime validation remains pending. [Atarimania original title entry](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-midi-master-18625). [Page 6 operating guide](https://www.page6.org/pd_lib/page6/pd_midimaster.htm) provides a valuable historical design reference.

[MIDI Master II (1992)](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-midi-master-ii-41079) is a later release. Supplied image differs from the intact MIDI Master only at ATR header offset 15; all 23 files identical. See [comparison and licensing notes](reference/midimaster/README.md). No separate port necessary for these copies.

## MIDI interface artwork (1991)

[Disk inventory, decoded artwork findings and BASIC graphics loader](reference/midiinterface/README.md). Hardware reference, not a verified legacy driver or native Pico port.
