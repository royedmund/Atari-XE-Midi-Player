# MiDi PICO Player — V0.3.8 segmented-meter checkpoint

Based on GSD&PARciO; original [MIDICar Player](https://github.com/GSoftwareDevelopment/MIDICar-Player) (MIT, GSoftDev 2021–2022). The separately delivered MIDIPICO-METER-source.zip contains the Atari-side generator, original-derived artwork/glyphs, licence, disk insertion utility and mocked 6502 tests. The repository currently records the firmware source and checkpoint; the separately delivered Atari source archive has not yet been imported.

## Hardware and build evidence

Operator's photograph shows revised MiDi PICO Player branding, SONG4.MID in PLAYING state, USB 002 and active cyan/pink segmented meters on the XEGS CRT. This establishes display and reported player status, not audible playback quality, exact installed version or cold-boot persistence. RP2350 build 86/86 succeeded with SDK 2.3.0, pico2, Release, ARM Secure, TBYB not bought; picotool hash verified, ROM version 0.776 (application candidate 0.3.8). Build date Dec 13 2026. Hash 5129F08ACF3D033C8F2333DF23CCB402D29F1D95760E4034092BD8341E15E23D. The package/install and explicit version identification output have not been supplied.

## Protocol

Capability $40 selects V ($56), 56-byte read, device $6D unit 1 AUX=0. TRK! / state / error / slot / USB / sixteen triples note, velocity, sequence. Atomic per-channel peak latches record the strongest successfully transmitted nonzero Note On since the preceding V read; equal peaks prefer latest. All-zero triple = no new event. V is destructive; a lost reply can lose one interval. Legacy T ($54) stays non-destructive. No changes to SMF timing, USB host, disk access or updater. Source based on e8dbc9d; operator's unrelated sio_test.c and player-demo/ changes are not included.

## Next

Continuous rules, decimal labels, original-style status/counter and file browser; add negotiated metadata for elapsed/total duration and MIDI instrument names. Retain V0.3.8 as fallback, no unnecessary USB host rewrite. Verify audio, USB disconnect/stop, DOS XE and cold boot. Do not overwrite original ATR backups or distribute DOS XE binaries in the repository.
