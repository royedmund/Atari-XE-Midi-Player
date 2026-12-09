# Atari XE MIDI Player

An experimental combined SIO SD-card disk emulator and General MIDI file player for the Atari 65XE and 130XE (XL compatibility is a future test target), using the Atari Serial Input/Output (SIO) bus and a Raspberry Pi Pico 2.

## Long-term goal: MIDI Music Workstation

Inspired by the [original Atari Music Composer](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-music-composer-15784), the project will evolve from a MIDI file player into a keyboard-driven composition and sequencing workstation. All musical sound is produced by external General MIDI instruments; POKEY continues to handle SIO communications only. Phrase-based composition, notation, arrangement, GM instrument selection and Standard MIDI File export are planned. See the [workstation design proposal](docs/workstation.md). Existing hardware and player milestones remain the foundation.

## Architecture

Atari SIO -> Pico 2 dispatcher -> virtual ATR disks on SPI MicroSD and native USB MIDI host -> LEKATO -> Roland SC-55 (GM1).

Core 0 owns the SIO bus and FAT32 filesystem. Core 1 owns MIDI scheduling and native USB host. Load MIDI from SD into a bounded buffer before playback; avoid simultaneous filesystem calls from both cores. Preserve the original block-upload protocol as an optional fallback. One combined firmware is the target; storage and MIDI integration are not implemented yet.

See [hardware plan](docs/hardware.md), [storage plan](docs/storage.md), [SIO protocol](docs/sio-protocol.md) and [build instructions](docs/build.md).

Related projects:
- [TRS-80 Model III MIDI Workstation](https://github.com/royedmund/TRS-80-Model-III-Workstation-Midi)
- [DEC AlphaStation OpenVMS MIDI player](https://github.com/royedmund/DEC-AlphaStation-255-VMS-7.3-Serial-Midi-Port)

## Hardware (proposed, not yet tested)

| Atari SIO pin | Signal (from Atari perspective) | Pico 2 |
|---|---|---|
| 3 | DATA IN | GP0 UART0 TX via non-inverting open-drain/collector interface |
| 5 | DATA OUT | GP1 UART0 RX via appropriate 5V-to-3.3V interface |
| 7 | /COMMAND | GP2 via appropriate 5V-to-3.3V interface |
| 4 or 6 | GND | Common ground |
| 10 | +5V | Leave disconnected during initial tests |

Use an independently powered Pico and USB host supply; do not join unrelated 5V rails. Confirm connector orientation and voltage levels before wiring. The DATA IN driver must release the shared line when idle or when traffic is addressed to other devices. No MAX3232 is required for TTL SIO. Do not use a push-pull TX connection on the shared bus.

## Milestones

1. SIO identification and command-response test (MIDITEST.XEX).
2. SPI MicroSD and FAT32 mount; read-only ATR D1: boot.
3. D1:–D4: mounting and disk selection.
4. Integrate native RP2350 USB MIDI host and SMF scheduler.
5. MIDIPLAY.XEX file selection and direct SD playback; retain block upload if useful.
6. Simultaneous disk access and MIDI playback, stop/panic, PAL/NTSC and coexistence.
7. Add controlled write support after validation; optional OLED and visualiser.

## Status

SIO diagnostic source and standalone read-only ATR geometry helper with unit-test source are present. SD driver, disk emulation and MIDI integration are not yet implemented. Neither Atari nor Pico firmware has been hardware validated.

## References

- [A8 Pico SIO by woj76 (GPL-3.0; reference only)](https://github.com/woj76/a8-pico-sio) — primary inspiration for a low-component-count Pico-based SIO peripheral. Its documentation covers Pico 2, UART-based SIO, FAT32 SD storage, ATR/XEX loading and a Schottky diode approach to shared-bus operation.
- [A8 Pico SIO development discussion on AtariAge](https://forums.atariage.com/topic/368839-new-project-pico-based-sio-device/) — author and community discussion of SIO timing, hardware and implementation.

Our initial prototype will omit the display, buttons and cassette/turbo support. The upstream design is a hardware reference, not a validated circuit for this project; retain the existing SIO electrical protection and independent power requirements until the interface has been checked. No upstream source code is being incorporated by this documentation update.

- [SIO2SD hardware](https://sio2sd.org/hardware/index.html)
- [ATR format](https://x868k.com/retro/a8/atr.html)

- [Atari SIO protocol and pinout](https://www.atarimax.com/jindroush.atari.org/asio.html)
- [De Re Atari SIO programming example](https://www.atariarchives.org/dere/displayfile.php?file=chapter8%2FCH8PRG6.SRC)
- [Historical Atari MIDI interfaces](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55)
- [FujiNet device ID documentation](https://fujinet.online/wiki/)
- [Raspberry Pi Pico documentation](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)
