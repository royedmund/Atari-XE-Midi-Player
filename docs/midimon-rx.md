# Native MIDIMON — experimental V0.4.0 receive commissioning

Based on main at 44f7998. Inspired by [Ivo van Poorten MIDIMON](https://github.com/ivop/midimuse/tree/master/software/midimon) (main.s public domain 2017; acknowledgement requested). Independent implementation; no upstream code, font or legacy handler copied. This is the receive transport and raw commissioning monitor, not the final graphical monitor. Preserve V0.3.9.

## Native protocol

Device $6D, unit 1, R ($52), 64-byte SIO read, AUX2=0. AUX1=0 discovery/status (non-destructive), 1 requests capture for two seconds and drains up to six events, 2 disables capture and discards queued events. Unknown command on older firmware is expected; I byte unchanged because all bits are used. RXM! signature, version 1. Reply offsets: 0–3 signature; 4 version; 5 flags (1 input endpoint selected, 2 USB playback busy, 4 receive fault, 8 capture lease active); 6 returned count 0–6; 7 pending count snapshot 0–128; 8–11 dropped, 12–15 malformed, both LE32 lifetime counters; 16–63 six eight-byte records (LE32 USB packet arrival milliseconds since boot, four USB MIDI 1.0 bytes). Timestamp wraps after about 49.7 days; multiple events in one USB transaction share it. Input cable is normalized by existing otg_receive; no multi-cable capture. CIN/status shape validation reuses midi_wire_decode; SysEx fragments are not reassembled or fully validated. Queue 128 entries, drop newest; counters wrap; discards and failed SIO replies are not counted as overflow. A receive already in flight during a stop or a rapid restart may leave a final queued event; this is diagnostic capture, not gapless recording. Hardware buffer may contain pre-session events.

USB controller stays on core 1; only idle loop receives, with 2 ms bounded transaction plus existing 2 ms sleep. No RX while SMF/scale playback is being scheduled; an in-flight transfer may finish before playback starts. Existing USB host requires a supported OUT interface and route, so initial test uses the LEKATO bidirectional adapter. No MIDI THRU or input echo. IN error latches until replug; output handling is unchanged. Flash updater busy rejects R. Capture expires if the Atari exits/crashes. SIO core is sole queue reader. A dropped SIO reply loses that batch; reliable recording requires a future acknowledged stream or Pico-local logging.

## Build and test

From a separate worktree on the midimon-v040 branch:
```powershell
cmake -S firmware -B build-update-040 -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="D:/Downloads/pico_fatfs" -DATARI_BUILD_UPDATER=ON -DATARI_UPDATE_FLASH=ON -DATARI_UPDATE_TBYB=ON -DATARI_DISK_WRITE=ON -DATARI_SD_PLAYER=ON -DATARI_TRACKER=ON -DATARI_MIDIMON=ON -DATARI_FW_MAJOR=0 -DATARI_FW_MINOR=4 -DATARI_FW_PATCH=0
cmake --build build-update-040 --target atari_sio_updater
& $picotool info -a .\build-update-040\atari_sio_updater.uf2
python .\tools\package_update.py .\build-update-040\atari_sio_updater.bin .\build-update-040\UPDATE\ATARISIO.UPD
```
Expected ROM version 0.1024, ARM Secure, TBYB not bought and hash verified. Package must report 0.4.0. Inspect before flashing; retain old boot and update package. Existing PICOUPD.XEX. No SDK build or real hardware test yet.

Host C11 queue tests passed with UBSan (ordering, timestamps, note/CC/program/bend/clock/SysEx, malformed transfers, overflow, batch drain, index wrap and discard). No multicore stress or integrated USB timing validation yet. Atari MIDIMON.XEX raw diagnostic generator and mocked tests are in the branch; mock tests cover discovery/poll, rendering packet and counters, short batch, discard, ESC restoration and old firmware error. Real ANTIC/DOS and USB testing pending.

Stop playback before launch. Connect GAIA MIDI OUT to LEKATO MIDI IN (labels refer to signal direction); LEKATO MIDI OUT to SC-55 MIDI IN remains connected. GAIA local audio may be heard; SC-55 will not echo incoming notes yet. With XEX running, check flags 09 (input + lease), play middle C, release; MIDI channel 1 typically yields 09 90 3C vv then 08 80 3C vv or 09 90 3C 00. Raw CIN and bytes are hex, timestamps are uptime hex, not MIDI clock. R discards queued events (not lifetime counters), ESC exits. Use note/CC/pitch tests, confirm no unexpected overflow, then verify old MIDIPICO playback, DOS access and cold boot before adding decoded history, filters, freeze, thru or recording. CTRL-optional navigation applies when those views are added.

Build the native diagnostic with `python .\tools\build_midimon.py MIDIMON.XEX` and run `python .\tests\test_midimon.py`. Delivered XEX is 4361 bytes, SHA256 234608c57350db34c764881fb831fabd9561950f805c73d3245729f57949568f. BOOT-MIDIMON.ATR is a private copy of BOOT-KEYS.ATR with MIDIMON.XEX added; twelve existing files preserved, 64 free blocks, allocation verification passed. The boot image is not committed because it includes DOS XE. The monitor displays the latest nonempty batch (not a scrolling log yet); frequent realtime/active-sensing messages may replace a note display. All data and counters on the diagnostic screen are hexadecimal. No directional navigation is needed for this initial test.
