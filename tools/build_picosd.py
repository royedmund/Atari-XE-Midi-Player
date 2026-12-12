#!/usr/bin/env python3
"""Pico SD transport for an OS-on 6502 application; independent of MIDICar byte driver ABI."""
from pathlib import Path
from asm6502 import ASM,seg

def build(base=0x2000):
    a=ASM(base); L=a.label; E=a.e; A=a.a; I=a.i; R=a.r
    def setb(k,v):I(0xa9,v);A(0x8d,k)
    # Entries: init, refresh, entry, load, play, stop, status, tracker.
    # C=1 valid reply, C=0 failure; A=0 success or status code; X/Y clobbered.
    # Entry/load take A=index; others no arguments. Reply buffer at base+$300.
    commands=[('init','I',8,b'MIDI'),('refresh','D',40,b'DIR!'),('entry','D',40,b'DIR!'),('load','N',8,b'PLAY'),('play','P',8,b'PLAY'),('stop','X',8,b'PLAY'),('status','Q',8,b'PLAY'),('tracker','T',56,b'TRK!')]
    reply=base+0x300
    for name,_,_,_ in commands:A(0x4c,name)
    for name,cmd,n,sig in commands:
        L(name)
        if name in ('entry','load'):
            I(0xc9,1);R(0x90,name+'_bad');I(0xc9,65);R(0xb0,name+'_bad');A(0x8d,'aux')
        else:setb('aux',0)
        setb('cmd',ord(cmd));setb('len',n);I(0xa2,{'I':0,'D':4,'N':8,'P':8,'X':8,'Q':8,'T':12}[cmd]);A(0x4c,'query')
        if name in ('entry','load'):L(name+'_bad');I(0xa9,0xf1);E(0x18,0x60)
    L('query');A(0x8e,'sigidx')
    # Refuse ROM-off (PORTB bit 0), rather than jumping into RAM at SIOV.
    A(0xad,0xd301);I(0x29,1);R(0xd0,'os_on');I(0xa9,0xf2);E(0x18,0x60)
    L('os_on');E(0x08,0x68);I(0x29,4);R(0xf0,'irq_on');I(0xa9,0xf2);E(0x18,0x60)
    L('irq_on');E(0xd8)
    for k,v in [(0x300,0x6d),(0x301,1),(0x303,0x40),(0x304,reply&255),(0x305,reply>>8),(0x306,10),(0x307,0),(0x309,0),(0x30b,0)]:setb(k,v)
    for var,k in [('cmd',0x302),('len',0x308),('aux',0x30a)]:A(0xad,var);A(0x8d,k)
    A(0x20,0xe459);A(0xad,0x303);I(0xc9,1);R(0xf0,'compare');E(0x18,0x60)
    L('compare');A(0xae,'sigidx');I(0xa0,0)
    L('sigloop');A(0xbd,'sigs');A(0xd9,reply);R(0xd0,'bad_sig');E(0xe8,0xc8);I(0xc0,4);R(0xd0,'sigloop')
    A(0xad,'cmd');I(0xc9,ord('I'));R(0xd0,'not_init');A(0xad,reply+6);I(0x29,16);R(0xf0,'bad_sig');R(0xd0,'ok')
    L('not_init');I(0xc9,ord('D'));R(0xd0,'ok');A(0xad,reply+4);R(0xd0,'bad_dir');A(0xad,reply+5);I(0xc9,65);R(0xb0,'bad_sig');A(0xad,reply+6);A(0xcd,'aux');R(0xd0,'bad_sig')
    L('ok');I(0xa9,0);E(0x38,0x60)
    L('bad_sig');I(0xa9,0xf3);E(0x18,0x60)
    L('bad_dir');I(0x09,0xe0);E(0x18,0x60)
    L('sigs');E(*b'MIDIDIR!PLAYTRK!')
    for n in ('cmd','aux','len','sigidx'):L(n);E(0)
    code=a.finish();assert len(code)<=0x300
    return b'\xff\xff'+seg(base,code)+seg(reply,bytes(56)),a.labels

if __name__=='__main__':
    dest=Path(__file__).with_name('PICOSD.DRV');data,_=build();dest.write_bytes(data);print(dest,len(data))
