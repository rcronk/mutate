import struct,sys
d=sys.argv[1]; slot=int(sys.argv[2]); a=int(sys.argv[3]); b=int(sys.argv[4])
def load(e):
    with open(f'{d}/{e:010d}.dat','rb') as f:
        h=f.read(24); n=struct.unpack('<Q',h[8:16])[0]
        f.seek(24+slot*64); return f.read(64)
fin=load(b)
CMD={ord(c):c for c in '[]+-.,<>{}'}
for e in range(a,b+1):
    p=load(e)
    ham=sum(x!=y for x,y in zip(p,fin))
    s=''.join(CMD.get(x,'0' if x==0 else '_') for x in p)
    print(e,ham,s)
