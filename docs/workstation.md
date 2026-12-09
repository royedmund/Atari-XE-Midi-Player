# Atari XE MIDI Music Workstation — proposed design

## Inspiration and goal

Brad Stewart's original Atari Music Composer (CXL4007, dated 1979) introduced an accessible keyboard-driven staff editor, reusable phrases, and arrangements for four POKEY voices. Our independent implementation retains this musical workflow, but all audible music (including preview, metronome and percussion) is sent to external General MIDI instruments. POKEY remains in use for SIO, not synthesis. No original cartridge code, graphics or proprietary assets are imported.

- [Original Atari Music Composer and manual](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-music-composer-15784)
- [Atari Music Composer workflow and history](https://atari8.com/software/atari-music-composer)
- [Historical Atari MIDI interfaces](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55)

## User interface (proposal)

A keyboard-first, native Atari blue-screen style application. Start with a text/character-mode file browser, transport and channel mixer, then a phrase editor with note name, octave, duration, velocity and rests, then graphical staff and piano-roll views. Retain a single editable phrase/measure window on the Atari to limit memory consumption. Provide audition, insert/delete, copy, repeat, transpose, quantise, mute/solo, instrument selection, tempo and panic. Eventually offer 16 MIDI channels, 128 GM1 melodic programs and channel 10 percussion; track and phrase counts are separate from channels and depend on memory limits. Actual simultaneous polyphony is synthesiser dependent. Begin with the 64 KiB 65XE baseline; 130XE extended memory is optional. PAL/NTSC must not change musical timing.

## Architecture

Atari 6502 application -> OS SIO -> Pico 2 -> native USB MIDI host -> LEKATO -> Roland SC-55 (GM1). One Pico firmware also handles ATR disks and FAT32 SD storage. Core 0 owns SIO and filesystem, core 1 owns scheduling and USB. The Atari edits notes and arrangement; Pico schedules precise timestamped events independently of screen redraws and SIO jitter. Maintain bounded queues and explicit buffer ownership. Preview uses the same engine; avoid stuck notes on stop, seek, disconnect or mode change. Protect drum-channel program semantics and leave all POKEY audio silent during normal music operation while preserving SIO.

## Data model (proposed)

A project has tempo, time signature, tracks, reusable phrases, and arrangement references (phrase ID, start tick, repeat count, transpose). Notes carry pitch, start tick, duration, velocity; allow chords by overlapping notes. Track metadata includes channel, GM program, volume, pan and mute/solo. Use integer ticks (initially propose 96 PPQN); preserve imported SMF timing through conversion or retain original division for playback. Store project/edit data separately from exported .MID to preserve reusable phrases. Standard MIDI File format 0 and 1 playback first; format 1 export for editable multitrack work. Never silently discard unsupported imported events. Use the existing bounded playback buffer (128 KiB provisional) and a paged editor rather than loading whole songs into Atari RAM. Save directly to FAT32 via validated project/file IDs once safe write support exists; initial read-only ATR milestone remains unchanged.

## Delivery sequence

1. Validate the existing SIO diagnostic, SD FAT32 and read-only ATR boot.
2. Integrate the native Pico MIDI host, play/stop/panic and direct SD SMF playback.
3. Build Atari MIDIPLAY.XEX: browser, transport, status, channel/GM instrument view.
4. Add a compact step-entry phrase editor, audition, arrangement/repeat/transpose and playback; extend the private SIO protocol with versioned, bounded editing/preview commands after diagnostic validation.
5. Implement safe project save/load and SMF export, then graphical staff, piano roll and mixer.
6. Optional later MIDI IN from a keyboard (e.g. Roland GAIA SH-01), recording, quantisation, visualiser and 130XE optimisations.

No composer features or new protocol commands are implemented by this document. Device address, wire protocol, buffer sizes, UI and editor representation remain subject to testing. Keep native USB host rather than introducing an additional microcontroller or LCD.
