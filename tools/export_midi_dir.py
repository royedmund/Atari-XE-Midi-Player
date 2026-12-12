#!/usr/bin/env python3
"""Export the Atari directory menu with native ATASCII EOL, without touching songs."""
from pathlib import Path
import argparse
p=argparse.ArgumentParser()
p.add_argument("output",type=Path,nargs="?",default=Path("player-demo/MIDIDIR.LST"))
args=p.parse_args()
src=Path(__file__).resolve().parents[1]/"atari"/"MIDIDIR.BAS"
lines=src.read_bytes().splitlines()
assert all(len(line)<=120 for line in lines), "BASIC line too long"
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_bytes(b"\x9b".join(lines)+b"\x9b")
print(args.output.resolve())
