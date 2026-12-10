import hashlib
import json
from itertools import product

M,N,Q=12,120,8

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

T=sorted({(tuple((a+j%d)%Q for j in range(p//2))+tuple((a+d+j%e)%Q for j in range(p//2)))*(N//p) for p in divisors(N) if p%2==0 for d,e in product(divisors(p//2),repeat=2) if abs(d-e)==1 for a in range(Q)})
P={(0,)*M}
for p in divisors(M):
    for j,a in product(range(p),range(1,Q)):
        v=tuple(a if i%p==j else 0 for i in range(M))
        P.add(tuple((x-v[0])%Q for x in v))
P=sorted(P)
F=len(T)*len(P)
assert (len(T),len(P),F)==(288,183,52704)
assert all(p[0]==0 for p in P)

def decode(word):
    if len(word)!=16 or set(word)-{'0','1'} or int(word,2)>=F:
        raise ValueError('invalid fixed rank')
    ti,pi=divmod(int(word,2),len(P))
    return tuple(tuple((x+d)%Q for x in T[ti]) for d in P[pi])

TI={t:i for i,t in enumerate(T)}
PI={p:i for i,p in enumerate(P)}
def encode(x):
    if len(x)!=M or any(len(r)!=N for r in x):
        raise ValueError('invalid shape')
    t=x[0]; p=tuple((r[0]-t[0])%Q for r in x)
    if t not in TI or p not in PI:
        raise ValueError('outside family')
    s=f'{TI[t]*len(P)+PI[p]:016b}'
    if decode(s)!=x:
        raise ValueError('outside family')
    return s

h=hashlib.sha256()
for r in range(F):
    s=f'{r:016b}'; x=decode(s)
    assert encode(x)==s
    h.update((s+'\n').encode())
for r in range(F,1<<16):
    try: decode(f'{r:016b}')
    except ValueError: pass
    else: raise AssertionError('unused rank accepted')
a=((0,1)*15+(2,3,4)*10)*2
b=tuple((v+1)%8 for v in a)
x=(a,b,a,a,b,a,a,b,a,a,b,a)
s=encode(x)
assert s=='0000100001011000' and decode(s)==x
assert 2**15<F<=2**16
assert 2**15-1<F<=2**16-1
print(json.dumps({'schema':'scb-k1-public-fixed-family-v1','templates':len(T),'phases':len(P),'family_size':F,'rank_roundtrips':F,'unused_rank_rejections':(1<<16)-F,'fixed_width_minimum':16,'framed_minimax_width':15,'fixture_sha256':hashlib.sha256(json.dumps(x,separators=(',',':')).encode()).hexdigest(),'fixture_packet':s,'raw_bits':M*N*3,'rank_trace_sha256':h.hexdigest()},sort_keys=True,indent=2))
