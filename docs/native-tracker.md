# V0.3.7 — Native 6502 MIDI player and tracker preview

The Atari-side native XEX uses ANTIC mode 6 for the title and mode 2 for the file list and tracker, without replacing OS interrupt vectors or banking out ROM. The Pico retains SMF parsing, precise playback timing and native USB MIDI. This first tracker is a read-only sampled monitor, not a composition editor.

## Firmware build

From the Windows repository root, using the existing working SDK environment:

    git pull
    cmake -S firmware -B build-update-037 -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="D:/Downloads/pico_fatfs" -DATARI_BUILD_UPDATER=ON -DATARI_UPDATE_FLASH=ON -DATARI_UPDATE_TBYB=ON -DATARI_DISK_WRITE=ON -DATARI_SD_PLAYER=ON -DATARI_TRACKER=ON -DATARI_FW_MAJOR=0 -DATARI_FW_MINOR=3 -DATARI_FW_PATCH=7
    cmake --build build-update-037 --target atari_sio_updater
    & $picotool info -a .\build-update-037\atari_sio_updater.uf2
    python .\tools\package_update.py .\build-update-037\atari_sio_updater.bin .\build-update-037\UPDATE\ATARISIO.UPD

Expected ROM version 0.775, TBYB not bought, hash verified; package version 0.3.7. Keep the previous working package. Copy ATARISIO.UPD to UPDATE on the powered-off SD card, then run the existing D1:PICOUPD.XEX. Do not repeat initial BOOTSEL provisioning.

## Native player

The conversation's MIDIPLAY-native-source.zip contains the Python 3 machine-code builder, mocked 6502 execution tests, DOS XE image insertion helper and telemetry test. The native source bundle has not yet been imported into this repository. MIDIPLAY.XEX is 5747 bytes; code $4000-$5640, screen $8000-$83FF, display list $8400-$8421 and RUNAD $02E0-$02E1. A separate supplied-image copy BOOT-TRACKER.ATR contains it, preserving the 14 original files and verified PICOUPD.XEX. User-supplied DOS XE disks are not published here.

Run D1:MIDIPLAY.XEX from DOS XE's Run a Binary File menu. Arrows select/page, RETURN loads and plays, R refreshes. During playback LEFT/RIGHT selects one of four channel banks, SPACE stops, ESC returns to the browser. ESC in the browser stops the player and returns to DOS after stop confirmation. If stop cannot be confirmed, check the Pico and use the synthesiser panic/reset as needed. V0.3.6 directory/transport fallback is supported; V0.3.7 adds note telemetry.

## Telemetry protocol

Optional ATARI_TRACKER build flag adds capability bit $20 (combined $3F). SIO device $6D, unit 1, T ($54), AUX=0, 56-byte read. Bytes 0-3 TRK!, 4 player state, 5 error, 6 slot, 7 reserved; then 16 channel triples (note, velocity, sequence). Each channel publishes the latest successfully transmitted nonzero-velocity Note On in a coherent atomic word. Sequence runs 1-255, reset to zero at song start. This is sampled last-note data, not polyphonic state or an event log; rapid notes can be skipped, bars show last-note velocity rather than audio amplitude. No blocking SIO in an interrupt and no new filesystem operations.

## Verification

The generated XEX passed host-side mocked 6502 tests: directory listing, cursor highlight, page bounds up to 64 entries, selection, playback/stop, channel bank changes, note rendering, display restore, old firmware gating, empty directory and USB/load errors. Rebuild matches the delivered binary. C11 telemetry host unit test passed. Disk image allocation/file-map checks and byte-for-byte preservation of the original files passed. Pico SDK build, emulator ANTIC/DOS behavior, real hardware keyboard/SIO/USB timing and playback remain unverified. Future: true event history, custom character set, pattern editor, joystick, MIDI recording and composition.


See [MiDi PICO segmented-meter checkpoint](midipico-meter.md) for the subsequent V0.3.8 build and physical display evidence.
