# Historical MIDI concepts in our native applications

The historical research is not just an archive or list of compatibility targets. It informs the design of the Atari XE MIDI Workstation and BASIC Developer Toolkit. Implement useful ideas independently for our Pico SIO architecture, credit their origin, and keep direct legacy ports as a separate compatibility effort. This is a proposed design roadmap, not a claim of implementation or hardware compatibility.

| Historical project | Concept to carry forward | Native application or subsystem |
|---|---|---|
| Atari Music Composer | Keyboard note entry, reusable phrases and song arrangement | Composer, phrase editor, optional staff notation |
| MIDI Music System | Voice/channel assignment, note duration, tempo, transposition and phrase repetition | Composer, sequencer and BASIC musical helpers |
| MIDI Pattern Editor 2.3 | Pattern-based composition and editing | Tracker and pattern arrangement |
| Maciej Sygit's MIDI Sequencer V1.15 | Pattern/song editor, tempo/meter and instrument selection | Native sequencer; separate SEQ2MID research and legacy port (#2, #3) |
| Christopher Terpin's MIDI interface/recorder | Simple BASIC-facing device API, recording, playback and overdub | Native CIO M: handler, MIDILIB and recorder (#1) |
| Charles Faris's MIDITrack III Track Stripper | Individual track extraction and transfer, raw-sector inspection | Read-only MT3 archive/import utilities and BASIC storage examples |
| MIDI Master / MIDI Master II, 2 Bit Systems | Multitrack sequencing, channel routing, keyboard splitting, transpose, patch editing | Native performance router, recorder, mixer and optional instrument-specific patch librarian |
| MIDIMuse / MIDIMON, Ivo van Poorten | MIDI event monitoring and input diagnostics | Native MIDIMON |
| MIDICar Player | Driver separation, player transport and channel visualisation | Native MiDi PICO Player and shared transport |
| Atari Artist loader, Paul Lay / Alan Stratton | Compact graphical asset loading | Optional independent BASIC graphics utilities, help screens and UI assets |
| MidiJoy | Live performance and recording workflow | Native performance and input tools; external MIDI sound rather than POKEY synthesis |

See the [resource catalogue](resources.md), [compatibility matrix](../atari/basic/COMPAT.md), [historical references](../atari/basic/REFERENCES.md), and [workstation design](workstation.md) for provenance and research caveats.

## Proposed integration order

1. Preserve the current tested SD player, storage and updater. Establish native MIDIMON input and shared, versioned MIDI TX/RX with bounded buffers and reliable error/panic handling.
2. Expand the BASIC toolkit (note, chord, scale, program, CC and timing examples) and native CIO handler. Introduce live keyboard routing, channel splitting and transpose only after bidirectional transport is qualified. THRU off by default; ensure each note-off reaches the same destination as its note-on.
3. Implement a polyphonic native pattern/phrase editor, recording, quantisation, arrangement, mixer and SMF export. Keep accurate timestamps and scheduling on Pico; keep Atari editing and displays responsive. Follow [CTRL-optional navigation](navigation.md).
4. Research independent importers for historical SEQ, MIDITrack III, Music Composer and AMS formats using clean private originals and controlled fixtures. Do not silently discard events or assume similarly named formats are identical.
5. Investigate bounded manufacturer-specific SysEx and instrument-specific patch librarians after transport validation; not a generic GM voice editor.

These phases may overlap or be reordered by testing. Each implemented feature needs documentation and appropriate emulator/physical hardware regressions. Use public-domain or suitably licensed source only with attribution; no unverified third-party binaries, artwork, music or copied code in native applications. A historical concept is not a dependency on its original implementation. No firmware, executable or existing compatibility milestone changes in this documentation update.
