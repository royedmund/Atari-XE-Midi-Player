# V0.3.9 status and counter candidate

Experimental branch, based on V0.3.8 main. No RP2350 compile or hardware testing of this candidate yet. C11 metadata helper host tests passed; independently delivered Atari source package and mocked 6502 tests passed. Do not flash unverified builds.

M ($4D) is a 40-byte SIO read, device $6D/unit 1, AUX1 channel 1–16, AUX2 zero. I capability bit $80. META (4), elapsed MM:SS (5), total MM:SS (5), progress 0–20 (1), channel echo (1), instrument label (24 ASCII padded). T and V unchanged. Total measured during the existing tempo-aware SMF validation pass; elapsed uses the Pico monotonic playback clock, clamped to total. Existing 20-minute and 64 KiB song limits unchanged. GM1 names reflect successfully sent Program Change messages and observed bank select; no Program Change means unknown. Nonzero bank is labelled BANKED PROGRAM; channel 10 assumes GM drums. External synth mode and actual patch may differ. No pause, seek or SysEx added.

Separately supplied MIDIPICO-PANEL-source.zip contains Atari build generator, resources, licence and tests, plus patch script equivalent to this firmware branch. BOOT-PANEL.ATR and MIDIPICO-PANEL.XEX are separate conversation deliverables. The client uses a full-width glyph, decimal channels, status/counter, progress, selected-channel names, compact framed ten-row browser and old firmware fallback. Original combined browser/monitor remains future work. Atari source archive and physical display photo not yet imported into GitHub. No private DOS XE binaries committed.

Build in a separate directory using previous CMake options, ATARI_FW_PATCH=9 (ROM 0.777 expected); inspect with picotool before packaging. Preserve working V0.3.8 and existing local diagnostics.
