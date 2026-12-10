from itertools import combinations
from pathlib import Path
from catalog import cases
def graph_cnf(R,m,a=4,b=4):
    n=len(R); D=[(i,j) for i,r in enumerate(R) for j in range(m) if r>>j&1]; cols=[tuple(i for i,j in D if j==k) for k in range(m)]
    ids={}; clauses=[]
    def v(key):
        if key not in ids:ids[key]=len(ids)+1
        return ids[key]
    def edge(z,i,j):assert i!=j;return v((z,min(i,j),max(i,j)))
    A,B=[{(i,j):edge(z,i,j) for i,j in combinations(range(k),2)} for z,k in [('A',n),('B',m)]]
    # Clauses T: every unoccupied cell has a horizontal or vertical witness.
    for i in range(n):
        for j in range(m):
            if (i,j) not in D:
                clauses.append([edge('A',i,k) for k in cols[j]]+[edge('B',j,k) for h,k in D if i==h])
    # Clauses N: every (a-1) or (b-1) set misses some vertex. One-way Tseitin is exact existentially.
    for z,k,g in [('A',n,a),('B',m,b)]:
        if k<g:clauses.append([]);continue
        for Q in combinations(range(k),g-1):
            W=[]
            for i in range(k):
                if i in Q:continue
                w=v(('W',z,Q,i));W.append(w)
                for j in Q: clauses.append([-w,-edge(z,i,j)])
            clauses.append(W)
    # Clauses Z: equal-occupation factor edges can be deleted without loss.
    for z,S in [('A',R),('B',cols)]:
        for i,j in combinations(range(len(S)),2):
            if S[i]==S[j]: clauses.append([-edge(z,i,j)])
    # Clauses C: list minimal incidence edge covers explicitly, dedup upper sets.
    d=[r.bit_count() for r in R];e=[len(s) for s in cols]
    F=[(i,j) for i,j in D if d[i]==1 or e[j]==1];O=[p for p in D if p not in F]
    if len(D)<a*b:
        kept=[]
        for t in range(len(O)+1):
            for s in combinations(range(len(O)),t):
                if any(K<=set(s) for K in kept):continue
                E=F+[O[i] for i in s]
                if any(all(x!=i for x,y in E) for i in range(n)) or any(all(y!=j for x,y in E) for j in range(m)):continue
                kept.append(set(s)); masks=[]
                for (i,j),(h,k) in combinations(E,2):
                    if i==h or j==k or not((d[i]>1 or e[k]>1) and (d[h]>1 or e[j]>1)):continue
                    left,right=edge('A',i,h),edge('B',j,k);w=v(('M',left,right));masks.append(w)
                    clauses.extend([[-w,-left],[-w,-right]])
                clauses.append(masks)
    # Clauses L: lex leaders under transpositions of two isolated incidence edges.
    Elist=[(z,i,j) for z,k in [('A',n),('B',m)] for i,j in combinations(range(k),2)]
    iso=[(i,j) for i,j in D if d[i]==1 and e[j]==1]
    for (i,u),(j,w) in combinations(iso,2):
        swaps={'A':{i:j,j:i},'B':{u:w,w:u}};seen=set();pairs=[]
        for z,k,l in Elist:
            t=swaps[z];x=edge(z,k,l);y=edge(z,t.get(k,k),t.get(l,l))
            if x!=y and x not in seen:
                pairs.append((x,y));seen.update((x,y))
        last=None
        for k,(x,y) in enumerate(pairs):
            pre=[] if last is None else [-last]
            clauses.append(pre+[x,-y])
            if k+1<len(pairs):
                nxt=v(('L',i,j,k));clauses.extend([pre+[-x,-y,nxt],pre+[x,y,nxt]]);last=nxt
    # Dedup repeated clauses and repeated literals; no tautologies can arise.
    unique={tuple(sorted(set(cl),key=lambda x:(abs(x),x))) for cl in clauses}
    assert all(not any(-u in c for u in c) for c in unique)
    return len(ids),sorted(unique,key=lambda c:(len(c),c))

def write_cnf(path,count,cs):
    path.write_text(f'p cnf {count} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs))


if __name__=="__main__":
 import sys
 rows,c,_=list(cases())[int(sys.argv[1])]; n,cs=graph_cnf(rows,c);write_cnf(Path(sys.argv[2]),n,cs)
