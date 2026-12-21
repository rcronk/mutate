import struct,sys
d,e_target,slot,body=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
def soup(path):
    with open(path,'rb') as f:
        h=f.read(24); n=struct.unpack('<Q',h[8:16])[0]; return n,f.read(n*64)
n,s=soup(f'{d}/{e_target:010d}.dat'); tgt=s[slot*64:slot*64+body]
CMD={ord(c):c for c in '[]+-.,<>{}'}
def best(path,k=3):
    n,s=soup(path); res=[]
    for i in range(n):
        p=s[i*64:i*64+body]
        m=sum(1 for x,y in zip(p,tgt) if x==y)
        res.append((m,i))
    res.sort(reverse=True); return res[:k],s
for e in map(int,sys.argv[5:]):
    r,s=best(f'{d}/{e:010d}.dat')
    print(e,[(m,i) for m,i in r],' (matches of',body,'body bytes; random baseline ~',round(body/256,2),')')
