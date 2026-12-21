import struct,sys,glob,collections
# usage: accum.py <dir> <final_dat> <slot> <pos:val,...> ; counts programs matching k of the critical (pos,val) pairs
d,fin,slot=sys.argv[1],sys.argv[2],int(sys.argv[3])
with open(fin,'rb') as f:
    f.seek(24+slot*64); R=f.read(64)
crit=[(0,{R[0],R[0]^128}),(1,{R[1],R[1]^128})]+[(int(p),{R[int(p)]}) for p in sys.argv[4].split(',')]
print('critical positions/values:',[(p,sorted(v)) for p,v in crit])
files=sorted(glob.glob(d+'/*.dat'))
for fn in files[::int(sys.argv[5])] if len(sys.argv)>5 else files:
    with open(fn,'rb') as f:
        h=f.read(24); n=struct.unpack('<Q',h[8:16])[0]; s=f.read(n*64)
    cols=[(s[p::64],v) for p,v in crit]
    cnt=collections.Counter()
    for i in range(n):
        k=sum(1 for c,v in cols if c[i] in v)
        cnt[k]+=1
    mx=max(cnt)
    print(fn.split('/')[-1][3:10].lstrip('0') or '0','max matched',mx,'of',len(crit),'| programs by matches:',dict(sorted(cnt.items())))
