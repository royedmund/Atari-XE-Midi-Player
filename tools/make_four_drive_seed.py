"""Create the original MiDi PICO four-drive seed files from native BASIC source."""
import argparse
from pathlib import Path
from build_disks import atascii

ROOT = Path(__file__).resolve().parents[1]

def smf(chords, duration):
    events = bytearray.fromhex("00 ff 51 03 07 a1 20 00 c0 00")
    for chord in chords:
        for note in chord:
            events.extend((0, 0x90, note, 90))
        for i, note in enumerate(chord):
            events.extend(duration if i == 0 else b'\x00')
            events.extend((0x80, note, 0))
    events.extend(b'\x00\xff\x2f\x00')
    return bytes.fromhex("4d546864000000060000000100604d54726b") + len(events).to_bytes(4, "big") + events

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path, nargs="?", default=ROOT / "DISKS/staging/seed")
    a = p.parse_args()
    a.output.mkdir(parents=True, exist_ok=False)
    for d in ("DEV", "MUSIC", "WORK"):
        (a.output / d).mkdir()
    src = ROOT / "atari" / "basic"
    lib = (src / "MIDILIB.BAS").read_text(encoding="ascii").strip()
    (a.output / "DEV/MIDILIB.LST").write_bytes(atascii(lib))
    for n in ("MIDIDEMO", "MIDISD"):
        rows = (src / (n + ".BAS")).read_text(encoding="ascii").strip()
        (a.output / "DEV" / (n + ".LST")).write_bytes(atascii(rows + "\n" + lib))
    texts = {
        "DEV/README.TXT": """MIDI PICO DEVELOPMENT DISK
ENTER MIDIDEMO.LST FROM BASIC
MIDILIB.LST IS THE GOSUB LIBRARY
MIDISD.LST CONTROLS SD PLAYBACK
MIDIMON.XEX REQUIRES EXPERIMENTAL
INPUT FIRMWARE; TEST BEFORE USE
PICOUPD.XEX IS A FIRMWARE UPDATER
DO NOT RUN IT AS A DIAGNOSTIC""",
        "MUSIC/README.TXT": """MIDI PICO MUSIC DISK
SCALE.MID AND CHORDS.MID ARE
ORIGINAL STANDARD MIDI TEST FILES
CURRENT PLAYER READS FAT32 /MIDI
COPY FILES OUT TO SD MIDI FOLDER
ATR PLAYBACK IS A FUTURE FEATURE""",
        "WORK/README.TXT": """MIDI PICO WORK DISK
GENERAL PURPOSE WRITABLE STORAGE
USE D4 FOR BASIC AND PROJECT FILES
BACK UP BEFORE HARDWARE TESTING""",
        "WORK/DISKTEST.LST": """10 PRINT "PICO WORK DISK TEST"
20 PRINT "READ TEST PASSED"
30 END""",
    }
    for name, text in texts.items():
        (a.output / name).write_bytes(atascii(text))
    (a.output / "MUSIC/SCALE.MID").write_bytes(smf([(n,) for n in (60,62,64,65,67,69,71,72)], b'\x60'))
    (a.output / "MUSIC/CHORDS.MID").write_bytes(smf([(60,64,67),(65,69,72),(67,71,74),(60,64,67)], b'\x81\x40'))

if __name__ == "__main__":
    main()
