# V0.3.6 — MIDI directory listing and numbered selection

Inspired by the user-supplied SIO2SD Configurator v35 manual (Paweł Nowak / Pajero / Madteam, 2008–2012), particularly the lower filename window, paging and selection described on pages 1–2 and 6. The supplied Sio2SD Boot Loader Cfg Tools note also describes cursor/RETURN selection and SPACE to refresh. The DasSD text describes an 8.3 and long-name directory view. These are design references only; no supplied binary, manual, or source has been copied or redistributed. Our private SIO commands are not SIO2SD-compatible. Credit also remains with Troy Schrapel for the existing update workflow.

## User workflow

Copy ordinary MIDI files directly into the FAT32 root MIDI directory. No requirement to name them SONG1.MID etc. V0.3.5's MIDIPLAY.BAS remains compatible with numbered songs; the new MIDIDIR.BAS uses the actual directory. No new disk image is required; import the menu into the existing BOOT.ATR once.

From the Windows repo root, build the directory-enabled trial candidate:
    
    git pull
    cmake -S firmware -B build-update-036 -G Ninja -DPICO_BOARD=pico2 -DPICO_FATFS_PATH="D:/Downloads/pico_fatfs" -DATARI_BUILD_UPDATER=ON -DATARI_UPDATE_FLASH=ON -DATARI_UPDATE_TBYB=ON -DATARI_DISK_WRITE=ON -DATARI_SD_PLAYER=ON -DATARI_FW_MAJOR=0 -DATARI_FW_MINOR=3 -DATARI_FW_PATCH=6
    cmake --build build-update-036 --target atari_sio_updater
    & $picotool info -a .\build-update-036\atari_sio_updater.uf2
    python .\tools\package_update.py .\build-update-036\atari_sio_updater.bin .\build-update-036\UPDATE\ATARISIO.UPD
    python .\tools\export_midi_dir.py

ROM version should be 0.774, TBYB not bought, hash verified; package must report version 0.3.6. Do not install if build or verification fails. Keep the previous build/package and back up BOOT.ATR. Copy build-update-036/UPDATE/ATARISIO.UPD into the SD card UPDATE folder, with power off. Existing PICOUPD.XEX installs it. Do not provision again with BOOTSEL.

The exporter creates D:\Downloads\Atari-XE-Midi-Player\player-demo\MIDIDIR.LST (ATASCII $9B line endings) without creating or overwriting songs. Import into existing BOOT.ATR in Altirra using binary transfer, then NEW, ENTER "D1:MIDIDIR.LST", SAVE "D1:MIDIDIR.BAS". On hardware LOAD "D1:MIDIDIR.BAS" and RUN. The program checks directory capability before calling it.

Menu: positive file number loads that entry; 0 plays, -1 next page, -2 previous page, -3 stop, -4 status, -5 refresh, -9 exit. Ten entries per page. Stop before selecting another file. The list is not sorted; numbering is valid until refresh/power-cycle. Files need not fit Atari RAM, but the existing 64 KiB Pico song limit remains. Unsupported SMFs are listed and rejected at load.

## Private SIO protocol

Device $6D unit 1. Existing I/U/C, L/P/Q/X and updater commands unchanged. I capabilities now $1F ($10 directory). D ($44), 40-byte read reply, AUX 0 refreshes snapshot; AUX 1–64 retrieves one row. ACK is sent before scanning, COMPLETE after scanning. Directory reply: bytes 0–3 DIR!, 4 error (0 OK, 1 missing folder, 2 I/O, 3 invalid index), 5 count, 6 requested index, 7 truncation flag, 8–39 printable ASCII label, NUL-padded unless full. N ($4E) with AUX 1–64 loads selected entry from cached snapshot, returns existing 8-byte PLAY response; invalid/busy selection NAK. Legacy L still opens SONG1.MID through SONG9.MID independently of directory. Firmware update busy blocks D/N. Disk and directory access remain on core 0, music scheduling on core 1.

Snapshot includes at most 64 regular .MID/.MIDI entries (case-insensitive), excluding hidden/system files and subdirectories; scan at most 1024 entries and report truncation. With long-name FatFs enabled, display up to 32 printable ASCII characters, use short alias for actual open; if LFN is disabled, only FAT short aliases are available (a .MIDI file may appear as .MID). Non-ASCII display bytes become '?'; long names show trailing '~'. FAT32 only; no card hot-swap. Existing local library's actual FF_USE_LFN setting must be checked on the bench. No modification to SD directory contents.

## Validation still required

New source is experimental; Pico SDK compile, directory response and actual MIDI playback are not yet verified. Test empty/missing directory, mixed files, names with spaces, >10 entries, >64 entries, selection, stop, refresh, existing V0.3.5 numbered songs, writable ATR regression and cold boot. Future: cursor highlight, RETURN, joystick, subfolders and full filename browser. Keep MIDIMON/MIDICar compatibility as a separate later project.
