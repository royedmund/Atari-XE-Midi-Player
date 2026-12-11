# Atari XE MIDI Player

An experimental combined SIO SD-card disk emulator and General MIDI file player for the Atari 65XE and 130XE (XL compatibility is a future test target), using the Atari Serial Input/Output (SIO) bus and a Raspberry Pi Pico 2.

## Real hardware milestone — 12 December 2026 (AEDT)

The repaired Atari XE successfully identified the Raspberry Pi Pico 2 over its original SIO bus at nominal 19200 baud, using UART0 and a 74HCT244N breadboard interface. After correcting a 3.3 V rail issue, the Atari BASIC diagnostic returned the expected eight-byte signature and SIO status 1.

![Photograph of the successful Atari BASIC SIO test, cropped to the result](docs/images/atari-xe-pico2-sio-success.webp)

```text
SIO STATUS: 1
77 73 68 73 0 1 0 0
TEST COMPLETE
```

See the [commissioning log](docs/sio-commissioning.md), [BASIC test listing](atari/MIDITEST.BAS) and [next USB MIDI scale test](docs/usb-scale-test.md). V0.1 identification and V0.2 native USB MIDI scale playback are both verified on physical hardware.

### First audible USB MIDI playback — V0.2 PASSED

On 12 December 2026 AEDT, the Atari BASIC scale command triggered an audible C-major scale on the Roland SC-55 through the Pico 2 native RP2350 USB host and LEKATO USB MIDI interface. The operator confirmed playback; the SC-55 display showed Piano 1 on MIDI channel 1 with activity, and the subsequent USB state query returned completion.

```text
I: SIO STATUS: 1   77 73 68 73 0 2 1 0
C: SIO STATUS: 1   83 67 65 76 2 0 0 0
U: SIO STATUS: 1   85 83 66 33 3 0 0 0
```

No TinyUSB or SD card is required for this test. See the [V0.2 validation record](docs/usb-scale-test.md#hardware-validation--12-december-2026-aedt). The tested firmware source is preserved at [a886b39](https://github.com/royedmund/Atari-XE-Midi-Player/tree/a886b3922140ee703c8db17e671a5d0f90de2acc/firmware). The next proposed milestone is V0.3 general-purpose MIDI commands from Atari BASIC; no V0.3 code is included in this checkpoint.

## Next test — bootable MicroSD D1: storage

The optional disk firmware and DOS 2.0S boot-image preparation helper are in development; see [boot disk setup](docs/boot-disk.md). The existing V0.2 MIDI baseline remains available. The disk target is uncompiled and untested.

## Long-term goal: MIDI Music Workstation

Inspired by the [original Atari Music Composer](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-music-composer-15784), the project will evolve from a MIDI file player into a keyboard-driven composition and sequencing workstation. All musical sound is produced by external General MIDI instruments; POKEY continues to handle SIO communications only. Phrase-based composition, notation, arrangement, GM instrument selection and Standard MIDI File export are planned. See the [workstation design proposal](docs/workstation.md). Existing hardware and player milestones remain the foundation.

## Architecture

Atari SIO -> Pico 2 dispatcher -> virtual ATR disks on SPI MicroSD and native USB MIDI host -> LEKATO -> Roland SC-55 (GM1).

Core 0 owns the SIO bus and FAT32 filesystem. Core 1 owns MIDI scheduling and native USB host. Load MIDI from SD into a bounded buffer before playback; avoid simultaneous filesystem calls from both cores. Preserve the original block-upload protocol as an optional fallback. One combined firmware is the long-term target. The separate V0.2 native USB MIDI scale target has passed its first real-hardware playback test; SD storage and SMF playback integration are not yet implemented.

See [hardware plan](docs/hardware.md), [storage plan](docs/storage.md), [SIO protocol](docs/sio-protocol.md) and [build instructions](docs/build.md).

Related projects:
- [TRS-80 Model III MIDI Workstation](https://github.com/royedmund/TRS-80-Model-III-Workstation-Midi)
- [DEC AlphaStation OpenVMS MIDI player](https://github.com/royedmund/DEC-AlphaStation-255-VMS-7.3-Serial-Midi-Port)

## Advanced Pico 2 MIDI compatibility (proposed)

One firmware will provide native SIO storage and MIDI services plus an optional legacy MIDIMATE-compatible mode. Study MyTek's PIC controller behaviour, reproduce it independently using RP2350 UART/PIO and safe bus gating, and validate original MIDIMON and MIDICar software before adding a native MIDICar driver. The native driver and player extension should support Pico-side scheduling and direct SD playback without loading entire MIDI files into Atari RAM. Legacy applications retain their existing timing and interfaces; concurrent disk traffic in legacy mode is not assumed safe.

See the [advanced MIDI compatibility and porting plan](docs/advanced-midi.md) for staged development, licensing and validation. These advanced compatibility and porting features are design targets only; they are distinct from the tested native SIO identification and hardware-tested USB scale target.

## Hardware (initial SIO prototype tested)

| Atari SIO pin | Signal (from Atari perspective) | Pico 2 |
|---|---|---|
| 3 | DATA IN | GP0 UART0 TX via non-inverting open-drain/collector interface |
| 5 | DATA OUT | GP1 UART0 RX via appropriate 5V-to-3.3V interface |
| 7 | /COMMAND | GP2 via appropriate 5V-to-3.3V interface |
| 4 or 6 | GND | Common ground |
| 10 | +5V | Leave disconnected during initial tests |

Use an independently powered Pico and USB host supply; do not join unrelated 5V rails. Confirm connector orientation and voltage levels before wiring. The DATA IN driver must release the shared line when idle or when traffic is addressed to other devices. No MAX3232 is required for TTL SIO. Do not use a push-pull TX connection on the shared bus.

## Milestones

1. SIO identification and command-response test — passed with Atari BASIC on real hardware; MIDITEST.XEX remains to be tested.
2. Native RP2350 USB MIDI C-major scale — passed on real hardware, including audible playback and completion status. Next: general-purpose MIDI commands (V0.3, proposed).
3. SPI MicroSD and FAT32 mount; read-only ATR D1: boot, then D1:–D4: selection.
4. Integrate the SMF scheduler and MIDI player.
5. MIDIPLAY.XEX file selection and direct SD playback; retain block upload if useful.
6. Simultaneous disk access and MIDI playback, stop/panic, PAL/NTSC and coexistence.
7. Add controlled write support after validation; optional OLED and visualiser.

## Status

V0.1 SIO identification and V0.2 native USB MIDI scale playback passed on physical Atari XE and Pico 2 hardware using Atari BASIC. The V0.2 build, USB enumeration, command acceptance, completion and audible scale were confirmed during commissioning. The Atari XEX build, long-duration/shared-bus qualification, general-purpose MIDI commands, SD driver, disk emulation and SMF integration remain unverified or unfinished. A standalone read-only ATR geometry helper with unit-test source is present.

## References

### Atari MIDI hardware and software

- [MyTek SIO2MIDI / MIDI XEL II — AtariBits](https://ataribits.weebly.com/midi.html) — primary MIDI hardware inspiration, MIDIMATE compatibility, interface documentation and historical MIDI software. Our aim is a similar SIO MIDI bridge implemented using the Raspberry Pi Pico 2, combined with SD storage and an intelligent MIDI engine.
- [The Brewing Academy — MIDI for your Atari 8-bit](https://thebrewingacademy.com/products/midi-for-your-atari-8-bit-400-800-xl-xe-xel-xld) — commercial examples of MyTek's SIO2MIDI, SIO2MIDI-S2 and MIDI XEL II hardware.
- [MIDIMuse and MIDIMON by Ivo van Poorten](https://github.com/ivop/midimuse/tree/master) — predecessor to SIO2MIDI; hardware schematic, PCB files and Atari assembly diagnostic software.
  - [MIDIMuse schematic](https://github.com/ivop/midimuse/blob/master/hardware/midimuse-schematic.pdf)
  - [MIDIMON source and executable](https://github.com/ivop/midimuse/tree/master/software/midimon) — useful for testing legacy MIDI communications and the Atari CIO `M:` device handler.
- [Atarimania — historical Atari MIDI interfaces](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55) — reference for Hybrid Arts MIDIMATE, MIDIMax, MIDI Master and other interfaces, plus historical sequencers and editors including MIDITrack, MIDI Music System and MPE.
- [MidiJoy by Frederik Holst](https://github.com/fredlcore/midijoy) — Atari and Commodore musical instrument interface using a Teensy and joystick ports. Relevant as a software reference for real-time performance, recording, playback and 6502 timing/UI techniques; unlike MidiJoy, our project uses SIO and external MIDI instruments rather than POKEY audio synthesis.
  - [MidiJoy 2 Atari assembly](https://github.com/fredlcore/midijoy/blob/master/MidiJoy2.asm)
  - [MidiJoy 2 microcontroller firmware](https://github.com/fredlcore/midijoy/blob/master/MidiJoy2.ino)
  - [Vertical blank playback example](https://github.com/fredlcore/midijoy/blob/master/MidiJoy1/MJPVBI.asm)

- [MIDICar Player by GSoftwareDevelopment](https://github.com/GSoftwareDevelopment/MIDICar-Player) — MIT licence stated in the upstream README; MAD Pascal/MADS player with interchangeable PBI/ECI and SIO drivers. Primary candidate for a native Pico 2 driver and direct-SD player extension.
  - [MIDIMATE driver](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/drvs/MIDIMate.a65)
  - [Driver architecture](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/doc/general%20driver%20concept.md)
  - [MIDIBox driver](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/drvs/MIDIBox.a65)
- [MIDIMON main assembly source](https://github.com/ivop/midimuse/blob/master/software/midimon/main.s) — explicitly public domain (2017, Ivo van Poorten); retain credit. Embedded handler and other assets need separate permission checks.

Legacy MIDIMATE compatibility and running the original MIDIMON diagnostic are proposed research and validation targets, not implemented features. Investigate motor-control switching, external POKEY serial clocking and safe coexistence with disk SIO before finalising the interface. These projects are acknowledged as references only; no third-party source or binaries are incorporated by this update. Review applicable permissions before any reuse.

- [MIDI-SIO](https://github.com/GSoftwareDevelopment/MIDI-SIO) — MIDIMate and MIDIBox driver reference.
- [POKEY2MIDI](https://github.com/1ucasvb/pokey2midi) — candidate reference for converting POKEY music to MIDI.
- [Super MidiJoy](https://github.com/gopalmetro/super_midijoy) — user-supplied reference; availability/content not yet verified.

### SIO, storage and Pico hardware

- [A8 Pico SIO by woj76 (GPL-3.0; reference only)](https://github.com/woj76/a8-pico-sio) — primary inspiration for a low-component-count Pico-based SIO peripheral. Its documentation covers Pico 2, UART-based SIO, FAT32 SD storage, ATR/XEX loading and a Schottky diode approach to shared-bus operation.
- [A8 Pico SIO development discussion on AtariAge](https://forums.atariage.com/topic/368839-new-project-pico-based-sio-device/) — author and community discussion of SIO timing, hardware and implementation.

Our initial prototype will omit the display, buttons and cassette/turbo support. The upstream design is a hardware reference, not a validated circuit for this project; retain the existing SIO electrical protection and independent power requirements until the interface has been checked. No upstream source code is being incorporated by this documentation update.

- [SIO2SD hardware](https://sio2sd.org/hardware/index.html)
- [ATR format](https://x868k.com/retro/a8/atr.html)

- [Atari SIO protocol and pinout](https://www.atarimax.com/jindroush.atari.org/asio.html)
- [De Re Atari SIO programming example](https://www.atariarchives.org/dere/displayfile.php?file=chapter8%2FCH8PRG6.SRC)
- [FujiNet device ID documentation](https://fujinet.online/wiki/)
- [Raspberry Pi Pico documentation](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)

### Atari development, emulation and related projects

- [MADS (Mad-Assembler)](https://mads.atari8.info/) — 6502 assembler used by MIDIMON and MIDICar.
- [Mad Pascal](https://github.com/tebe6502/Mad-Pascal) — compiler and libraries used by MIDICar.
- [6502.org tutorials](https://6502.org/tutorials/) — 6502 programming techniques.
- [WUDSN Atari XL/XE tutorials](https://www.wudsn.com/index.php/productions-atari800/tutorials) — native graphics and assembly development.
- [sequeNES](https://github.com/jtfmumm/sequeNES) — 6502 step sequencer and editing ideas; GPL reference only.
- [Atari800 emulator](https://github.com/atari800/atari800) — application and disk-image testing, not a substitute for electrical SIO validation.
- [Altirra emulator and hardware documentation](https://www.virtualdub.org/altirra.html) — POKEY/ANTIC/PIA behaviour and debugging.
- [FujiNet](https://github.com/FujiNetWIFI/fujinet-platformio) — SIO peripheral architecture and coexistence reference.
- [Pico SDK](https://github.com/raspberrypi/pico-sdk) — RP2350 GPIO, UART, PIO, multicore and USB hardware APIs.
- [TRS-80 Orchestra MIDI](https://github.com/royedmund/TRS-80-Model-III-Orchestra-Midi) — related native RP2350 MIDI engine; evaluate protocol and scheduler reuse, not Atari serial electrical assumptions.

External projects are references only unless applicable permissions and integration are reviewed.
