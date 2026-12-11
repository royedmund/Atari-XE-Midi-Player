"""Seed an existing standard Atari DOS 2.0S 90 KiB boot ATR, without modifying it."""
import argparse
from pathlib import Path
import struct

def prepare(template, output, listing):
    raw = bytearray(template.read_bytes())
    if len(raw) != 92176 or raw[:8] != bytes.fromhex("96 02 80 16 80 00 00 00"):
        raise ValueError("Expected canonical 720-sector, 128-byte ATR")
    if raw[15] & 1 or raw[8]:
        raise ValueError("Protected or nonstandard ATR")
    def sec(n):
        return memoryview(raw)[16+(n-1)*128:16+n*128]
    vt = sec(360)
    if vt[0] != 2 or int.from_bytes(vt[1:3], "little") != 707:
        raise ValueError("Not a standard DOS 2.0S VTOC")
    if not sec(1)[1]:
        raise ValueError("Missing boot sector count")
    def free(n):
        return bool(vt[10+n//8] & (128 >> (n%8)))
    allowed = [n for n in range(4,720) if not 360<=n<=368]
    available = [n for n in allowed if free(n)]
    if len(available) != int.from_bytes(vt[3:5],"little"):
        raise ValueError("Inconsistent DOS free-sector bitmap")
    entries = [sec(361+i//8)[(i%8)*16:(i%8+1)*16] for i in range(64)]
    if not any(e[0]&0x40 and bytes(e[5:16])==b"DOS     SYS" for e in entries):
        raise ValueError("DOS.SYS missing")
    name=b"MIDITESTLST"
    if any(e[0]&0x40 and bytes(e[5:16])==name for e in entries):
        raise ValueError("MIDITEST.LST already exists")
    slot=next((i for i,e in enumerate(entries) if e[0] in (0,0x80)),None)
    text=listing.read_text(encoding="ascii").splitlines()
    data=b"".join(line.encode("ascii")+b"\x9b" for line in text)
    count=(len(data)+124)//125
    if slot is None or not count or count>len(available):
        raise ValueError("No directory slot or insufficient free space")
    chain=available[:count]
    for i,n in enumerate(chain):
        chunk=data[125*i:125*(i+1)]
        nxt=chain[i+1] if i+1<count else 0
        s=sec(n); s[:]=bytes(128); s[:len(chunk)]=chunk
        s[125]=(slot<<2)|(nxt>>8); s[126]=nxt&255; s[127]=len(chunk)
        vt[10+n//8]&=~(128>>(n%8))
    vt[3:5]=struct.pack("<H",len(available)-count)
    e=entries[slot]; e[:]=bytes(16); e[0]=0x42
    e[1:5]=struct.pack("<HH",count,chain[0]); e[5:16]=name
    with output.open("xb") as out:
        out.write(raw)
    print(f"{output}: MIDITEST.LST, {len(data)} bytes, {count} sectors")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("template",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--listing",type=Path,default=Path(__file__).resolve().parents[1]/"atari"/"MIDITEST.BAS")
    a=p.parse_args()
    prepare(a.template,a.output,a.listing)
