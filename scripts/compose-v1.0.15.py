#!/usr/bin/env python3
"""Compose the 1.0.14 one-stop BPS and 1.0.15 sparse increment without a ROM."""
from pathlib import Path
import argparse,hashlib,struct,zlib
OLD='85468eba4f746d59079ab885c31b500801ce74afb76dbd9113f27455d2d011f2'
INC='e07aa6fc39db1122fbf9188526342bb8e75916f997c03ff7510b305373b045b0'
OUT='2044a7336147162c2f08a5a8f57286253f204a29336d2bc9489e33cdfb229bad'
SHA=lambda b:hashlib.sha256(b).hexdigest()
crc=lambda b:zlib.crc32(b)&0xffffffff
def num(n):
    assert n>=0;buf=bytearray()
    while True:
        b=n&0x7f;n>>=7
        if n==0:buf.append(b|0x80);return bytes(buf)
        buf.append(b);n-=1
def signed(v):return num((abs(v)<<1)|int(v<0))
class Reader:
    def __init__(self,p):
        assert len(p)>=16 and p[:4]==b'BPS1' and crc(p[:-4])==struct.unpack_from('<I',p,len(p)-4)[0]
        self.data=p;self.i=4;self.src_size=self.take();self.dst_size=self.take();meta=self.take();self.i+=meta
        self.src_crc,self.dst_crc,_=struct.unpack_from('<III',p,len(p)-12)
        self.sr=0;self.pos=0
    def take(self):
        v=0;s=1
        while True:
            assert self.i<len(self.data)-12
            x=self.data[self.i];self.i+=1;v+=(x&127)*s
            if x&128:return v
            s<<=7;v+=s
    def actions(self):
        while self.pos<self.dst_size:
            v=self.take();mode=v&3;n=(v>>2)+1
            assert n<=self.dst_size-self.pos
            start=self.pos;literal=None;source=None
            if mode==0:source=start;assert source+n<=self.src_size
            elif mode==1:
                assert self.i+n<=len(self.data)-12
                literal=self.data[self.i:self.i+n];self.i+=n
            elif mode==2:
                d=self.take();self.sr+=-(d>>1) if d&1 else d>>1
                source=self.sr;self.sr+=n
                assert 0<=source<=self.src_size-n
            else:raise ValueError('Unsupported TargetCopy in frozen public 1.0.14 patch')
            self.pos+=n
            yield mode,start,n,literal,source
        assert self.pos==self.dst_size and self.i==len(self.data)-12
def compose(old,inc):
    a=Reader(old);b=Reader(inc)
    assert a.dst_size==b.src_size==b.dst_size and a.dst_crc==b.src_crc
    updates=[]
    for mode,pos,n,lit,source in b.actions():
        assert mode in (0,1)
        if mode==1:updates.append((pos,pos+n,lit))
    out=bytearray(b'BPS1'+num(a.src_size)+num(b.dst_size)+num(0));sr=0
    def emit(mode,n,lit=None,source=None):
        nonlocal sr
        if not n:return
        out.extend(num(((n-1)<<2)|mode))
        if mode==1:assert len(lit)==n;out.extend(lit)
        elif mode==2:out.extend(signed(source-sr));sr=source+n
    j=0
    for mode,pos,n,literal,source in a.actions():
        end=pos+n
        while j<len(updates) and updates[j][1]<=pos:j+=1
        k=j;parts=[]
        while k<len(updates) and updates[k][0]<end:
            d,e,v=updates[k]
            l=max(pos,d);r=min(end,e)
            parts.append((l-pos,r-pos,v[l-d:r-d]));k+=1
        if mode==1:
            q=0
            for d,e,v in parts:
                emit(1,d-q,literal[q:d])
                emit(1,e-d,v)
                q=e
            emit(1,n-q,literal[q:n])
        else:
            q=0
            for d,e,v in parts:
                emit(mode,d-q,source=source+q)
                emit(1,e-d,v)
                q=e
            emit(mode,n-q,source=source+q)
    out.extend(struct.pack('<II',a.src_crc,b.dst_crc));out.extend(struct.pack('<I',crc(out)))
    return bytes(out)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('old',type=Path);p.add_argument('incremental',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.output.resolve() not in (a.old.resolve(),a.incremental.resolve()) and not a.output.exists()
    old=a.old.read_bytes();inc=a.incremental.read_bytes();assert SHA(old)==OLD and SHA(inc)==INC
    result=compose(old,inc);assert SHA(result)==OUT
    a.output.write_bytes(result);print(f'Verified {len(result):,} bytes SHA-256 {SHA(result)}')
if __name__=='__main__':main()

