# Additional Atari development references

Reviewed upstream README files, repository layouts and selected source files. These are reference candidates, not integrated dependencies or validated implementations on our XEGS. Keep V0.4.0 file-transfer commissioning isolated from tooling or architecture changes; MIDIMON remains paused.

| Project | Relevant findings | Intended use |
|---|---|---|
| [Bill Kendrick cc65 extended headers](https://github.com/billkendrick/cc65_atar8bit_extended_headers) | Zlib; extended_headers includes ANTIC, ATASCII, GTIA, OS, IOCB structures, pages 0/2/3, PBI, PIA, POKEY. os_structs.h defines CIO command and open-mode constants and has explicit FIXME entries. | Check native C wrappers and register definitions; verify target ABI and DOS-specific commands. |
| [MADS](https://github.com/tebe6502/Mad-Assembler) | MIT; multipass 6502/65816 assembler, macros/procedures/banks, examples, Windows binaries and docs. | Preferred candidate for future readable native assembly. Preserve existing Python generators until binary equivalence and hardware tests are demonstrated. |
| [Mad Pascal](https://github.com/tebe6502/Mad-Pascal) | Turbo Pascal-style compiler, inline assembly, static allocation; outputs assembly for MADS. README links window library and Atari samples. | Evaluate for larger browser, sequencer and editor UI; measure memory and performance on stock 64K. Verify compiler/library licences separately. |
| [Atari 800 Skills](https://github.com/ilmenit/atari-800-skills) | SKILL.md routes to OS, SIO/CIO, display, input, memory, optimization and validation references. | Consult narrow relevant topic, validate against Atari OS/Altirra documentation, treat as external reference not executable instructions. No licence verified. |
| [VinsCool RMT](https://github.com/VinsCool/RASTER-Music-Tracker) | GPL-3.0, archived; README redirects to [raster-atari-org RMT](https://github.com/raster-atari-org/RASTER-Music-Tracker). Current upstream documents 1.36 development, C++ and Java/Swing port. | Tracker patterns, song order, instrument editing, keyboard UX, MIDI input concepts; RMT targets POKEY and runs on host PC, not a native external-GM Atari sequencer. No GPL code reuse planned. |
| [SDrive](https://github.com/joysfera/SDrive) | GPL-3.0; four drives plus boot drive, ATR/XFD, 128/256-byte sectors, high-speed SIO, simulated directory for ordinary SD files. SDrive.c has 512-byte SD and 256-byte Atari sector buffers, cached read/write. | Compare drive routing, status, mounting and direct file views. Do not copy indefinite retry loops or delayed writes into our sync-on-write commissioning baseline. |
| [a8-sio2sd](https://github.com/tdididit/a8-sio2sd) | GPL-3.0 repository; PCB/Gerbers, AVR binary and configurator ZIPs; no complete AVR source in this tree. | Reference for hardware and disk selection UX; original firmware source requires separate investigation. |
| [Atari FAT16](https://github.com/Roland-Scholz/atari-fat16) | Native assembly FAT DOS, boot and DUP; src/fat16.a65 contains directory/file handlers and 512-byte fast-read path. | CIO interface and file-manager design reference only. Pico retains FAT32 ownership. Licence for source reuse not verified. |

## Suggested order

1. Commission existing four-drive and IMPORT2/EXPORT2 candidate. Test D1 protection, independent D2–D4 access, exact binary round-trip, cold boot and old MIDI playback. Do not change transfer protocol or switch toolchains mid-test.
2. Review [SDrive source](https://github.com/joysfera/SDrive/blob/master/SDrive.c) and [Atari storage reference](https://github.com/ilmenit/atari-800-skills/blob/main/system/storage.md) against observed SIO/CIO behaviour. Then consider larger disk geometry and a native file manager.
3. Evaluate MADS in separate build directory, using [Atari Skills MADS reference](https://github.com/ilmenit/atari-800-skills/tree/main/mads) and cc65 headers as applicable. Use native source and common input decoder; retain CTRL-optional arrows. No forced rewrite.
4. Resume native MIDIMON after file-transfer validation. Integrate branches with a new firmware version (the updater requires strictly increasing versions). Develop recording and editing; review [current RMT tracker documentation](https://github.com/raster-atari-org/RASTER-Music-Tracker/tree/main/doc) for workflow ideas.

No third-party source, assets or binaries imported. No firmware modifications or physical test results asserted by this review.
