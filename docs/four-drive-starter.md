# Four-drive starter set — 13 December 2026 AEDT

The private MiDi-PICO-Four-Drive-Starter.zip was created for the operator, with four 92176-byte ATR images (720 physical sectors x 128 bytes), native DOS XE filesystem, original demo MIDI files, seed directory, reconstruction script and README. The four images and their private source disks are **not** distributed through GitHub. The [manifest](four-drive-manifest.json) records exact original output hashes, sizes, free 250-byte file-data blocks, access flags and file inventory.

| Drive | Image | Purpose | Access flag | Files | Free blocks |
|---|---|---|---|---:|---:|
| D1 | BOOT.ATR | DOS XE and system/player utilities | Protected | 12 | 83 |
| D2 | DEV.ATR | Experimental MIDIMON, updater, diagnostics and BASIC toolkit | Writable | 9 | 274 |
| D3 | MUSIC.ATR | Original SCALE.MID and CHORDS.MID, README | Writable | 3 | 341 |
| D4 | WORK.ATR | BASIC disk-test listing and README | Writable | 2 | 343 |

BOOT is a sector-identical copy of the earlier keyboard-enabled BOOT-KEYS.ATR, apart from setting ATR header byte 15 bit 0. DEV imports existing MIDIMON.XEX, PICOUPD.XEX, DOSPROBE.XEX, PICOSD.DRV and MIDITEST.BAS from the operator's BOOT-MIDIMON.ATR. The monitor requires matching experimental firmware. The boot image retains legacy test apps; their compatibility is not guaranteed.

## Reproduce privately

Input images from the operator's previous downloads:
- BOOT-KEYS.ATR SHA-256 7902a0d07b25caafd9873fc86037e9198c79b7c8deb234615bd5753fbfc5fea1
- BOOT-MIDIMON.ATR SHA-256 55cd695a90086f94b3a5b5454c3e731751b70f47a2faeeff6fa3d914a07d2a99

From repository root, with the above files available locally, run separate single-line commands in PowerShell:

    python tools/make_four_drive_seed.py DISKS/staging/seed
    python tools/build_disks.py DISKS/archive/BOOT-KEYS.ATR DISKS/archive/BOOT-MIDIMON.ATR DISKS/staging/four-drive --seed DISKS/staging/seed

Alternatively supply the original starter ZIP's seed directory to the second command. The original reconstruction script was verified locally against that seed directory, reproducing all four images and manifest byte-for-byte. The repository seed helper derives the same test content from current BASIC sources and original note sequences; later source edits may change hashes. Compare generated manifest with the reference; the newly added seed helper has not yet been independently executed in this sync. The builder is narrowly scoped, assertion-based and not a general DOS XE formatter; run ordinary Python (not -O) and never use live disks or untrusted inputs. It refuses to overwrite existing ATRs. Preserve original boot disks separately.

## Validation and use

Host checks covered file maps, directory chains, sector labels, allocation bitmaps and payloads. Original demo MIDI files use SMF format 0, 96 PPQN. Emulator and physical runtime validation of this set remain pending. Use Altirra D1-D4 to test directory reads, ENTER D2:MIDIDEMO.LST, ENTER D4:DISKTEST.LST, SAVE D4:DISKTEST.BAS, then cold boot and LOAD to confirm persistence. Do not run the updater during a disk test. Native SIO MIDI commands require the Pico or a mock.

Main firmware remains D1-only; the experimental file-transfer-v040 branch implements four-drive firmware and per-drive access policy, with physical validation pending. All future disk builds belong in [DISKS](../DISKS/README.md). Current playback reads FAT32 /MIDI, not MUSIC.ATR: copy the original demos from the seed MUSIC directory to /MIDI separately if desired. Keep the existing working BOOT.ATR backed up; never overwrite a newer version or unsaved work. Power down before exchanging SD. No firmware changes in this checkpoint.
