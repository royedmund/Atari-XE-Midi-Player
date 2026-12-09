# Experimental SIO MIDI protocol v0.1

This is a private prototype, not MIDIMate compatible or a registered SIO device.
Default experimental address $6D (109), unit 1; check for conflicts with attached devices before use. Change both ends together if required.

Standard Atari SIO at nominal 19200 baud, 8N1. Use OS SIOV ($E459) and DCB ($0300). Frame checksum is the 8-bit sum with end-around carry. Do not answer other addresses or malformed command frames.

Implemented in the diagnostic only:

| Command | Direction | Bytes | AUX |
|---|---|---|---|
| $49 ('I') identify | device to Atari | 8 | 0 |

Response: ASCII MIDI, major version 0, minor version 1, capability byte 0 (diagnostic only), reserved byte 0. Sequence: command frame, ACK ($41), COMPLETE ($43), response bytes, checksum. No MIDI output or USB host is enabled in the diagnostic.

Proposed player commands (not implemented):

| Command | Direction | Bytes | AUX |
|---|---|---|---|
| B begin upload | Atari to device | 4 | 0 |
| W write block | Atari to device | 128 | zero-based block index |
| P play | none | 0 | 0 |
| X stop/panic | none | 0 | 0 |

B contains file size as unsigned little-endian 32-bit; planned first limit 128 KiB, subject to memory profiling of the reused scheduler. W is zero-padded at end, duplicate blocks replace the same offset, and playback uses the exact declared length. Validate every block and reject play until upload is complete and SMF is parsed. P must not restart playback on a retry; X is idempotent. Consider session identifiers and application-level integrity checking before production use.

Other device traffic must never reach the MIDI engine. The diagnostic responds only to its own ID with a valid checksum and exact command/aux values. It does not implement high-speed SIO.
