# ATR disk library

All newly created ATR images and updates belong under this top-level DISKS directory. It is a local development library, not the runtime SD-card directory. Git tracks the catalogue, documentation and explicitly cleared public images; private DOS XE-derived images are ignored by default.

| Local master | Drive | Purpose | Access |
|---|---|---|---|
| BOOT.ATR | D1: | DOS XE, stable utilities and PICOUPD.XEX | Protected |
| DEV.ATR | D2: | Experimental utilities and development | Read/write |
| MUSIC.ATR | D3: | MIDI files and compositions | Read/write |
| WORK.ATR | D4: | User work and tests | Read/write |

The masters in the initial private library are the original four-drive starter set, not copies of the operator's current live SD files. archive/ preserves seven historical/candidate images, including DEV-TRANSFER.ATR with IMPORT2/EXPORT2; it has not been promoted to DEV.ATR. Do not overwrite the operator's newer images or work. Keep a backup and copy only the selected, compatible image to the FAT32 root under its runtime filename. The SD card also retains /MIDI, /UPDATE/ATARISIO.UPD and /TRANSFER. Firmware paths are unchanged.

## Lifecycle

1. Build new candidates into staging/<version>/ (use unique paths; never overwrite a master).
2. Validate exact geometry, DOS XE allocation and file inventory using the existing inspector, then test in Altirra and on real hardware. Record SHA-256, image contents, compatible firmware, protection and test status. The versioned manifest.json is the reference for the original eleven images; update the catalogue deliberately when promoting a new master, retain historical hashes.
3. Archive the old master with a unique versioned name before promotion. Keep live WORK.ATR backups private; never replace user work with an empty template.
4. Publish binaries in public/ only when every embedded payload, boot sector and asset is cleared for redistribution. Never force-add ignored private ATRs or private ZIP archives. No DOS XE binaries published here.

## Validate

From the repository root:
```powershell
python tools/validate_disks.py
```
This requires the private library images to be present; a public clone can use --allow-missing to check any present catalogued files, but that does not verify absent files. Run ordinary Python, not -O. The checker is read-only and specialised to the 720 x 128 DOS XE geometry. All eleven supplied images passed host geometry, allocation, inventory and SHA-256 checks on 13 December 2026. This is not an emulator or physical test. The original four-drive manifest remains at [docs/four-drive-manifest.json](../docs/four-drive-manifest.json) as historical evidence.

See [four-drive preparation](../docs/four-drive-starter.md), [storage architecture](../docs/storage.md) and [file-transfer commissioning branch](https://github.com/royedmund/Atari-XE-Midi-Player/tree/file-transfer-v040). V0.3.9 main remains the baseline; four-drive and file-transfer firmware is experimental and MIDIMON remains paused.
