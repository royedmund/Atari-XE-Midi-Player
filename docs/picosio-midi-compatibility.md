# PicoSIO MIDI — MIDIMATE and MIDICar compatibility checkpoint

## Baseline

The 12 December 2026 hardware photograph shows MIDIPLAY.XEX displaying SONG4.MID, PLAYING, USB 002, real sampled notes across channels 1–4 and velocity bars. Preserve the working V0.3.7 firmware/package and BOOT.ATR. The image demonstrates native display/telemetry during reported playback, not exhaustive transport or acoustic validation. Keep the private user-supplied DOS XE image out of the public repository. Native XEX source archive remains a separate deliverable.

## Two compatibility paths

1. Native PicoSIO driver for MIDICar: retain OS SIOV, the existing $6D device, 19200 baud, and no new electrical connections. New explicit raw MIDI session and batched transfer protocol; do not use SIOV from interrupt handlers. Native SD file playback remains preferable for large SMFs and precise timing. Serial wire throughput at 19200 baud is below the full 31250 baud MIDI stream even before SIO overhead; do not claim transparent full-rate compatibility. A player-level backend may be needed in addition to the driver.
2. Legacy MIDIMATE mode: independent implementation of the external POKEY serial clock and gated 31250 baud bidirectional stream. Validate on original software without modification. No ATR access while legacy bus mode owns the serial lines. No extra MCU, no TinyUSB.

## Reference findings

- [MIDICar MIDIMATE driver](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/drvs/MIDIMate.a65): actual source starts at $2000 with six JMP entries: init, start, send, flush, stop, Receive. Send takes a byte in A. Init returns carry set. Start installs VSEROUT and asserts MOTOR and /COMMAND through PIA control registers. Actual Flush uses carry set for polling, clear for waiting; Stop uses carry set to flush before shutdown. Receive is a stub. The [driver concept](https://github.com/GSoftwareDevelopment/MIDICar-Player/blob/main/doc/general%20driver%20concept.md) has inconsistent example branches; verify actual call sites before porting. No source imported.
- [Ivo van Poorten MIDIMON](https://github.com/ivop/midimuse/tree/master/software/midimon): main.s opens M: with AUX1=13, invokes XIO 40, reads one byte at a time. It embeds a patched handler.mid. The main source says public domain (2017), with credit requested; handler and font provenance must be checked independently. Native MIDIMON port can replace CIO byte retrieval with a buffered SIO input reader; original version requires hardware-compatible serial input.
- [Michael St. Pierre (MyTek) AtariBits MIDI](https://ataribits.weebly.com/midi.html) and [SIO2MIDI v1.1 schematic](https://ataribits.weebly.com/uploads/5/8/8/6/58865739/sio2midi_v1_1_schema.pdf): motor-controlled PIC bridge, dedicated clock output and serial data paths. [Hybrid Arts MIDIMATE reference](https://atari8.com/hardware/hybrid-arts-midimate) describes a 4 MHz crystal divided by 128 to obtain 31.25 kHz external clock. Confirm clock phase, duty cycle and timing on the scope. MyTek PIC firmware archive and its licensing not yet examined.

## First implemented layer

firmware/midi_wire.h provides independent MIDI serial-byte to USB MIDI 1.0 event packet conversion, including running status, channel voice, system common, real-time messages and segmented SysEx. Reverse conversion extracts valid event lengths and removes USB padding, with basic shape checks. A single parser has one owner; no GPIO, USB host calls or SIO dispatch are in this module. It is not linked into any firmware yet.

Host C11 regression tests passed with -Wall -Wextra -Werror -fsanitize=address,undefined. One million deterministic pseudo-random bytes also passed under the same sanitizers (292665 packets); not a proof of full protocol compliance. Real-time bytes preserve parsing state but can precede earlier buffered partial messages on the USB wire. Unexpected status drops a partial SysEx; termination/panic policy for already transmitted fragments is an integration requirement. USB decode is not a complete SysEx validator.

    cc -std=c11 -Wall -Wextra -Werror -fsanitize=address,undefined tests/midi_wire_test.c -o /tmp/midi_wire_test && /tmp/midi_wire_test
    cc -std=c11 -Wall -Wextra -Werror -fsanitize=address,undefined tests/midi_wire_fuzz.c -o /tmp/midi_wire_fuzz && /tmp/midi_wire_fuzz

## Native bridge transport proposal (not implemented)

Use a separately enabled build flag, versioned capability and explicit start/end session. Batch outbound bytes with count and sequence ID; cache accepted sequence for retry deduplication. Poll incoming bytes in bounded batches with explicit consumption acknowledgment so a lost SIO reply does not lose input. Return queue capacity, overflow/fault counters and session status. Single-producer/single-consumer queues transfer work between cores; core 0 owns UART/SIO/FatFs and core 1 alone owns USB. Do not silently drop note-offs or replay ambiguous USB transfers. Reject opening the bridge during SD playback or firmware programming; reject incompatible playback/update requests while bridge owns the USB path. Bound SIO calls, service keyboard and handle panic/disconnect. Exact command IDs and ABI pending.

## Legacy hardware proposal — do not wire yet

Existing GP0 TX -> SIO 3, GP1 RX <- SIO 5, GP2 /COMMAND <- SIO 7, GP16–19 SD remain unchanged. GP3 is already reserved for SIO 8 MOTOR input. Propose GP6 clock output to SIO 1 through a properly level-shifted, tri-state buffer; GP7 optional hardware output-enable. Verify these are free on the actual board. Motor input must be level-safe; do not connect an unverified 5 V output directly to RP2350. SIO 10 +5 V remains disconnected. The clock buffer must default disabled at reset or on loss of power. Do not rely on firmware alone to prevent line contention. Motor is used by cassette software; use an explicit legacy arming policy and qualify the observed control-line sequence before enabling raw mode. Original MIDIMON handler may not assert COMMAND in the same way as MIDICar; do not require both signals without testing. No legacy clock on a live shared SIO bus yet.

## Next milestones

- V0.3.8 candidate: native raw MIDI bridge, two-way test utility, bounded queues and transport diagnostics. Bench test C-major output and GAIA keyboard input with existing wiring; preserve SD player/tracker/updater regression. No firmware package for this checkpoint.
- Separate MIDIMATE clock/motor bench diagnostic: scope first with clock disconnected from Atari, confirm 32 us period and safe gating; then qualify electrical connection and POKEY reception/transmission.
- Original MIDIMON input and MIDICar MIDIMATE output; confirm cleanup, reset and mode recovery.
- Native MIDICar driver and optional native MIDIMON port; verify actual ABI and licensing. Then integrate SD-backed player UI without breaking original driver support.

Credit: Hybrid Arts, Bob Moore, Ivo van Poorten, Michael St. Pierre (MyTek), GSoftwareDevelopment, Pajero/Madteam and Troy Schrapel for their respective original projects and inspiration. No upstream code or binaries incorporated in this checkpoint.
