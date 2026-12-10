import itertools as I
from functools import lru_cache
def canon(cols,rows):
    # Direction-preserving bipartite isomorphism: permute columns, sort row masks.
    return min(tuple(sorted(sum(1<<p[j] for j in range(cols) if w>>j&1) for w in rows))
               for p in I.permutations(range(cols)))

@lru_cache(None)
def components():
    types=[]
    for l in range(1,5):
        for c in range(1,5):
            for masks in I.combinations_with_replacement(range(1,1<<c),l):
                e=sum(w.bit_count() for w in masks); p=e-l; q=e-c
                if e<2 or e>7 or not(0<=p<=3 and 0<=q<=3) or l+c>e+1:continue
                seen=1; last=None
                while last!=seen:
                    last=seen; cs=0
                    for i,w in enumerate(masks):
                        if seen>>i&1:cs|=w
                    for i,w in enumerate(masks):
                        if w&cs:seen|=1<<i
                if seen!=(1<<l)-1 or cs!=(1<<c)-1 or canon(c,masks)!=masks:continue
                types.append((p,q,e,c,masks))
    return tuple(sorted(types))

def cases(d=15,lower=12):
    T=components()
    def f(start,p,q,e,idx):
        if e<=d and d-p>=lower and d-q>=lower:
            rows=[]; c=0
            for k in idx:
                _,_,_,w,t=T[k]; rows.extend(v<<c for v in t); c+=w
            for _ in range(d-e):rows.append(1<<c);c+=1
            yield tuple(rows),c,tuple(idx)
        for k in range(start,len(T)):
            a,b,ec,_,_=T[k]
            if p+a<=3 and q+b<=3 and e+ec<=d and d-(p+a)>=lower and d-(q+b)>=lower:
                yield from f(k,p+a,q+b,e+ec,idx+[k])
    yield from f(0,0,0,0,[])


if __name__=="__main__":
 print("component types:",len(components()),"templates:",len(list(cases())))
