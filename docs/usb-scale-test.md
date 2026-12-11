# First USB MIDI scale test (experimental)
 
12 December 2026 AEDT: operator confirmed real Atari XE identification returned
SIO status 1 and bytes 77 73 68 73 0 1 0 0 after correcting a 3.3 V rail issue.
The 74HCT244N prototype and UART0 GP0/GP1/GP2 mapping worked for this transaction.
This is not yet a long-duration or shared-bus electrical qualification. See the [commissioning log and photograph](sio-commissioning.md).

The separate atari_sio_midi target keeps the existing atari_sio_test target
available. Core 0 handles SIO; core 1 owns native RP2350 USB host and plays
an ascending and descending C-major scale on MIDI channel 1, program 0.
The imported code is from [AlphaStation firmware at 85d5e50](https://github.com/royedmund/DEC-AlphaStation-255-VMS-7.3-Serial-Midi-Port/tree/85d5e50520ec050e543280231a3ba88adc6a1b13/FIRMWARE/SRC).
MIT notices are preserved in firmware/native_usb. No TinyUSB, SD or hub support.
The integration is not yet compiled or hardware validated.

## Build (PowerShell, from repository root)
 
```powershell
git pull
cmake -S firmware -B build -G Ninja -DPICO_BOARD=pico2 -DCMAKE_BUILD_TYPE=Release
cmake --build build --target atari_sio_midi
Get-Item .\build\atari_sio_midi.uf2
```
 
Flash in BOOTSEL mode with external power disconnected, then disconnect the PC.
Connect LEKATO through a micro USB OTG adapter; supply regulated 5 V to Pico
VBUS and USB device from a single source, with common ground to Atari and
74HCT244. Do not join PC USB VBUS or Atari SIO +5 V to the external 5 V.
Power Pico/interface before Atari. LED on means main() started, not USB ready.
Connect LEKATO MIDI OUT to SC-55 MIDI IN, channel 1, volume low.

## BASIC
Use existing eight-byte read program at device $6D, AUX=0, DSTAT=$40.
Change only line 60; keep line 140 ending at 1575.
 
```basic
60 POKE 770,85:POKE 771,64
RUN
```
 
Expected USB ready: SIO status 1, 85 83 66 33 1 0 0 0 (USB!).
 
```basic
60 POKE 770,67:POKE 771,64
RUN
```
 
Expected scale accepted: SIO status 1, 83 67 65 76 2 0 0 0 (SCAL).
Wait until the scale finishes; U reports state 3. C while busy coalesces.
A subsequent C after completion starts a fresh scale.
 
USB states: 0 waiting, 1 ready, 2 playing/queued, 3 complete, 4 error.
SIO status 1 means transport success, not audible output. On error, replug the
USB device; if a note is stuck, use the SC-55 panic/reset. No blind MIDI retry.
Identification command I returns MIDI 0.2 capability byte 1 on new target.
The old target remains MIDI 0.1 and does not implement U or C.
