# MIDI programming and workstation research

Reference only; the explicitly public-domain Terpin assembly is archived for study. No third-party binaries or music imported. Verify licences before reuse.

- [Christopher Terpin's Homemade MIDI Interface, 1991](https://atari8.com/hardware/diy-midi-interface): especially relevant; Atari BASIC USR interface to a machine-code driver. [Original part 1](https://usenet.trashworldnews.com/?thread=433476), [part 2 with driver and BASIC examples](https://usenet.trashworldnews.com/?thread=433457). Study programmer-facing API, not legacy electrical timing.
- [MIDI Music System / MIDIMax review](https://www.atarimagazines.com/v8n1/midimaxreview.php): Lee Actor and Gary Levenberg's historical music editing approach; supplied ATR has executable/help/music, not identified BASIC source.
- [AtariBits MIDI software collection](https://ataribits.weebly.com/midi.html): Radek Sterba's MPE MIDI Pattern Editor and other Atari 8-bit software; study pattern entry and sequencing.
- [Atarimania MIDI FAQ](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55): MIDI Master by 2 Bit Systems (sequencer, patch editors), MIDITrack II/III, Maciej Sygit's MIDI Sequencer, Ireneusz Kuczek's Recorder MIDI and MIDI-Play; useful feature and file-format research.
- [MidiJoy](https://github.com/fredlcore/midijoy): Atari application examples and live input/recording; joystick interface and POKEY sound, unlike our external GM output.
- [MIDIMuse/MIDIMON](https://github.com/ivop/midimuse/tree/master/software/midimon): CIO M: interface and monitor; public-domain main source, check individual assets.
- [MIDICar Player](https://github.com/GSoftwareDevelopment/MIDICar-Player): native driver design and UI.
- [RASTER Music Tracker](https://github.com/raster-atari-org/RASTER-Music-Tracker): POKEY tracker/editor workflow, not native external MIDI output.
- [David Snow's Atari MIDI programs](https://davidsnowmusic.org/atari_midi_programs.html): ST/Falcon algorithmic music and rhythm tools; inspiration only, not XE-compatible code.
- [De Re Atari SIO programming](https://www.atariarchives.org/dere/displayfile.php?file=chapter8%2FCH8PRG6.SRC): existing project reference for the OS SIO interface.

Prioritize Terpin for BASIC programming, MIDIMON for live input, MPE for pattern editing and MMS for phrase-oriented composition.

## Additional uploaded Atari disk projects

See [disk inventory and compatibility matrix](COMPAT.md) for source findings, density limitations and porting priorities. The Terpin disk contains explicitly public-domain MIDI.ASM and a tokenized MIDI.BAS recorder; the latter's licence remains unverified. Also includes MIDITrack III, Track Stripper, MIDI Master, MIDI Sequencer, MPE and historical interface artwork. These are research candidates, not claims of current native compatibility.

- [MIDI-SIO](https://github.com/GSoftwareDevelopment/MIDI-SIO) — MIDIMATE/MIDIBox transport reference.
- [MyTek SIO2MIDI](https://ataribits.weebly.com/midi.html) — legacy interface reference.
- [Native MIDIMON development](https://github.com/royedmund/Atari-XE-Midi-Player/tree/midimon-v040) — experimental input transport.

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
