#!/usr/bin/env python3
"""Apply Eternal Rush Expanded to the original USA ROM."""
from pathlib import Path
import argparse,hashlib,struct,zlib
BASE='1085ec7471106d1507ca205c29d424ceb46159fa6392ec4fa2c41c6072ae3a98'
PATCH='71fc81d68a02563ededd9aae08586d84859c914c3f7f63e8189c6a204dcd9ce9'
FINAL='eb2c194f4ed5c6cf9b89d615d23cfe524b9c9ef32e658f543487c054fdaa541c'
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
 patch=Path(__file__).with_name('Eternal-Rush-Expanded-v1.0.8.bps').read_bytes();require(sha(patch)==PATCH,'Expansion BPS SHA-256 mismatch')
 result=apply(source,patch);require(sha(result)==FINAL and len(result)==33554172,'Final ROM hash or size mismatch')
 args.output.write_bytes(result);print(f'Verified {args.output}: {len(result):,} bytes\nSHA-256 {sha(result)}')
if __name__=='__main__':main()

