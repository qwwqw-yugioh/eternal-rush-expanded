#!/usr/bin/env python3
"""Apply Eternal Rush Expanded to the original USA ROM."""
from pathlib import Path
import argparse,hashlib,struct,zlib
BASE='1085ec7471106d1507ca205c29d424ceb46159fa6392ec4fa2c41c6072ae3a98'
PATCH='4f14b32aea5feef4de4aab4cdd26cf9c57ffe92a1869e5958d4aee228ef3230b'
FINAL='7cb5144b67fb895745fc8399ee129b9dedbe29bf64179a17b0a2f80bda5f35a8'
def sha(data):return hashlib.sha256(data).hexdigest()
def crc(data):return zlib.crc32(data)&0xffffffff
def require(ok,message):
 if not ok:raise ValueError(message)
def apply(source,patch):
 require(len(patch)>=16 and patch[:4]==b'BPS1','Not a BPS file')
 a,b,c=struct.unpack('<III',patch[-12:]);require(crc(source)==a and crc(patch[:-4])==c,'BPS input or patch CRC mismatch')
 pos=4
 def num():
  nonlocal pos
  v=0;s=1
  while True:
   require(pos<len(patch)-12,'Truncated BPS');x=patch[pos];pos+=1;v+=(x&127)*s
   if x&128:return v
   s<<=7;v+=s
 def off():
  v=num();return -(v>>1) if v&1 else v>>1
 size,outsize,meta=num(),num(),num();require(size==len(source),'Input length mismatch');pos+=meta
 require(outsize<=33554432,'Output does not fit standard GBA')
 out=bytearray();sr=tr=0
 while len(out)<outsize:
  v=num();mode=v&3;n=(v>>2)+1
  require(n<=outsize-len(out),'Output overrun')
  if mode==0:
   require(len(out)+n<=len(source),'Source read overrun');out.extend(source[len(out):len(out)+n])
  elif mode==1:
   require(pos+n<=len(patch)-12,'Literal overrun');out.extend(patch[pos:pos+n]);pos+=n
  elif mode==2:
   sr+=off();require(0<=sr<=len(source)-n,'Source copy overrun');out.extend(source[sr:sr+n]);sr+=n
  else:
   tr+=off()
   for _ in range(n):
    require(0<=tr<len(out),'Target copy out of range');out.append(out[tr]);tr+=1
 require(pos==len(patch)-12 and len(out)==outsize and crc(out)==b,'Final BPS CRC/length mismatch')
 return bytes(out)
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('input',type=Path);ap.add_argument('output',type=Path);args=ap.parse_args()
 require(args.input.resolve()!=args.output.resolve() and not args.output.exists(),'Choose a new output file; not overwriting any ROM')
 source=args.input.read_bytes();require(sha(source)==BASE,'Wrong source ROM; use the original USA revision')
 patch=Path(__file__).with_name('Eternal-Rush-Expanded-v1.0.7.bps').read_bytes();require(sha(patch)==PATCH,'Expansion BPS SHA-256 mismatch')
 result=apply(source,patch);require(sha(result)==FINAL and len(result)==33554172,'Final ROM hash or size mismatch')
 args.output.write_bytes(result);print(f'Verified {args.output}: {len(result):,} bytes\nSHA-256 {sha(result)}')
if __name__=='__main__':main()

