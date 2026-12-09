# Pico 2 combined peripheral hardware (proposed)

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

SIO pin 10 (+5 V) remains disconnected. Start with an independently powered Pico and separately budgeted USB VBUS supply; avoid backfeeding USB or Atari power. Native USB host needs an appropriate adapter and 5 V VBUS supply. Use a 3.3 V SPI SD breakout, short wiring and appropriate decoupling. Do not attach unverified 5 V signals to Pico GPIO; confirm RP2350 board and interface specifications. No MAX3232. Keep GP3 disconnected until cassette work.

Verify connector orientation, idle levels, open-drain polarity and response waveform with a scope. The external driver must release DATA IN during idle, reset and other devices' responses. Test SIO first, then SD, then USB MIDI. This is a pin allocation, not a validated schematic.
