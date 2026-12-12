# MIDI Master — 2 Bit Systems (1986)

Status: **REFERENCE / PORT CANDIDATE / REPLACEMENT IMAGE STRUCTURALLY VALID; RUNTIME UNTESTED**. Inspected 13 December 2026 AEDT. No application, firmware or historical binaries redistributed.

## Earlier damaged images — historical findings

Midi Master(1).atr is identical by SHA-256 to the previously catalogued Midi Master.atr: 92176 bytes, 720 x 128-byte sectors, SHA-256 3fcb5acb22a1f706a532c9295969d5cffbcae3480fc6465fb88d8f983808df60. DOS-style directory lists 23 files. Sector-chain extraction recovered 23 payloads, but a serious anomaly exists: sector byte offset 2 is $82 in 586 sectors and zero in the other 134 sectors. Every 125-byte payload block in the eight executables has $82 at offset 2. Standard XEX parsing fails after the first apparent segment; initial load addresses appear altered (e.g. SEQ $2882 vs RUNAD $2800). Some directory sector counts also contain the anomalous high byte. This pattern strongly suggests systematic data corruption; cause unknown. Do not patch by guessing missing bytes or treat these binaries/data as valid. Obtain an independently preserved clean copy and compare; no emulator or physical run attempted.

## Applications

| Name | Extracted bytes | Role |
|---|---:|---|
| SEQ | 3853 | Eight-track real-time sequencer |
| MPLAY | 2273 | Atari Music Composer playback |
| APLAY | 1607 | Advanced MusicSystem playback |
| DXV | 3763 | Yamaha DX100/21 voice editor |
| DX7V | 5265 | Yamaha DX7 voice editor |
| CZV | 6783 | Casio CZ voice editor |
| CZMENU | 1134 | Casio control menu |
| SPLIT | 427 | Keyboard split utility |

No separately named BASIC/assembly source. Surviving screen strings include 8 TRACK SEQUENCER V1.0 (C) 1986 2 BIT SYSTEMS, DX VOICE EDITOR, DX7 VOICE EDITOR, MIDI PLAYER(MUS.COM), MIDI PLAYER (A.M.S), and MIDI KEYBOARD SPLIT. Byte patterns consistent with direct POKEY serial registers ($D20D, $D20E, $D20F) and PIA PORTB ($D302) occur in the extracted programs; not a verified disassembly or patch map. DXV and DX7V retain long matching byte ranges, suggesting shared routines; investigate with clean copies.

Other files: DOS.SYS, DUP.SYS, PRELUDE1.AMS (2836 bytes), PRELUDE2.AMS (3082), JESU.MC (2121), HENRY8.MC (1006), FUZZYWAH.CZ, MEDIEVAL.CZ, STRING.CZ, SWEEPWAH.CZ, ORCSTRNG.CZ (each 256), WICKED.DX (93), MINUET.SEQ (1488), BRANDEN.SEQ (22350), MASTER (1554). The latter three share a leading byte pattern but are not identified as the Maciej Sygit SEQ format. All payloads subject to the same sector anomaly.

## Design and port opportunities

The [Page 6 operating guide by John S. Davison (1989)](https://www.page6.org/pd_lib/page6/pd_midimaster.htm) documents monophonic tracks, channel routing, program selection, transpose, repetition, lead/gap, metronome, recording and retiming. It also describes bare arrow-key navigation, consistent with our own navigation convention. Use as design reference, not an API specification.

Prioritize original native keyboard split/transpose and channel routing after bidirectional MIDI transport; default THRU off and ensure note-off routing matches note-on. Consider independent Music Composer/AMS-to-SMF importers using clean files and test sequences. Investigate sequencer import separately from Sygit SEQ2MID. Voice editors motivate manufacturer-specific SysEx support with bounded buffering, explicit send/receive, validation and user-selected target; not generic GM patch editors. Existing Pico SMF player does not support SysEx per its original scope. No new command IDs or compatibility claims.

## References

- [Page 6 MIDI Master user guide](https://www.page6.org/pd_lib/page6/pd_midimaster.htm) — practical original workflow, not source.
- [Atarimania MIDI interface FAQ](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55) — MIDI Master and MIDI Master II hardware/software history.
- [Original MIDI Master manual (PDF)](https://www.atarimania.com/8bit/files/MIDI%20Master.pdf) and [MIDI Master II manual (PDF)](https://www.atarimania.com/8bit/files/MIDI%20Master%20II.pdf) — located, not fully reviewed.
- [Atarimania MIDI Master II entry](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-midi-master-ii-41079) — later variant; exact compatibility and redistribution rights unverified.
- [Preserved software collection index](https://ftp.pigwa.net/stuff/collections/Atari%208bit%20Preserved%20Software%202022-06-27/) — lists 1986 disk archive, not downloaded or checksum-verified.
- [Native MIDIMON roadmap](../../../../docs/midimon-roadmap.md), [Terpin CIO port](../terpin/README.md), [Sygit sequencer research](../midiseq/README.md).

## Replacement image — structural validation passed

User supplied MIDI Master(2).atr alongside the [Atarimania MIDI Master entry](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-midi-master-18625). Size 92176 bytes, SHA-256 `0d85356945095384d2ec47dc58c42f1e0e5d791e6fb8e45ddcf07bffc0f43da3`. Direct byte comparison against the earlier 3fcb5acb... image finds exactly 585 differing bytes, all at zero-based offset 2 within their 128-byte sectors. Only two sectors of the replacement have $82 at that offset. All 23 DOS directory entries were extracted; declared sector counts match the traversed chains. All eight application XEX files parse completely as valid bounded segments, with RUNAD vectors: SEQ, MPLAY, APLAY, DXV and DX7V $2800; CZV $6000; SPLIT $7000; CZMENU $8000. MASTER is not an XEX; format remains unconfirmed. This is strong evidence that the replacement is substantially intact; no runtime, audio, hardware or original-master provenance verification performed. Use this copy for future emulator research, retain the damaged copies separately, and keep all images private.

Atarimania credits Colin J. Hughes and Dave Woodhouse, publisher/developer 2 Bit Systems, 1986, machine language, commercial licence. The entry offers a dump and manual but explicitly notes missing original tape and disk images. The supplied ATR was not compared against its downloadable dump, and is not established as an original distribution master. Do not redistribute commercial executables or patched binaries without appropriate permission. Existing native SIO port remains a future task.

## MIDI Master II (1992) — supplied image comparison

The [Atarimania entry](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-midi-master-ii-41079) credits developer 2 Bit Systems, programmers Colin J. Hughes and Dave Woodhouse, and publisher Gralin International (1992); it identifies the title as a re-release of MIDI Master, lists the licence as Commercial and notes that the original disk image is missing. It requires MIDI hardware. The user describes the software as abandonware; this is not evidence of a public-domain release or redistribution permission. Keep disk images private pending permission.

Supplied `MIDI Master II.atr`: 92,176 bytes, 720 x 128-byte sectors, SHA-256 `89458693b19c565c85b9b25716f11b1e01f20456c834fdbe159eeb03e7025c0a`. Compared directly with `MIDI Master(2).atr` (SHA-256 `0d85356945095384d2ec47dc58c42f1e0e5d791e6fb8e45ddcf07bffc0f43da3`): exactly one differing byte, zero-based ATR header offset 15; all 92,160 bytes of sector data identical. All 23 extracted files match byte-for-byte; directory sector counts match chains and eight application XEXs pass bounded segment parsing. No distinct II application or feature established by this image. Treat as an equivalent research copy, not a verified original 1992 distribution disk. No emulator or hardware test. The same native port candidates and licensing constraints apply; no duplicated porting effort needed.
