# Direct MicroSD MIDI player — experimental V0.3.5

First deliver a simple native player; MIDIMON and MIDICar compatibility are separate later milestones. No Atari disk image is needed for the MIDI music. The Pico reads ordinary Standard MIDI Files directly from FAT32, using core 0 for the filesystem and core 1 for playback through the existing native RP2350 USB MIDI host. The Atari is the controller. No POKEY synthesis or TinyUSB.

## Files on the MicroSD card

    BOOT.ATR
    UPDATE/ATARISIO.UPD
    MIDI/SONG1.MID
    MIDI/SONG2.MID
    ...
    MIDI/SONG9.MID

Keep the existing boot ATR; copy songs directly from Windows, using the numbered 8.3 filenames for this first version. No ATR creation, MIDI upload through SIO or new hardware required. Power down before exchanging the card. A directory browser with original filenames is a future enhancement.

## Build and test (PowerShell)

Preserve the known working V0.3.4 package and back up the writable ATR. From repo root:

    git pull
    cmake -S firmware -B build-update-035 -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="D:/Downloads/pico_fatfs" -DATARI_BUILD_UPDATER=ON -DATARI_UPDATE_FLASH=ON -DATARI_UPDATE_TBYB=ON -DATARI_DISK_WRITE=ON -DATARI_SD_PLAYER=ON -DATARI_FW_MAJOR=0 -DATARI_FW_MINOR=3 -DATARI_FW_PATCH=5
    cmake --build build-update-035 --target atari_sio_updater
    & $picotool info -a .\build-update-035\atari_sio_updater.bin
    python .\tools\package_update.py .\build-update-035\atari_sio_updater.bin .\build-update-035\UPDATE\ATARISIO.UPD
    python .\tools\make_midi_demo.py .\player-demo

Expected ROM version 0.773. The demo generator produces an original short two-channel tune at player-demo/MIDI/SONG1.MID and an ATASCII menu at player-demo/MIDIPLAY.LST. Copy the MIDI folder directly to SD root (do not overwrite other songs), replace UPDATE/ATARISIO.UPD only after build checks, and install with existing PICOUPD.XEX. No new ATR needed for music.

## First test using existing MIDITEST.BAS

No player menu installation needed. LOAD "D1:MIDITEST.BAS". Set line 60 to identify (73) and line 100 AUX=0; RUN. Expect 77 73 68 73 0 3 15 5. Use U (85) to confirm USB ready. Then:

    60 POKE 770,76:POKE 771,64
    100 POKE 778,1:POKE 779,0
    RUN

This loads MIDI/SONG1.MID, not a disk file. Expect PLAY signature (80 76 65 89), state 1 or 2. Then:

    60 POKE 770,81:POKE 771,64
    100 POKE 778,0:POKE 779,0
    RUN

State 2 means loaded. To play:

    60 POKE 770,80:POKE 771,64
    RUN

State 3 means playing. Repeat Q (81) to see state 4 when done. X (88) requests stop. Reload before replay. The optional MIDIPLAY.LST menu can be imported in binary mode into the existing boot ATR and ENTERed from BASIC, or loaded through Altirra H1; verify ATASCII $9B line endings survive import. MIDI files themselves never go inside the ATR.

## Private SIO protocol addition

Device $6D, unit 1. All new commands are device-to-Atari 8-byte replies. Capability bit $08; combined capability byte $0F. L ($4C) AUX 1–9 requests load; P ($50) AUX 0 starts validated loaded song when USB ready; Q ($51) AUX 0 status; X ($58) AUX 0 requests stop. Response ASCII PLAY followed by state (0 idle, 1 loading, 2 loaded, 3 playing, 4 done, 5 stopped, 6 error), error (0 none, 1 file, 2 size, 3 SMF, 4 USB), song number, USB state. L acknowledges before synchronous file validation; allow retries/poll after load. No upload from Atari needed. No restart on repeated P. Firmware updates and new playback are mutually excluded during programming. Existing I/U/C and F/G/H/J retained; disk commands at $31 unchanged.

## Scope and testing

64 KiB buffered SMF formats 0 and 1, max 32 tracks, PPQN only, running status, channel messages, tempo meta events and track merge by absolute ticks; duration limited to 20 minutes. SysEx, SMPTE division and format 2 rejected. Meta events other than tempo/end-of-track ignored. End/stop sends sustain off, all notes off and all sound off on all channels; if USB disconnects, use synthesiser panic/reset. Playback uses Pico microsecond clock, not Atari frames. No seek, pause, file browser, MIDI input, arbitrary filename selection, or MIDIMATE compatibility yet. Native player C parser test source supplied; actual SDK compilation, SRAM budget, SIO load timing, multi-track playback, stop/panic and MIDI regression must be checked on the bench. Do not call this a hardware-verified release yet.

After the basic player is working, investigate MIDIMON and MIDICar compatibility separately, using the existing [advanced MIDI plan](advanced-midi.md). Keep native SD playback available.
