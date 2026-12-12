#!/usr/bin/env python3
"""Create an original short GM test tune (SMF format 0) and ATASCII menu."""
import argparse
from pathlib import Path
import struct

def vlq(n):
    out = [n & 127]
    n >>= 7
    while n:
        out.insert(0, (n & 127) | 128)
        n >>= 7
    return bytes(out)

def demo():
    events = bytearray()
    def event(delta, *data):
        events.extend(vlq(delta))
        events.extend(data)
    event(0, 0xff, 0x51, 3, 0x07, 0xa1, 0x20)
    event(0, 0xc0, 0)
    event(0, 0xc1, 48)
    for root, melody in [(48,[60,64,67,72]),(53,[65,69,72,76]),(55,[67,71,74,79]),(48,[72,67,64,60])]:
        event(0, 0x91, root, 52)
        for i,note in enumerate(melody):
            event(0 if i == 0 else 24, 0x90, note, 88)
            event(72, 0x80, note, 0)
        event(24, 0x81, root, 0)
    event(0, 0xff, 0x2f, 0)
    return b"MThd"+struct.pack(">IHHH",6,0,1,96)+b"MTrk"+struct.pack(">I",len(events))+events

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("output",type=Path,help="staging directory; not an ATR")
    args=ap.parse_args()
    out=args.output
    midi=out/"MIDI"
    midi.mkdir(parents=True,exist_ok=True)
    song=midi/"SONG1.MID"
    if song.exists():
        raise SystemExit(f"Refusing to overwrite {song}")
    song.write_bytes(demo())
    src=Path(__file__).resolve().parents[1]/"atari"/"MIDIPLAY.BAS"
    (out/"MIDIPLAY.LST").write_bytes(b"\x9b".join(src.read_bytes().splitlines())+b"\x9b")
    print(f"Created {song} and {out/'MIDIPLAY.LST'}")
if __name__=="__main__":
    main()
