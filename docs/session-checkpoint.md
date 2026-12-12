# Session checkpoint — 12 December 2026 AEDT

## Completed

- Repaired XEGS, SIO identification V0.1 and audible C-major V0.2 through LEKATO and Roland SC-55 passed.
- V0.3 DOS XE V1.00 boot from FAT32 BOOT.ATR passed. Local sio_test.c LED diagnostics are retained on Windows; exact original mount failure cause unknown.
- PICOUPD.XEX ran in Altirra (expected identification failure) and physical XEGS (V0.3, updater unsupported).
- V0.3.2 and V0.3.3 built with SDK 2.3.0; partition table verified; slot A readback matched the BIN.
- Initial trial V0.3.2 failed to boot. Non-trial rebuild and explicit partition 0 load restored DOS boot.
- Atari-controlled V0.3.2 → V0.3.3 update passed: preflight, flash programming, readback, reboot, new version identification, duplicate rejection and cold boot. OTG cable remained connected.
- Special thanks to Troy Schrapel (visrealm) and [PICO9918](https://github.com/visrealm/pico9918), direct inspiration for the update workflow.

## Resume here

1. Keep V0.3.3 running. Verify USB MIDI C-major and USB status on combined firmware. Use short diagnostics or prepared ATR rather than manual listings.
2. Archive exact tested PICOUPD.XEX generator/source and hardware evidence. C source in repo is earlier read-only client.
3. V0.3.4: build trial candidate with ATARI_UPDATE_TBYB=ON, improve updater UI and verify second consecutive SD update to opposite slot. Test controlled rollback/recovery separately. Do not assume previous accepted image remains bootable.
4. V0.3.5: test writable disposable ATR, SAVE/LOAD, cold boot persistence.
5. V0.4: D1 BOOT.ATR, D2 DEV.ATR, D3 MUSIC.ATR, D4 WORK.ATR; then larger geometries and MIDI player.

See [firmware update procedure](firmware-update.md). Working Windows build directories and flash backups stay local; do not overwrite them.
