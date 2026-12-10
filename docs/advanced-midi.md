# Advanced Pico 2 MIDI compatibility and player porting — proposal

## Goal

A single RP2350 firmware combines the existing private SIO protocol, virtual ATR drives and SD storage with native USB MIDI hosting and a separately validated legacy MIDIMATE mode. Atari 65XE (64 KiB) first; 130XE and XL, PAL and NTSC later. External instruments provide all musical audio (Roland SC-55 GM1 and GAIA SH-01 input). No additional microcontroller is planned.

## Reference implementations and permissions

- [MyTek AtariBits MIDI](https://ataribits.weebly.com/midi.html) and [The Brewing Academy](https://thebrewingacademy.com/products/midi-for-your-atari-8-bit-400-800-xl-xe-xel-xld): study PIC controller, schematics, timing and mode gating. Original firmware archive has not been inspected; licence and details remain to be verified. Prefer independent behavioural implementation unless porting permission is established.
- [Ivo van Poorten MIDIMON](https://github.com/ivop/midimuse/tree/master/software/midimon): upstream monitor opens CIO M: in concurrent mode and decodes MIDI input, program changes, controllers, pitch bend and real-time messages. The main.s header explicitly places that source in the public domain (2017) and requests credit. Check the embedded handler.mid binary, font, executable and other files separately before redistribution.
- [GSoftwareDevelopment MIDICar Player](https://github.com/GSoftwareDevelopment/MIDICar-Player): MIT licence stated in README (GSoftDev 2021–2022). Preserve the upstream copyright and complete licence notice for any reused source; verify separately sourced assets. MAD Pascal and MADS. Existing driver uses a jump table, serial output interrupt, FIFO and start/stop routines. MIDIMATE receive stub is not implemented. Driver documentation and source differ in details; follow actual player call sites and source when establishing ABI.
- [MidiJoy](https://github.com/fredlcore/midijoy): real-time recording, playback and graphics/timing reference only. Joystick-port/POKEY audio architecture is not our design. No reuse without permission review.

No external source, binaries or assets are imported by this proposal.

## Legacy mode

Investigate 31,250 bit/s MIDI transfer and the external POKEY serial clock (SIO pin 1); confirm exact clock waveform/rate and electrical requirements against the reference circuit. The upstream MIDICar MIDIMATE driver asserts both MOTOR and /COMMAND during serial operation; mode detection cannot rely on MOTOR alone. Use protected inputs and a disable-capable clock output; release shared lines on reset, exit and unexpected traffic. Do not activate legacy mode from ordinary disk/cassette operations. Do not promise concurrent disk SIO in legacy mode. Validate switching, timeout recovery, clock and serial timing with a scope before attaching other peripherals. Core 0 owns bus arbitration and storage; core 1 owns native USB MIDI and scheduling. Use bounded queues, explicit ownership and overrun counters. Preserve legacy byte order and running status, including interleaved real-time bytes. Validate SysEx, clock and note-off; avoid stuck notes on stop/reset/disconnect.

## Native MIDICar driver and player extension

Start with the existing unmodified MIDIMATE driver as a compatibility test. Then design an independent PicoMIDI.a65 driver against the actual MIDICar ABI and our versioned native SIO protocol. Study the [driver concept](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/doc/general%20driver%20concept.md) and [MIDIMATE source](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/drvs/MIDIMate.a65). Implement detection, startup, bounded send queue, flush and shutdown; receive support is a later explicit capability. The driver must restore vectors and hardware state, and must not block in interrupt handlers. Native SIO transactions require safe foreground scheduling; batch events where appropriate and report queue state.

A byte-output driver alone does not remove the player's memory limit (upstream estimates 29 KiB available for MIDI files on a 64 KiB Atari). Add a separate player-level transport/backend for browsing Pico SD files, selecting by bounded file ID, requesting play/pause/stop/seek/status and retrieving channel activity. Pico handles SMF parsing, tempo map and precise event timing; Atari renders the UI. Use bounded buffers or validated streaming for large files, not unbounded allocation. Maintain original playback mode as fallback and preserve compatibility with the upstream player. Recording, editable projects and SMF export remain workstation milestones. No proposed protocol commands are implemented by this document.

## Validation sequence

1. Preserve baseline MIDITEST.XEX diagnostic and validate safe SIO, FAT32 and read-only ATR boot.
2. Bench-test legacy clock and bus gating independently; verify normal SIO is unaffected when legacy mode is disabled.
3. Bring up native USB MIDI and bridge legacy byte streams; run upstream MIDIMON unmodified for incoming notes, controllers, clock and SysEx. Use a separate transmit test and MIDICar for outgoing data.
4. Run original MIDICar with MIDIMATE driver; verify playback, stop, reset, recovery and PAL/NTSC.
5. Prototype native Pico driver with bounded queues and safe foreground SIO.
6. Extend player for direct SD playback, compare native and legacy timing, verify files exceeding Atari RAM where the Pico implementation supports them.
7. Integrate recording, tracker, piano roll and visualiser using the common engine; maintain disk-access and gaming modes as separately tested capabilities.

Hardware, clock generation, legacy compatibility, native player driver and all advanced functionality are unimplemented and untested. This plan does not replace the existing diagnostic or storage milestones.
