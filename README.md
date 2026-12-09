# Atari XE MIDI Player

An experimental General MIDI file player for the Atari 65XE and 130XE (XL compatibility is a future test target), using the Atari Serial Input/Output (SIO) bus and a Raspberry Pi Pico 2.

## Architecture

Atari DOS / MIDIPLAY.XEX -> addressed SIO peripheral (19,200 baud, 8N1) -> Pico 2 MIDI engine -> native USB MIDI host -> LEKATO USB-MIDI -> Roland SC-55 (GM1).

The Atari selects and uploads a Standard MIDI File in small blocks. The Pico is intended to buffer the file, merge tracks, apply tempo changes and schedule playback independently. Reuse of the existing native RP2350 host and MIDI scheduler is planned, not yet integrated.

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
2. Atari DOS binary file upload (MIDIPLAY.XEX), with 128-byte blocks.
3. Pico transport adapter, native USB MIDI host and SMF scheduler.
4. Real-hardware test with Roland SC-55, including stop/panic, tempo and multitrack playback.
5. Verify disk/FujiNet coexistence, PAL/NTSC, and larger files.

## Status

Initial design; no working firmware or hardware validation yet. Prototype Atari sources, if present, are not a complete working system without matching Pico firmware.

## References

- [Atari SIO protocol and pinout](https://www.atarimax.com/jindroush.atari.org/asio.html)
- [De Re Atari SIO programming example](https://www.atariarchives.org/dere/displayfile.php?file=chapter8%2FCH8PRG6.SRC)
- [Historical Atari MIDI interfaces](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55)
- [FujiNet device ID documentation](https://fujinet.online/wiki/)
- [Raspberry Pi Pico documentation](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)
