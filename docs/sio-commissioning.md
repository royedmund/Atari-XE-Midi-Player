# Atari XE / Pico 2 — first SIO commissioning

**12 December 2026 AEDT — operator-confirmed pass, V0.1.**

![Actual Atari BASIC diagnostic result, cropped and resized from the supplied bench photograph](images/atari-xe-pico2-sio-success.webp)

The Atari XE had recently been repaired and its 4464 RAM socketed. Built-in memory and audiovisual diagnostics were observed running. The bench supply later displayed 5.0 V and approximately 620 mA. The prototype used a Pico 2 and 74HCT244N, independently powered, with common ground.

## Diagnostic sequence

- Initially SIO status 138 (timeout).
- Scope captures showed COMMAND and Atari serial output activity.
- Added steady onboard LED to confirm firmware execution (commit 61db517).
- Rebuilt the breadboard; next result was status 140 (framing error).
- Operator identified and corrected a 3.3 V rail issue.
- Two successful results were supplied; the final photograph shows exactly eight bytes:

```text
SIO STATUS: 1
77 73 68 73 0 1 0 0
TEST COMPLETE
```

The response is ASCII MIDI, version 0.1, capability byte 0, reserved byte 0. SIO success establishes the command/response and checksum path for this transaction. The precise rail fault and long-duration reliability were not documented; do not infer them from the result.

## Wiring checkpoint

| Atari SIO | Pico 2 | Prototype function |
|---|---|---|
| 3 DATA IN | GP0, physical 1 | via 74HCT244N pseudo-open-drain |
| 5 DATA OUT | GP1, physical 2 | UART0 RX, safe input interface |
| 7 COMMAND | GP2, physical 4 | active-low command input |
| 4 or 6 ground | GND, physical 3 | common ground |
| 10 +5 V | not connected | separate power |

Intended 74HCT244N circuit: pin 1 /OE driven by GP0 with 4.7 kΩ pull-up to 3.3 V; pin 2 tied low; pin 18 to DATA IN; pin 19 high to disable bank 2; pin 20 +5 V; pin 10 ground; 100 nF bypass. Unused data inputs (4,6,8,11,13,15,17) grounded, unused outputs unconnected. Output is released for UART high, driven low for UART low. A working identification is not proof of safe power sequencing or input voltage margins: the two proposed 1 kΩ input series resistors are not level shifters. Verify actual GPIO voltages, overshoot, powered input tolerance and power-off isolation before further testing. Keep the Atari 5 V pin disconnected; avoid backfeeding PC USB.

## Reproduce

Use the [plain-text BASIC listing](../atari/MIDITEST.BAS) with built-in BASIC, page six free, and V0.1 diagnostic. The listing uses the earlier two-second timeout value; the photographed test used 32. The XEX variant has not yet been confirmed on the Atari.

## Follow-up — V0.2 USB MIDI hardware pass

Later in the same session, the [V0.2 C-major scale test](usb-scale-test.md#hardware-validation--12-december-2026-aedt) passed with the existing UART0 hardware. Atari BASIC reported MIDI 0.2, accepted SCAL state 2, and subsequently returned USB! state 3. The operator confirmed audible C-major playback on the Roland SC-55. General-purpose MIDI commands and legacy compatibility remain future work.

## Follow-up — V0.3 DOS XE boot

On the same date, the operator compiled and flashed the combined disk/MIDI firmware and subsequently showed DOS XE version 01.00 main menu on the physical XEGS. This confirms the D1: read/boot path. See [boot disk commissioning](boot-disk.md). Writes and MIDI regression are pending.
