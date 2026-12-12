# Atari XE MIDI project — resource catalogue

Maintained index of gathered tools, applications, source, disk images and research. Snapshot 13 December 2026 AEDT. Add new resources here with their original filename, provenance, purpose, compatibility status, permission and (for local files) checksum. This is an index, not a distribution of all historical software.

## Start here

- [Project README and external references](../README.md)
- [BASIC developer toolkit](../atari/basic/README.md), [historical links](../atari/basic/REFERENCES.md), [compatibility matrix](../atari/basic/COMPAT.md)
- [Terpin reference](../atari/basic/reference/terpin/README.md) and [MIDI Sequencer research](../atari/basic/reference/midiseq/README.md)
- [Native MIDIMON roadmap](midimon-roadmap.md), [experimental branch](https://github.com/royedmund/Atari-XE-Midi-Player/tree/midimon-v040), [native MIDICar SD port](midicar-sd-port.md), [compatibility checkpoint](picosio-midi-compatibility.md), [workstation design](workstation.md)
- [Issue #1 — CIO handler and BASIC recorder](https://github.com/royedmund/Atari-XE-Midi-Player/issues/1); [#2 — MIDI Sequencer port](https://github.com/royedmund/Atari-XE-Midi-Player/issues/2); [#3 — SEQ2MID research](https://github.com/royedmund/Atari-XE-Midi-Player/issues/3).

## Supplied disk inventory — verified locally

Sixteen catalogued ATR files represent ten distinct byte-level images (including six exact duplicate copies); MIDI Master II and the intact MIDI Master differ only in an ATR header byte, not in disk-sector content. The following SHA-256 values, lengths and DOS-style directory names were checked against those files in this session. Duplicate names refer to byte-identical content. Keep original files privately; this repository does not host the ATRs, historical applications or demo music. DOS directory inspection is not a boot test or proof of every file chain.

| Original filename and aliases | Bytes | SHA-256 |
|---|---:|---|
| Home Made Midi Interface.atr; Home Made Midi Interface(1).atr | 92176 | `19e4dec3906354ea64c803062bd1b4e4e709983acf503dcbc1b45cffde6fa8f1` |
| Midi Interface.atr; Midi Interface(1).atr | 92176 | `cf8a008c5f3066d704169d145d42a193fb0ffd4206de01e5dd68a74ff2d8e7c7` |
| Midi Master.atr; Midi Master(1).atr (damaged) | 92176 | `3fcb5acb22a1f706a532c9295969d5cffbcae3480fc6465fb88d8f983808df60` |
| MIDI Master(2).atr (preferred research copy; structural checks passed) | 92176 | `0d85356945095384d2ec47dc58c42f1e0e5d791e6fb8e45ddcf07bffc0f43da3` |
| MIDI Master II.atr (identical sector data to intact MIDI Master; header differs) | 92176 | `89458693b19c565c85b9b25716f11b1e01f20456c834fdbe159eeb03e7025c0a` |
| Midi Music System -basic.atr; Midi Music System -basic(1).atr | 92176 | `6ed82a6f0f4bf5450c37a1ca5af43ee1e5c2fb7b636887aa714076c3057a95ff` |
| Midi Pattern Editor 2.3.atr | 133136 | `d2b389ee58a65fc2b709425597a0958b852ba891e8da53cf68a78fddc400a91d` |
| Midi Sequencer.atr; Midi Sequencer(1).atr | 133136 | `1afede9eb7514bc160e15081a874f19033232926c3988c95502cb4e0429e54ce` |
| Midi Track III Track Stripper -basic.atr; Midi Track III Track Stripper -basic(1).atr | 92176 | `a47ad72b1edb7c2454d5cbcdeeb8c1aef4c7b35b16713740f3b3162b1187fd2e` |
| Midi Track III.atr | 92176 | `1231307266c8faa088f03a2decf286b763e661647393cd85d2620e09258d4796` |

### Directory inventory

- **Home Made Midi Interface:** DOS.SYS, DUP.SYS, MIDIHW.TXT, MIDI.BAS, MIDI.ASM. Public-domain [MIDI.ASM](../atari/basic/reference/terpin/MIDI.ASM) archived; independent rights to BASIC and article not established. Port issue #1.
- **Midi Interface:** DOS.SYS, DUP.SYS, PICLOADA, MIDICOMP.PIC, MIDIPCB.PIC, FIG1.PIC, FIG2.PIC, FIG3.PIC, DISPLAY.TXT, INDICAT.PIC, DIS320.PIC. Hardware/artwork research.
- **Midi Master:** DOS.SYS, DUP.SYS, MPLAY, APLAY, DXV, CZV, SPLIT, PRELUDE1.AMS, PRELUDE2.AMS, JESU.MC, HENRY8.MC, FUZZYWAH.CZ, WICKED.DX, MEDIEVAL.CZ, STRING.CZ, SWEEPWAH.CZ, CZMENU, ORCSTRNG.CZ, SEQ, MINUET.SEQ, BRANDEN.SEQ, DX7V, MASTER. Sequencer/patch editor research.
- **Midi Music System:** DOS.SYS, DUP.SYS, AUTORUN.SYS, A.HLP, P.HLP, M.HLP, C.HLP, T.HLP, S.HLP, L.HLP, D.HLP, F.HLP, H.HLP, K.HLP, E.HLP, MAPLE.MUS, BEE.MUS, VALKYRIE.MUS. Composition/phrase design reference.
- **Midi Pattern Editor 2.3:** DOS.SYS, DUP.SYS, MPE2V3.COM, DEMOMPE.CAP, CASIO680.CAP, GUITAR.MPE, HARDMU.MPE, MALASE.MPE, JMJARR.MPE, PIANSO.MPE, ORGAN.MPE, SCHODY.MPE, FROMAM.MPE, GHOST.MPE, MIDITSO1.COM, MIDITSO2.COM, MDTESTY.CAP. Pattern editing and file-format research; enhanced density.
- **Midi Sequencer:** DOS.SYS, SEQ.COM, ZLACZE.PIC, ALWAYS.SEQ, ENOLA.SEQ, ORLEANS.SEQ, S1.SEQ, S2.SEQ, S3.SEQ, S4.SEQ, FCOPY.COM. Port #2, format #3; enhanced density.
- **Midi Track III Track Stripper:** DOS.SYS, DUP.SYS, RAMDISK.COM, HOOK.BAS, AUTORUN.SYS. BASIC and track extraction research; verify rights.
- **Midi Track III:** no recognizable DOS 2-style directory at standard sectors; inspect boot/filesystem in Altirra, do not assume empty disk.

Locally extracted research files: MIDI.ASM (exact original Terpin source archived above); terpin-midi.asm (local derivative, not a separate upstream release); MIDI-Sequencer-original-interface.png (decoded ZLACZE.PIC; local research only, not redistributed). Retain original ATRs outside GitHub; this catalogue does not itself back them up.

### Earlier session resources (recorded filenames; not remounted or reverified in this audit)

- DOS_XE_v1.00_1988_Atari.atr and Atari_DOS_XE_XF551_Disk_Drive_Owners_Manual.pdf — boot and DOS reference; [boot setup](boot-disk.md).
- miditrack_iii.atr and MidiTrack III Manual.pdf — earlier supplied research; identity relative to the current Midi Track III.atr is unverified.
- mcp1.6a-midimate-bundle.xex, mcp1.6a-midicar-bundle.xex — earlier MIDICar tests; original legacy transport not verified compatible; [checkpoint](midicar-sd-port.md).
- MIDIPICO-PANEL-source.zip, MIDIPICO-PANEL.XEX, BOOT-PANEL.ATR — earlier project deliverables; see [panel record](midipico-panel.md).
- BOOT.ATR, DEV.ATR, MUSIC.ATR, WORK.ATR — [storage layout](storage.md); planned drives beyond D1 are not all implemented.
- PICOUPD.XEX and UPDATE/ATARISIO.UPD — Atari-initiated firmware update; [procedure](firmware-update.md). Preserve tested packages privately; these names do not imply every build is tracked.

## External applications and hardware projects

| Resource | Use / status |
|---|---|
| [MIDIMuse / MIDIMON](https://github.com/ivop/midimuse/tree/master/software/midimon), [main.s](https://github.com/ivop/midimuse/blob/master/software/midimon/main.s) | Native input adaptation; main source public domain per prior review, separate assets need checks |
| [MIDICar Player](https://github.com/GSoftwareDevelopment/MIDICar-Player), [MIDI-SIO](https://github.com/GSoftwareDevelopment/MIDI-SIO) | Native SD player and legacy drivers |
| [MyTek SIO2MIDI / MIDI XEL II](https://ataribits.weebly.com/midi.html), [Brewing Academy](https://thebrewingacademy.com/products/midi-for-your-atari-8-bit-400-800-xl-xe-xel-xld) | Historical interfaces and software; no verified legacy compatibility |
| [Terpin interface](https://atari8.com/hardware/diy-midi-interface), [original discussion 1](https://usenet.trashworldnews.com/?thread=433476), [discussion 2](https://usenet.trashworldnews.com/?thread=433457) | BASIC/CIO driver reference |
| [Atarimania MIDI FAQ](https://www.atarimania.com/machines/atari-400-800-xl-xe/faq/55), [MIDI Music System review](https://www.atarimagazines.com/v8n1/midimaxreview.php) | MIDITrack, MIDI Master, MPE, MIDI Sequencer, Recorder MIDI, MIDI-Play, MIDIMATE/MIDIMax |
| [Atari Music Composer](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-music-composer-15784) | Original workstation inspiration |
| [MidiJoy](https://github.com/fredlcore/midijoy), [Super MidiJoy](https://github.com/gopalmetro/super_midijoy) | Live performance/recording; latter link previously unverified |
| [POKEY2MIDI](https://github.com/1ucasvb/pokey2midi), [RASTER Music Tracker](https://github.com/raster-atari-org/RASTER-Music-Tracker), [sequeNES](https://github.com/jtfmumm/sequeNES) | Conversion and tracker/pattern ideas; not native Pico compatibility |
| [David Snow MIDI programs](https://davidsnowmusic.org/atari_midi_programs.html) | ST/Falcon algorithmic music inspiration, not XE software |
| [A8 Pico SIO](https://github.com/woj76/a8-pico-sio), [AtariAge discussion](https://forums.atariage.com/topic/368839-new-project-pico-based-sio-device/), [SIO2SD](https://sio2sd.org/hardware/index.html), [FujiNet](https://github.com/FujiNetWIFI/fujinet-platformio) | Disk and SIO implementation research; see respective licences |
| [PICO9918](https://github.com/visrealm/pico9918) | Troy Schrapel's updater inspiration |
| [TRS-80 Orchestra MIDI](https://github.com/royedmund/TRS-80-Model-III-Orchestra-Midi), [TRS-80 workstation](https://github.com/royedmund/TRS-80-Model-III-Workstation-Midi), [DEC AlphaStation MIDI](https://github.com/royedmund/DEC-AlphaStation-255-VMS-7.3-Serial-Midi-Port) | Related project experience, reusable architectural ideas |

External links retained from earlier research; not freshly availability- or licence-checked in this catalogue update.

## Development tools and technical references

| Tool | Role |
|---|---|
| [Altirra](https://www.virtualdub.org/altirra.html) | Atari emulation, debugger, disk explorer |
| [Atari800](https://github.com/atari800/atari800) | Alternative emulator |
| [MADS](https://mads.atari8.info/), [Mad Pascal](https://github.com/tebe6502/Mad-Pascal) | 6502 assembly and native Pascal development |
| [Pico SDK](https://github.com/raspberrypi/pico-sdk), ARM GCC, CMake, Ninja, picotool | Firmware build/flash; see [build procedure](build.md) |
| pico_fatfs | Local FatFs dependency; local path/build flags documented in build and storage guides; upstream identity not reverified here |
| Python 3, Git, Windows PowerShell | Build utilities, file conversion, repository workflow |
| [6502.org](https://6502.org/tutorials/), [WUDSN](https://www.wudsn.com/index.php/productions-atari800/tutorials) | Assembly and Atari graphics |
| [De Re Atari](https://www.atariarchives.org/dere/displayfile.php?file=chapter8%2FCH8PRG6.SRC), [SIO specification](https://www.atarimax.com/jindroush.atari.org/asio.html), [ATR format](https://x868k.com/retro/a8/atr.html), [FujiNet wiki](https://fujinet.online/wiki/), [Pico documentation](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html) | OS, electrical and storage programming references |

## Native tools already tracked on main

- Atari BASIC: [MIDITEST.BAS](../atari/MIDITEST.BAS), [MIDIPLAY.BAS](../atari/MIDIPLAY.BAS), [MIDIDIR.BAS](../atari/MIDIDIR.BAS), [MIDILIB.BAS](../atari/basic/MIDILIB.BAS), [MIDIDEMO.BAS](../atari/basic/MIDIDEMO.BAS), [MIDISD.BAS](../atari/basic/MIDISD.BAS).
- Atari native source: [miditest.c](../atari/miditest.c), [picosd.pas](../atari/picosd.pas), [picoupd.c](../atari/picoupd.c), [sio.s](../atari/sio.s).
- Host scripts: [asm6502.py](../tools/asm6502.py), [build_picosd.py](../tools/build_picosd.py), [export_basic_sdk.py](../tools/export_basic_sdk.py), [export_midi_dir.py](../tools/export_midi_dir.py), [make_midi_demo.py](../tools/make_midi_demo.py), [package_update.py](../tools/package_update.py), [prepare_boot.py](../tools/prepare_boot.py).
- [Firmware source](../firmware), [host tests](../tests), [technical documentation](.).
- Proposed, not delivered: SEQ2MID, native CIO M: driver, MIDI recorder and BASIC pattern sequencer.

## From historical research to native applications

[Historical concept integration roadmap](historical-concepts.md) records how the collected projects inform our own applications, alongside separate legacy port and preservation work.

## Maintenance

Add discoveries with link or private filename, original author, licence status, what we learned and port/format-test status. Keep historic binaries, manuals, arrangements and disk images private unless permission is established; never infer that a porting candidate is already compatible. No firmware or application change in this catalogue update.

- [MIDITrack III Track Stripper — decoded BASIC and raw disk format research](../atari/basic/reference/mt3strip/README.md). Duplicate ATR checksum confirmed; cross-checked against earlier MT3 image. [Atari BASIC token table](https://slackware.uk/~urchlay/repos/bw-atari8-tools/tree/bas.h?h=0.2.1&id=d4942ad6efac89f7228264d8c124c0ae9c47245f) and [atariconv](https://github.com/mistalro/atariconv) are additional BASIC research resources.

- [MIDI Master — application inventory, disk corruption finding and historical manuals](../atari/basic/reference/midimaster/README.md). Earlier copies damaged; replacement MIDI Master(2).atr passes XEX structural checks. Runtime testing pending. [Atarimania original title entry](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-midi-master-18625).

- [MIDI Master II (1992)](https://www.atarimania.com/games/atari-400-800-xl-xe-utilities-midi-master-ii-41079) — Gralin International re-release, commercial as catalogued. Supplied ATR contains identical disk data to the good MIDI Master copy; see [comparison](../atari/basic/reference/midimaster/README.md#midi-master-ii-1992--supplied-image-comparison).

- [1991 MIDI interface artwork and Atari Artist BASIC loader](../atari/basic/reference/midiinterface/README.md) — duplicate verified, all five compressed pictures decoded. [Koala picture format](https://old-file-viewer.bobpritchett.com/docs/atari-8-bit-picture-format) and [RECOIL](https://recoil.sourceforge.net/) added as graphics resources.

## Four-drive starter set — prepared offline

[Disk preparation, manifest and reproduction instructions](four-drive-starter.md) for BOOT.ATR, DEV.ATR, MUSIC.ATR and WORK.ATR. Host structure checks passed; emulator and physical multi-drive operation remain unverified. The private ATR binaries are not in GitHub; firmware remains D1-only.
