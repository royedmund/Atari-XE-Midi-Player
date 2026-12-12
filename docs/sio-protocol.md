# Experimental SIO MIDI protocol v0.1 / v0.2

This is a private prototype, not MIDIMate compatible or a registered SIO device.
Default experimental address $6D (109), unit 1; check for conflicts with attached devices before use. Change both ends together if required.

Standard Atari SIO at nominal 19200 baud, 8N1. Use OS SIOV ($E459) and DCB ($0300). Frame checksum is the 8-bit sum with end-around carry. Do not answer other addresses or malformed command frames.

Implemented in the diagnostic only:

| Command | Direction | Bytes | AUX |
|---|---|---|---|
| $49 ('I') identify | device to Atari | 8 | 0 |

Response: ASCII MIDI, major version 0, minor version 1, capability byte 0 (diagnostic only), reserved byte 0. Sequence: command frame, ACK ($41), COMPLETE ($43), response bytes, checksum. No MIDI output or USB host is enabled in the diagnostic.

Experimental V0.2 target only (`atari_sio_midi`):

| Command | Direction | Bytes | AUX |
|---|---|---|---|
| $49 ('I') identify | device to Atari | 8 | 0 |
| $55 ('U') USB state | device to Atari | 8 | 0 |
| $43 ('C') C-major scale request | device to Atari | 8 | 0 |

I returns MIDI 0.2, capability byte 1. U returns ASCII USB! and C returns ASCII SCAL, followed by state byte and three zero bytes. States: 0 waiting, 1 ready, 2 queued/playing, 3 completed, 4 USB error. C while busy coalesces; after completion it starts a new scale. A successful SIO reply is not proof of MIDI output. The I, C and U transactions and audible scale playback passed on real hardware on 12 December 2026 AEDT; see the [validation record](usb-scale-test.md). Other states, recovery and repeated/retry behaviour have not been comprehensively tested.

V0.3 storage preview (`atari_sio_disk`, DOS XE boot verified; writes untested): MIDI identity is 0.3/capability 3, and the existing C and U commands are retained. D1: at address $31 is independent of the MIDI address $6D. Disk commands S ($53), R ($52), P ($50), W ($57) support the fixed 720-sector, 128-byte image. Writes are opt-in at build time. PERCOM, format, multiple drives and high-speed SIO are not yet supported; DOS XE boot is verified on XEGS; file writes and persistence remain untested.

Proposed firmware updater commands F/G/H/J and capability bit $04 are reserved, not implemented; see [firmware update design](firmware-update.md). Keep firmware update and disk command dispatch separate.

Proposed player commands (not implemented):

| Command | Direction | Bytes | AUX |
|---|---|---|---|
| B begin upload | Atari to device | 4 | 0 |
| W write block | Atari to device | 128 | zero-based block index |
| P play | none | 0 | 0 |
| X stop/panic | none | 0 | 0 |

B contains file size as unsigned little-endian 32-bit; planned first limit 128 KiB, subject to memory profiling of the reused scheduler. W is zero-padded at end, duplicate blocks replace the same offset, and playback uses the exact declared length. Validate every block and reject play until upload is complete and SMF is parsed. P must not restart playback on a retry; X is idempotent. Consider session identifiers and application-level integrity checking before production use.

Other device traffic must never reach the MIDI engine. The diagnostic responds only to its own ID with a valid checksum and exact command/aux values. It does not implement high-speed SIO.
