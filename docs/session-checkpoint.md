# Session checkpoint — 12 December 2026 AEDT

## Completed

- Repaired XEGS, SIO identification V0.1 and audible C-major V0.2 through LEKATO and Roland SC-55 passed.
- V0.3 DOS XE V1.00 boot from FAT32 BOOT.ATR passed. Local sio_test.c LED diagnostics are retained on Windows; exact original mount failure cause unknown.
- PICOUPD.XEX ran in Altirra (expected identification failure) and physical XEGS (V0.3, updater unsupported).
- V0.3.2 and V0.3.3 built with SDK 2.3.0; partition table verified; slot A readback matched the BIN.
- Initial trial V0.3.2 failed to boot. Non-trial rebuild and explicit partition 0 load restored DOS boot.
- Atari-controlled V0.3.2 → V0.3.3 update passed: preflight, flash programming, readback, reboot, new version identification, duplicate rejection and cold boot. OTG cable remained connected.
- Special thanks to Troy Schrapel (visrealm) and [PICO9918](https://github.com/visrealm/pico9918), direct inspiration for the update workflow.

## V0.3.4 — writable ATR hardware milestone (12 December 2026 AEDT)

V0.3.3 combined MIDI regression passed on the physical XEGS: SIO identification 77 73 68 73 0 3 7 3, initial USB_WAIT, audible C-major playback after reconnecting the LEKATO USB device, and final USB_DONE response 85 83 66 33 3 0 0 0 (SIO status 1). DOS XE directory access and BASIC ENTER from the repaired ATASCII listing passed. Under read-only V0.3.3, SAVE returned error 144.

V0.3.4 was compiled with ATARI_DISK_WRITE=ON, ATARI_UPDATE_FLASH=ON and ATARI_UPDATE_TBYB=ON. The operator used the SD update workflow and then demonstrated ENTER "D1:MIDITEST.LST", SAVE "D1:MIDITEST.BAS", LIST, NEW and LOAD "D1:MIDITEST.BAS" without errors. Initial writable ATR operation is hardware-confirmed. The second firmware update is operator-reported and consistent with the change in write behaviour; explicit version identification and physical slot verification remain pending. Cold-boot saved-file persistence, LIST to disk, V0.3.4 MIDI regression and failed-trial recovery remain to be tested.

## Resume here after break

1. Preserve the working writable BOOT.ATR and V0.3.4 build/package. Power off both units before exchanging the card.
2. Cold boot both units, return to BASIC, LOAD "D1:MIDITEST.BAS" and RUN. Expected SIO status 1 and 77 73 68 73 0 3 7 4. This verifies the installed version and saved-file persistence.
3. Test LIST to disk and ENTER under writable firmware; repeat USB MIDI C-major and USB_DONE checks.
4. Archive exact tested PICOUPD.XEX generator and hardware evidence; checked-in C source is still the earlier read-only client. Improve updater UI and test controlled rollback separately.
5. V0.4: D1 BOOT.ATR, D2 DEV.ATR, D3 MUSIC.ATR, D4 WORK.ATR. Keep D1 protected by default after moving development to D2. Larger ATR geometries and general MIDI commands follow.

See [firmware update procedure](firmware-update.md) and [boot disk commissioning](boot-disk.md). Keep local builds, ATRs and full flash backups; do not overwrite them. No hardware changes or routine BOOTSEL provisioning required for the next tests.

## 13 December 2026 — MiDi PICO panel milestone

Physical XEGS display confirms the new V0.3.9-style metadata/status panel and segmented meters. SONG2.MID reports PLAYING and USB 002; elapsed/total and instrument label are populated. V0.3.9 firmware source integrated from panel-v039; V0.3.8 checkpoint retained. Build/package/installed version logs and full audible and cold-boot regression still pending. See [panel checkpoint](midipico-panel.md). Next: channel label alignment, selection highlight, consolidated browser and status, then transport controls.

## Keyboard revision and proposed next milestone

CTRL-optional cursor mapping documented for all current and future hierarchies. Keyboard-only executable rebuilt byte-for-byte; all mocked tests passed again. No firmware changes. Physical test pending. Next proposed milestone: native live MIDI monitor before recording; retain existing playback and storage. See [navigation](navigation.md) and [MIDIMON proposal](midimon-roadmap.md).


## 13 December 2026 AEDT — native MIDIMON overnight checkpoint

The experimental V0.4.0 receive implementation and native Atari diagnostic are on [midimon-v040](https://github.com/royedmund/Atari-XE-Midi-Player/tree/midimon-v040), commits 9584f5c and 4384da0. The V0.3.9 player remains the baseline on main. Host queue and mocked 6502 diagnostic tests were previously reported passing; the RP2350 SDK build, updater installation, real MIDI input and playback regression remain outstanding.

The operator has selected the M-Audio Axiom 25 as the initial MIDI input controller because of bench space constraints. The Roland GAIA SH-01 will return later. Use the Axiom's physical DIN MIDI OUT to LEKATO MIDI IN, with separate appropriate Axiom power and MIDI Out From USB disabled. Retain LEKATO MIDI OUT to Roland SC-55 MIDI IN and the existing Pico 2 USB OTG/SIO arrangement. Do not change hardware or implement THRU for this initial test. The Axiom is a controller, so lack of SC-55 sound from incoming notes is expected until THRU is implemented.

### Resume in the morning

1. Preserve the existing BOOT.ATR and V0.3.9 update package. Fetch midimon-v040 and create the separate D:\Downloads\Atari-XE-Midi-Player-v040 worktree if not already created.
2. Configure with ATARI_MIDIMON=ON, tracker/SD/updater/flash/TBYB options enabled and firmware version 0.4.0. Build atari_sio_updater. Verify ARM Secure, ROM version 0.1024, TBYB not bought and hash with picotool.
3. Package build-update-040/UPDATE/ATARISIO.UPD, verify version 0.4.0 and review output before installing through PICOUPD.XEX.
4. Use the privately supplied BOOT-MIDIMON.ATR (or MIDIMON.XEX) to test with playback stopped. Check flags 09, play/release a note, then test modulation, pitch bend, rotary encoders and pads. Exact MIDI messages depend on the controller preset. Watch dropped/malformed counters and test reconnect, ESC and existing player/DOS regression.
5. Only after successful real input testing, progress to decoded scrolling events, channel filters and CTRL-optional navigation, followed by MIDI THRU and recording.

No new hardware test, firmware compilation or installation was performed during this checkpoint. The controller photograph and DOS XE boot image remain outside the public repository. The earlier Atari player source archive still requires separate import.
