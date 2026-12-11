# Pico 2 combined peripheral hardware (initial SIO prototype tested)

| GPIO | Role | SIO pin if applicable |
|---|---|---|
| GP0 | UART0 TX via non-inverting open-drain driver | 3 DATA IN |
| GP1 | UART0 RX via safe level interface | 5 DATA OUT |
| GP2 | /COMMAND via safe level interface | 7 |
| GP3 | reserved for future motor input via safe level interface | 8 |
| GP4 | I2C0 SDA (optional OLED) | |
| GP5 | I2C0 SCL (optional OLED) | |
| GP16 | SPI0 RX (SD MISO) | |
| GP17 | SD chip select GPIO | |
| GP18 | SPI0 SCK | |
| GP19 | SPI0 TX (SD MOSI) | |
| GP20–22 | optional menu/select/back buttons | |
| Native USB | USB MIDI host | |
| GND | common signal ground | 4 or 6 |

SIO pin 10 (+5 V) remains disconnected. Start with an independently powered Pico and separately budgeted USB VBUS supply; avoid backfeeding USB or Atari power. Native USB host needs an appropriate adapter and 5 V VBUS supply. Use a 3.3 V SPI SD breakout, short wiring and appropriate decoupling. Do not attach unverified 5 V signals to Pico GPIO; confirm RP2350 board and interface specifications. No MAX3232. Keep GP3 disconnected during baseline SIO tests; reserve it for later legacy MIDI motor sensing or cassette work.

Verify connector orientation, idle levels, open-drain polarity and response waveform with a scope. The external driver must release DATA IN during idle, reset and other devices' responses. SIO identification and native USB MIDI scale playback passed on 12 December 2026 with the existing prototype. MicroSD and writable D1: are now the immediate priority; general-purpose MIDI commands are deferred until persistent storage is validated. This is a pin allocation, not a fully qualified schematic. See the [commissioning log](sio-commissioning.md) for the 74HCT244N breadboard checkpoint.

## Advanced legacy MIDI expansion (research only)

SIO pin 8 (motor control) and pin 7 (/COMMAND) are candidate mode-selection inputs. SIO pin 1 is the Atari external clock input; investigate a PIO-generated clock via an appropriate buffered, disable-capable output. Clock waveform, polarity, frequency, electrical interface, GPIO assignment and gating must be checked against MyTek documentation and real hardware before wiring. Keep the clock output disconnected during baseline testing. The legacy driver asserts MOTOR and /COMMAND; do not assume motor control alone distinguishes MIDI from cassette activity. See [advanced MIDI plan](advanced-midi.md).
