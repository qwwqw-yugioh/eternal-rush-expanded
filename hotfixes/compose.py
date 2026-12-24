#!/usr/bin/env python3
"""Compose two BPS patches without a copy of their copyrighted source ROM."""
from pathlib import Path
import zlib,struct,hashlib,sys
import numpy as np
EXPECTED1='6948bbfc36ba4f6ba5938a683f4f25e8c6c45bad413d8926be20cdbc5574272c'
EXPECTED2='7a7f05fc32d5c5be5f7fec995f7a60be2e6b0ffa9fbb478873ac81be24a3da10'
def sha(b):return hashlib.sha256(b).hexdigest()
def crc(b):return zlib.crc32(b)&0xffffffff
def read_num(b,i):
 d=0;s=1
 while True:
  if i>=len(b)-12:raise ValueError('Truncated patch')
  a=b[i];i+=1;d+=(a&127)*s
  if a&128:return d,i
  s<<=7;d+=s
def write_num(v):
 assert v>=0
 out=bytearray()
 while True:
  x=v&127;v>>=7
  if not v:out.append(x|128);return out
  out.append(x);v-=1
def displace(v):return (abs(v)<<1)|(v<0)
def parse(b):
 assert b[:4]==b'BPS1' and crc(b[:-4])==struct.unpack_from('<I',b,len(b)-4)[0]
 i=4;ns,i=read_num(b,i);nt,i=read_num(b,i);m,i=read_num(b,i);i+=m
 cmds=[];o=sp=tp=0
 while i<len(b)-12:
  c,i=read_num(b,i);mode=c&3;n=(c>>2)+1
  assert n<=nt-o
  if mode==0:a=o;assert a+n<=ns
  elif mode==1:a=b[i:i+n];i+=n;assert len(a)==n
  else:
   v,i=read_num(b,i);d=-(v>>1) if v&1 else v>>1
   if mode==2:sp+=d;a=sp;sp+=n;assert 0<=a<=ns-n
   else:tp+=d;a=tp;tp+=n;assert 0<=a<o
  cmds.append((mode,o,n,a));o+=n
 assert i==len(b)-12 and o==nt
 return ns,nt,cmds,struct.unpack('<III',b[-12:])
def evaluate(p,source):
 ns,nt,cmds,_=p;assert len(source)==ns
 out=np.empty(nt,dtype=np.int32)
 for mode,o,n,a in cmds:
  if mode==1:out[o:o+n]=-1-np.frombuffer(a,dtype=np.uint8).astype(np.int32)
  elif mode in (0,2):out[o:o+n]=source[a:a+n]
  else:
   k=min(n,o-a)
   if k==n:out[o:o+n]=out[a:a+n]
   else:out[o:o+n]=np.resize(out[a:a+k],n)
 return out
def compose(a,b):
 p=parse(a);q=parse(b);assert p[1]==q[0] and p[3][1]==q[3][0]
 src=np.arange(p[0],dtype=np.int32);mid=evaluate(p,src);final=evaluate(q,mid)
 out=bytearray(b'BPS1')+write_num(p[0])+write_num(q[1])+write_num(0);pos=sp=tp=0
 def emit(mode,n,r):
  nonlocal pos,sp,tp
  assert n>0
  out.extend(write_num((n-1)*4+mode))
  if mode==1:out.extend(r)
  elif mode==2:out.extend(write_num(displace(r-sp)));sp=r+n
  elif mode==3:out.extend(write_num(displace(r-tp)));tp=r+n
  pos+=n
 def literal_or_source(v):
  i=0
  while i<len(v):
   k=i+1
   if v[i]<0:
    while k<len(v) and v[k]<0:k+=1
    emit(1,k-i,bytes((-1-v[i:k]).astype(np.uint8)))
   else:
    while k<len(v) and v[k]==v[i]+k-i:k+=1
    r=int(v[i]);emit(0 if r==pos else 2,k-i,r)
   i=k
 modified=np.flatnonzero(mid!=final[:len(mid)])
 assert len(modified)==3 and modified.tolist()==[0xfa84bc,0xfa84bd,0xfa84be],modified
 def safe_target(o,n,r):
  k=min(n,o-r)
  original=final[r:r+k]
  return np.array_equal(final[o:o+n],original if n==k else np.resize(original,n))
 for mode,o,n,r in p[2]:
  # Most old commands remain byte-for-byte equivalent. Changed output and any
  # references to it are translated from the exact symbolic source mapping.
  if not np.any((modified>=o)&(modified<o+n)) and (mode!=3 or safe_target(o,n,r)):
   emit(mode,n,r)
  else:literal_or_source(final[o:o+n])
 assert pos==p[1]
 # The hotfix appends exactly 1,536 bytes. Preserve symbolic source references
 # and literal bytes, without needing the original ROM.
 literal_or_source(final[pos:])
 assert pos==q[1]
 out.extend(struct.pack('<II',p[3][0],q[3][1]));out.extend(struct.pack('<I',crc(out)))
 composed=bytes(out)
 # Independently replay the composed command stream symbolically and verify
 # equality for every output byte, for any valid clean source ROM.
 check=evaluate(parse(composed),src)
 assert np.array_equal(final,check)
 return composed
if __name__=='__main__':
 a,b=map(lambda x:Path(x).read_bytes(),sys.argv[1:3])
 assert sha(a)==EXPECTED1 and sha(b)==EXPECTED2,'Unexpected patch input'
 c=compose(a,b);Path(sys.argv[3]).write_bytes(c)
 print(f'{len(c):,} bytes\nSHA-256 {sha(c)}\nEvery output byte symbolically validated.')
