# Session checkpoint — 12 December 2026 AEDT

## Completed tonight

- Atari XE repaired and 4464 RAM socketed.
- SIO prototype commissioned after resolving a 3.3 V rail issue.
- V0.1 identification and V0.2 native USB MIDI C-major playback passed on real hardware, using UART0 and the 74HCT244N, LEKATO and SC-55.
- V0.2 baseline preserved at commit 4a1185596361989753b748572c261db483668011.
- V0.3 optional MicroSD D1: source added; not yet compiled or tested.
- Supplied DOS XE V1.00 ATR inspected, geometry confirmed as 720 x 128 bytes. Working copy named BOOT.ATR; original and manual kept outside the repository.

## Resume here

1. Connect six-pin 3.3 V MicroSD breakout: 3V3 physical 36, CS GP17/22, MOSI GP19/25, CLK GP18/24, MISO GP16/21, GND physical 23.
2. Use a spare FAT32 card with a copy of the supplied DOS XE image named BOOT.ATR. Preserve the original.
3. Pull main and follow [boot disk setup](boot-disk.md); compile with writes OFF.
4. Flash, power Pico first, boot Atari without OPTION, enter DOS and verify disk reads. If DOS XE needs additional drive commands, debug before enabling writes.
5. Enable writes only on the disposable copy; test SAVE, LOAD, LIST, ENTER and cold-reboot persistence.
6. Confirm existing C-major scale and USB status still work with disk firmware.
7. Proceed to multiple drives, then general-purpose MIDI commands.

No disk boot, file access or persistence success has yet been demonstrated. No further firmware change in this checkpoint. The Atari DOS XE manual and disk image are user-supplied references and are not committed.
