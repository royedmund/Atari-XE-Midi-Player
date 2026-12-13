# Atari XE MIDI Player

An experimental combined SIO SD-card disk emulator and General MIDI file player for the Atari XE Game System (XEGS, hardware tested), 65XE and 130XE (additional compatibility targets; XL compatibility is a future test target), using the Atari Serial Input/Output (SIO) bus and a Raspberry Pi Pico 2.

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

No TinyUSB or SD card is required for this test. See the [V0.2 validation record](docs/usb-scale-test.md#hardware-validation--12-december-2026-aedt). The tested firmware source is preserved at [a886b39](https://github.com/royedmund/Atari-XE-Midi-Player/tree/a886b3922140ee703c8db17e671a5d0f90de2acc/firmware). The next milestone is V0.3 persistent disk storage; general-purpose MIDI commands are deferred until storage works.

## V0.3 — DOS XE boot verified on physical XEGS

On 12 December 2026 AEDT, the operator compiled and flashed the combined disk/MIDI target, then successfully booted DOS XE V1.00 from BOOT.ATR on FAT32 MicroSD. The supplied bench photograph shows the DOS XE 1988 version 01.00 main menu on a Sony Trinitron. The initial mount failure was isolated by temporary local LED diagnostics (mount failure flashes the LED every 250 ms; success leaves it steady). The exact cause of the initial mount failure was not established. Directory access, BASIC loading and initial writes subsequently passed; see the V0.3.4 milestone below. See [boot disk setup](docs/boot-disk.md) and [session checkpoint](docs/session-checkpoint.md).

## Agreed four-drive layout — V0.4 experimental

| Drive | ATR image | Purpose | Planned access |
|---|---|---|---|
| D1: | BOOT.ATR | DOS XE and system utilities | Read-only by default |
| D2: | DEV.ATR | Development and diagnostics | Read/write |
| D3: | MUSIC.ATR | MIDI files and compositions | Read/write |
| D4: | WORK.ATR | General-purpose writable storage | Read/write |

All four images reside at the FAT32 root. Start with 720 x 128-byte geometry; larger images are a later milestone. Main V0.3.9 implements D1; the experimental [file-transfer-v040 branch](https://github.com/royedmund/Atari-XE-Midi-Player/tree/file-transfer-v040) implements D1–D4 and IMPORT2/EXPORT2, pending hardware validation. Altirra x64 on Windows 11 Pro is the development and ATR preparation environment; use ready-to-run disk images and short physical-hardware tests rather than lengthy manual BASIC entry. See [storage plan](docs/storage.md).

## Atari-initiated firmware updates — V0.3.3 hardware milestone

On 12 December 2026 AEDT, a real Atari XEGS running DOS XE V1.00 updated its Raspberry Pi Pico 2 from V0.3.2 to V0.3.3 using the original SIO bus and a FAT32 MicroSD update package. PICOUPD.XEX checked the package, programmed the inactive A/B partition, verified readback and requested reboot. The Atari subsequently identified V0.3.3, rejected the same package (error 003), and the operator confirmed a successful cold boot. The USB MIDI OTG cable remained connected throughout the Atari-controlled update.

**Special thanks to [Troy Schrapel (visrealm)](https://github.com/visrealm) and his [PICO9918 project](https://github.com/visrealm/pico9918).** Troy's excellent retrocomputer-hosted firmware update process, demonstrated by the PICO9918 Configurator, was the direct inspiration for this feature. Thank you, Troy, for sharing your work with the retrocomputing community. Our implementation uses Atari SIO and a MicroSD package rather than the PICO9918 VDP interface; the RP2350 A/B boot mechanism is based on Raspberry Pi's SDK and documentation.

See [firmware update procedure and commissioning record](docs/firmware-update.md). One-time BOOTSEL provisioning is required; the initial V0.3.2 image must not be a trial image. Subsequent trial updates use TBYB. Combined MIDI playback subsequently passed; see the V0.3.4 milestone below. Controlled rollback/recovery remains untested. A/B does not imply that the previous image stays bootable after trial acceptance.

## V0.3.4 — writable ATR hardware milestone (12 December 2026 AEDT)

V0.3.3 combined MIDI regression passed on the physical XEGS: SIO identification 77 73 68 73 0 3 7 3, initial USB_WAIT, audible C-major playback after reconnecting the LEKATO USB device, and final USB_DONE response 85 83 66 33 3 0 0 0 (SIO status 1). DOS XE directory access and BASIC ENTER from the repaired ATASCII listing passed. Under read-only V0.3.3, SAVE returned error 144.

V0.3.4 was compiled with ATARI_DISK_WRITE=ON, ATARI_UPDATE_FLASH=ON and ATARI_UPDATE_TBYB=ON. The operator used the SD update workflow and then demonstrated ENTER "D1:MIDITEST.LST", SAVE "D1:MIDITEST.BAS", LIST, NEW and LOAD "D1:MIDITEST.BAS" without errors. Initial writable ATR operation is hardware-confirmed. The second firmware update is operator-reported and consistent with the change in write behaviour; explicit version identification and physical slot verification remain pending. Cold-boot saved-file persistence, LIST to disk, V0.3.4 MIDI regression and failed-trial recovery remain to be tested.

## V0.3.5 — direct MicroSD MIDI player (experimental)

An optional firmware player and Atari BASIC control menu are now in source. Copy ordinary SMF files directly into the FAT32 MIDI folder as SONG1.MID through SONG9.MID; no MIDI ATR image is needed. The Pico loads and schedules the music and the Atari controls playback over SIO. See [build and commissioning instructions](docs/sd-midi-player.md). The new player is not yet compiled or tested on hardware. Establish this basic player first, then investigate MIDIMON and MIDICar compatibility.

## V0.3.6 — MIDI folder listing (experimental)

A new BASIC directory menu reads a bounded FAT32 MIDI folder snapshot directly from the Pico and selects songs by number. No SONGn.MID renaming is required; the existing numbered player stays compatible. Inspired by Pajero/Madteam's SIO2SD Configurator; no upstream code or binaries imported. See [directory build and commissioning](docs/midi-directory.md). Hardware testing remains pending.

## V0.3.7 — Native Atari tracker hardware milestone

The operator's real XEGS photograph shows SONG4.MID in PLAYING state, USB state 2, live sampled MIDI note history and velocity bars. Preserve the working native player and firmware before adding legacy compatibility. See [native tracker](docs/native-tracker.md).

## PicoSIO MIDI compatibility — first implementation checkpoint

A standalone MIDI serial/USB event codec and host tests now provide the foundation for native MIDICar and legacy MIDIMATE support. Sanitized regression and deterministic stress tests passed. The codec is not yet connected to firmware dispatch, and neither legacy hardware emulation nor a native MIDICar driver has been validated. See [compatibility checkpoint](docs/picosio-midi-compatibility.md) for source findings, proposed transport and electrical safeguards.

## Native MIDICar SD port — first driver checkpoint

The original MIDICar MIDIMATE bundle launches on XEGS/DOS XE but reports I/O error 97 and 0KB. A separate 461-byte OS-on SD driver and experimental MAD Pascal backend now use the existing Pico directory/playback protocol. The driver passed host-side mocked execution tests; actual MIDICar UI integration and legacy emulation remain pending. See [DOS and native SD port checkpoint](docs/midicar-sd-port.md).

## MiDi PICO Player — V0.3.8 display milestone

The operator's XEGS photograph shows the rebranded MiDi PICO Player with original-style segmented 16-channel meters, SONG4.MID PLAYING and USB 002. The RP2350 V0.3.8 candidate compiled and its image hash was verified; exact installed version, audible regression and cold boot remain to be confirmed. The new V peak-telemetry command retains legacy T compatibility. See [meter checkpoint](docs/midipico-meter.md).

## MiDi PICO Player — V0.3.9 real-hardware panel milestone

The physical Atari XEGS and Sony Trinitron now display the original-style segmented meters, continuous rules, decimal channel labels, status/counter panel, elapsed and total duration, progress bar and General MIDI instrument label. In the first photograph, SONG2.MID reports PLAYING, USB 002, elapsed 00:36 / 02:43 and CH 01 ACOUSTIC GRAND PIANO. The metadata display confirms the new M protocol is responding; the exact installed version, independent audio/timing regression and cold boot still require explicit verification.

See [V0.3.9 hardware checkpoint and protocol](docs/midipico-panel.md). The firmware candidate from panel-v039 is now integrated on main; the V0.3.8 checkpoint remains in history. Based on [GSD&PARciO's original MIDICar Player](https://github.com/GSoftwareDevelopment/MIDICar-Player).

## Single-key keyboard navigation — V0.3.9 Atari client revision

The four physical cursor keys work without CTRL: `-` up, `=` down, `+` left and `*` right. CTRL combinations remain aliases. This applies to all future menus and navigation hierarchies. The delivered executable rebuilt byte-for-byte and passed mocked 6502 regressions; physical keyboard repeat remains to be checked. No firmware update required. See [navigation convention](docs/navigation.md).

## Proposed next milestone — native MIDIMON

Prioritise live USB MIDI input and a native Atari monitor before composition/recording; see [MIDIMON proposal](docs/midimon-roadmap.md). The proposed V0.4.0 designation would reprioritise the earlier V0.4 four-drive storage milestone, not remove it. An experimental monitor is implemented on midimon-v040, paused pending file-transfer commissioning.

## MiDi PICO BASIC developer toolkit

Original reusable Atari BASIC SIO routines, scale and SD player examples, and ATASCII exporter. See [BASIC programming resources](atari/basic/README.md) and [MIDI project research](atari/basic/REFERENCES.md). Preview source, not yet hardware-tested; raw MIDI send/input planned. No firmware changes.

## Long-term goal: MIDI Music Workstation

Inspired by the [original Atari Music Composer](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-music-composer-15784), the project will evolve from a MIDI file player into a keyboard-driven composition and sequencing workstation. All musical sound is produced by external General MIDI instruments; POKEY continues to handle SIO communications only. Phrase-based composition, notation, arrangement, GM instrument selection and Standard MIDI File export are planned. See the [workstation design proposal](docs/workstation.md). Existing hardware and player milestones remain the foundation. The [historical concept integration roadmap](docs/historical-concepts.md) maps useful ideas from other Atari MIDI projects into our own native applications.

## Architecture

Atari SIO -> Pico 2 dispatcher -> virtual ATR disks on SPI MicroSD and native USB MIDI host -> LEKATO -> Roland SC-55 (GM1).

Core 0 owns the SIO bus and FAT32 filesystem. Core 1 owns MIDI scheduling and native USB host. Load MIDI from SD into a bounded buffer before playback; avoid simultaneous filesystem calls from both cores. Preserve the original block-upload protocol as an optional fallback. One combined firmware now provides virtual disk access, firmware updates and the native USB MIDI scale diagnostic. The separate V0.2 native USB MIDI scale target has passed its first real-hardware playback test; V0.3 fixed single-density D1: boot has passed on physical hardware; V0.3.3 combined MIDI regression and V0.3.4 initial SAVE/LOAD passed; cold-boot file persistence and SMF integration remain open.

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

| Version | Objective | Status |
|---|---|---|
| V0.1 | SIO identification | Hardware pass |
| V0.2 | Native USB MIDI C-major scale | Hardware and audible playback pass |
| V0.3 | Boot DOS XE from ATR on MicroSD | Hardware boot pass |
| V0.3.1 | Writable ATR experiments | Deferred |
| V0.3.2 | Non-trial A/B baseline and Atari updater | Hardware boot pass |
| V0.3.3 | SD firmware update, cold boot and MIDI regression | Hardware pass |
| V0.3.4 | Second SD update and writable D1 ATR | SAVE/LOAD pass; version and cold-boot persistence pending |
| V0.3.5 | Basic direct-SD MIDI player, remaining storage tests | Experimental source |
| V0.4 | Four mounted virtual drives D1:–D4: | Planned |
| V0.4.1 | Larger ATR geometries | Proposed |
| V0.5 | General-purpose MIDI commands from Atari BASIC | Planned |
| V0.6 | Direct MIDI playback from MicroSD and MIDICar driver | Planned |
| V0.7 | Bidirectional MIDI and recording | Planned |
| V1.0 | MIDI composition workstation | Planned |

Further goals include shared-bus qualification, legacy MIDI compatibility, higher-speed SIO and additional ATR geometries. The order may change as hardware tests dictate.

## Status

V0.1 identification, V0.2 audible USB MIDI scale, V0.3 DOS XE boot and V0.3.2 to V0.3.3 Atari-controlled firmware update are hardware-confirmed. V0.3.3 cold boot and duplicate-version rejection passed. V0.3.3 MIDI regression and initial V0.3.4 writable ATR SAVE/LOAD passed. Explicit V0.3.4 identification, cold-boot saved-file persistence, V0.3.4 MIDI regression, failed-trial recovery, long-duration/shared-bus qualification, multi-drive support and SMF integration remain unverified. The checked-in C updater client is an earlier read-only prototype; the tested PICOUPD.XEX was built separately. See the [session checkpoint](docs/session-checkpoint.md).

## References

[Collected tools, applications, files and resource catalogue](docs/resources.md) — consolidated index of gathered disks, checksums, development tools, external projects and porting tasks.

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

## Four-drive starter set — prepared offline

[Disk preparation, manifest and reproduction instructions](docs/four-drive-starter.md) for BOOT.ATR, DEV.ATR, MUSIC.ATR and WORK.ATR. Host structure checks passed; emulator and physical multi-drive operation remain unverified. Private images are organised locally under DISKS; Git tracks the catalogue and validation tools. Main firmware remains D1-only; the separate file-transfer-v040 branch implements experimental four-drive support, pending hardware validation.

## DISKS — disk image library

[Disk library, manifest and validation workflow](DISKS/README.md). All future disk images and updates are staged, validated, archived and promoted here. Private DOS XE-derived images stay local; only cleared redistributable images belong in DISKS/public. The SD-card root layout is unchanged.

## Additional Atari project research

See [development, storage and tracker references](docs/atari-project-references.md) for the eight reviewed projects, the RMT upstream migration, licensing boundaries and suggested development order. These are reference-only; no changes to the experimental file-transfer firmware.
