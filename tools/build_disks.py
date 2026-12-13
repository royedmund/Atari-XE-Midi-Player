"""Prepare native DOS XE 90 KiB data images from a user's own DOS XE template.
Not an emulator-tested formatter. Do not use on an existing disk in place.
"""
from pathlib import Path
import struct, hashlib, argparse, json

HEADER=bytes.fromhex('96028016800000000000000000000000')
SIZE=92176

def u16(b,o=0): return int.from_bytes(b[o:o+2],'little')
def w16(b,o,v): b[o:o+2]=v.to_bytes(2,'little')
def block(b,n):
    assert 1<=n<=359
    off=16+(2*n-1)*128
    return memoryview(b)[off:off+256]
def name83(n):
    a,_,e=n.partition('.')
    assert 1<=len(a)<=8 and len(e)<=3 and n==n.upper()
    return (a.ljust(8)+e.ljust(3)).encode('ascii')
def pretty(b): return b[:8].decode('ascii').strip()+('.'+b[8:].decode('ascii').strip() if b[8:].strip() else '')
def read_image(p):
    b=bytearray(Path(p).read_bytes())
    if len(b)!=SIZE or b[:8]!=HEADER[:8] or b[16]!=0x58 or bytes(block(b,4)[:4])!=b'\x01\x01\x61\x01':
        raise ValueError('Not the expected single-density DOS XE layout')
    return b

def inspect(b):
    v=block(b,4); vol=bytes(v[8:10]); free={i+1 for i in range(352) if v[10+i//8]&(128>>(i%8))}
    assert len(free)==u16(v,4)
    assert all(i>=6 for i in free)
    used={1,2,3,4}; files={}; n=5; seq=0
    def claim(n):
        assert 5<=n<=352 and n not in used and n not in free, ('invalid/duplicate block',n)
        used.add(n); return block(b,n)
    while n:
        d=claim(n); assert bytes(d[250:])==b'\0\0'+vol+bytes([seq,255])
        for i in range(5):
            e=d[49*i:49*(i+1)]
            if not e[0]&0x40: continue
            nm=pretty(bytes(e[1:12])); assert nm not in files
            count=u16(e,12)+(1 if e[14] else 0); size=u16(e,12)*250+e[14]; lab=bytes(e[15:19]); assert lab[2:]==vol
            data=bytearray(); seen=0
            for j in range((count+124)//125):
                m=claim(u16(e,19+2*j)); assert bytes(m[250:])==lab+bytes([j,128])
                for k in range(min(125,count-seen)):
                    dta=claim(u16(m,k*2)); assert bytes(dta[250:])==lab+seen.to_bytes(2,'little');data.extend(dta[:250]);seen+=1
            assert seen==count
            files[nm]=bytes(data[:size])
        n=u16(d,248);seq+=1
    assert used|free==set(range(1,353)), ('unaccounted blocks',set(range(1,353))-(used|free))
    return files,len(free)

def make_data(template, files, vol):
    b=bytearray(SIZE); b[:16]=HEADER
    # Preserve the user's DOS XE disk drive table and boot-sector layout.
    # No DOSXE.SYS is placed on data disks: these are not boot images.
    b[16:16+384]=template[16:16+384]
    v=block(b,4); v[:10]=bytes(block(template,4)[:10]);v[8:10]=vol
    free=set(range(6,353)); root=5
    def alloc():
        if not free: raise ValueError('disk full')
        n=min(free);free.remove(n);return n
    dirs=[root]+[alloc() for _ in range((len(files)-1)//5)] if files else [root]
    for j,n in enumerate(dirs):
        d=block(b,n);w16(d,248,dirs[j+1] if j+1<len(dirs) else 0);d[250:]=b'\0\0'+vol+bytes([j,255])
    for i,(nm,data) in enumerate(files.items()):
        if not data: raise ValueError('empty file not supported by this seed tool')
        fid=i+1; lab=fid.to_bytes(2,'little')+vol; count=(len(data)+249)//250
        maps=[alloc() for _ in range((count+124)//125)]
        for j,n in enumerate(maps):
            m=block(b,n);m[250:]=lab+bytes([j,128])
            for k in range(min(125,count-j*125)):
                ix=j*125+k; q=alloc(); w16(m,2*k,q);dta=block(b,q);chunk=data[ix*250:(ix+1)*250];dta[:len(chunk)]=chunk;dta[250:]=lab+ix.to_bytes(2,'little')
        d=block(b,dirs[i//5]); e=d[49*(i%5):49*(i%5+1)];e[0]=0x40;e[1:12]=name83(nm);w16(e,12,len(data)//250);e[14]=len(data)%250;e[15:19]=lab
        for j,n in enumerate(maps):w16(e,19+2*j,n)
        e[43:47]=bytes.fromhex('b134b134') # date fields from original disk convention
    w16(v,4,len(free));w16(v,6,len(files))
    for n in free:v[10+(n-1)//8]|=128>>((n-1)%8)
    actual,_=inspect(b); assert actual==files
    return b

def atascii(text):return ('\x9b'.join(text.strip().splitlines())+'\x9b').encode('latin-1')

def main():
    p=argparse.ArgumentParser();p.add_argument('boot',type=Path);p.add_argument('monitor',type=Path);p.add_argument('output',type=Path,nargs='?',default=Path(__file__).resolve().parents[1]/'DISKS/staging/four-drive');p.add_argument('--seed',type=Path,default=Path(__file__).resolve().parents[1]/'DISKS/staging/seed');a=p.parse_args()
    boot=read_image(a.boot); mon=read_image(a.monitor); bf,_=inspect(boot); mf,_=inspect(mon)
    # Preserve every sector of the keyboard-enabled boot source. Only header protection changes.
    boot[15]|=1
    dev={n:mf[n] for n in ['MIDIMON.XEX','PICOUPD.XEX','DOSPROBE.XEX','PICOSD.DRV','MIDITEST.BAS']}
    dev.update({x.name:x.read_bytes() for x in sorted((a.seed/'DEV').iterdir()) if x.is_file()})
    music={x.name:x.read_bytes() for x in sorted((a.seed/'MUSIC').iterdir()) if x.is_file()}
    work={x.name:x.read_bytes() for x in sorted((a.seed/'WORK').iterdir()) if x.is_file()}
    images={'BOOT.ATR':boot,'DEV.ATR':make_data(boot,dev,b'\x42\x02'),'MUSIC.ATR':make_data(boot,music,b'\x42\x03'),'WORK.ATR':make_data(boot,work,b'\x42\x04')}
    a.output.mkdir(parents=True,exist_ok=True)
    if any((a.output/n).exists() for n in images):raise FileExistsError('Refusing to overwrite existing ATRs')
    report={}
    for n,b in images.items():
        files,free=inspect(b); (a.output/n).write_bytes(b)
        report[n]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'free_250_byte_blocks':free,'write_protected':bool(b[15]&1),'files':{k:len(v) for k,v in files.items()}}
    print(json.dumps(report,indent=2));(a.output/'MANIFEST.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':main()
