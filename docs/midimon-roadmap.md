# Native MIDIMON — proposed next development milestone

Preserve V0.3.9 and the keyboard-only client revision. Propose V0.4.0 for native live MIDI input, reprioritising the previously planned four-drive storage milestone (deferred, not cancelled). The initial experimental receive transport and raw diagnostic are now on [midimon-v040](https://github.com/royedmund/Atari-XE-Midi-Player/tree/midimon-v040). The graphical monitor and recording remain proposals; physical commissioning is pending.

Reference: [Ivo van Poorten MIDIMON](https://github.com/ivop/midimuse/tree/master/software/midimon), main.s public domain 2017, credit requested. It uses CIO M: with XIO 40 concurrent mode and embeds a legacy handler and custom font. Check separate assets before redistribution. Adapt functionality rather than require legacy MIDI clock hardware. Original MIDIMATE compatibility stays a separate research track.

## Native receive plan

- Existing native USB host exposes otg_has_input and otg_receive (64-byte buffer; success/NAK/fault). The experimental core-1 worker now services opt-in MIDI IN while playback is stopped. First validate LEKATO DIN IN using the M-Audio Axiom 25 MIDI OUT, with MIDI THRU disabled. The Roland GAIA SH-01 will be used later when bench space permits.
- Keep USB controller ownership on core 1, add bounded event queue with monotonic timestamps, cable/CIN/status/data and explicit overflow counters. Validate USB packet boundaries and lengths; decode notes, velocity, CC, program, bend, pressure, realtime and bounded SysEx fragments. Preserve order, do not silently discard overflow.
- Add negotiated batched read command; choose unused capability scheme/command after auditing current dispatcher (I capability byte already $FF). Core 0 serves SIO without blocking USB or overwriting disk/updater state. No new clock lines for native mode. Avoid blocking receives and don't compromise playback timing; simultaneous IN/OUT is a later regression milestone.
- Build MIDIMON.XEX with compact scrolling event list, channel filter, freeze display, event/drop counters and raw hex. Use CTRL-optional - = + * navigation across all views. No firmware or hardware compatibility claims until tested.
- Validate note-on/off, zero-velocity note-on, CC, pitch bend, program, chords, clock, disconnect/reconnect, overflow and existing SD/ATR playback. Then enable explicit software thru (default off), timestamped recording to SD, SMF export, and tracker/piano roll. Larger files and directory hierarchy remain planned. No new source/assets imported in this proposal.
