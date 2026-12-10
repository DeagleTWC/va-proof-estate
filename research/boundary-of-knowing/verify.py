"""Exact abstract examination of complete proper marginals. No native runtime."""
import json
from math import comb
from collections import defaultdict

def compositions(total, n):
    if n == 1:
        yield (total,)
    else:
        for x in range(total+1):
            for tail in compositions(total-x,n-1):
                yield (x,)+tail

def examine(n,N):
    m=2**n
    even=[i for i in range(m) if i.bit_count()%2==0]
    odd=[i for i in range(m) if i.bit_count()%2==1]
    edges=[(i,i^(1<<j)) for j in range(n) for i in range(m) if not i&(1<<j)]
    groups={}
    cases=0
    for p in compositions(N,m):
        key=tuple(p[i]+p[j] for i,j in edges)
        e=sum(p[i] for i in even)
        low=e-len(even)*min(p[i] for i in even)
        high=e+len(even)*min(p[i] for i in odd)
        if key not in groups:
            groups[key]=[low,high,e,e,1]
        else:
            g=groups[key]
            assert (low,high)==tuple(g[:2])
            g[2]=min(g[2],e);g[3]=max(g[3],e);g[4]+=1
        cases+=1
    assert cases==comb(N+m-1,m-1)
    unique=ambig=ambiguous_tables=0
    max_width=0
    for lo,hi,actual_lo,actual_hi,count in groups.values():
        assert (lo,hi)==(actual_lo,actual_hi)
        assert count==(hi-lo)//len(even)+1
        max_width=max(max_width,hi-lo)
        if count==1: unique+=1
        else: ambig+=1;ambiguous_tables+=count
    return dict(bits=n,total_integer_units=N,tables=cases,distinct_observation_fibers=len(groups),unique_fibers=unique,ambiguous_fibers=ambig,tables_in_ambiguous_fibers=ambiguous_tables,exact_range_and_count_checks=len(groups),max_even_probability_width_numerator=max_width,max_even_probability_width_denominator=N)

def parity_controls():
    out=[]
    for n in range(2,11):
        m=1<<n
        a=[int(i.bit_count()%2==0) for i in range(m)]
        b=[1-v for v in a]
        checks=0
        for j in range(n):
            for i in range(m):
                if not i&(1<<j):
                    assert a[i]+a[i^(1<<j)]==b[i]+b[i^(1<<j)]
                    checks+=1
        assert sum(abs(x-y) for x,y in zip(a,b))==m
        assert not any(x*y for x,y in zip(a,b))
        out.append(dict(bits=n,proper_marginal_cell_checks=checks,disjoint_support=True,total_variation=1))
    return out

if __name__=='__main__':
    banks=[examine(2,8),examine(3,12),examine(4,6)]
    controls=parity_controls()
    print(json.dumps(dict(schema='va-boundary-of-knowing/v1',date='2026-12-10',banks=banks,total_tables=sum(x['tables'] for x in banks),total_fibers=sum(x['distinct_observation_fibers'] for x in banks),unique_fibers=sum(x['unique_fibers'] for x in banks),ambiguous_fibers=sum(x['ambiguous_fibers'] for x in banks),tables_in_ambiguous_fibers=sum(x['tables_in_ambiguous_fibers'] for x in banks),parity_controls=controls,parity_cell_checks=sum(x['proper_marginal_cell_checks'] for x in controls),contradictions_to_tested_identities=0,scope='Exact finite integer-grid enumeration; general real-valued theorem proved separately. Classical parity/marginal mathematics; no mathematical priority or protected native execution claimed.'),indent=2))
