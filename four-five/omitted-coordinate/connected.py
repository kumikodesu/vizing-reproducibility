"""Existence of a graph on n vertices with gamma>=a and specified t-fold dominating mass.
Its positive support is B. Outside B may wlog be independent with minimal-weight external neighborhoods."""
from itertools import combinations
from pathlib import Path
import subprocess,json,sys,hashlib,time
def generate(n,a,t,weights):
 k=len(weights); e=list(weights)+[0]*(n-k);ids={};cs=[]
 def V(key):
  if key not in ids:ids[key]=len(ids)+1
  return ids[key]
 def E(x,y):return V(('e',min(x,y),max(x,y)))
 def adj(x,y):return x!=y
 for x,y in combinations(range(n),2):
  if adj(x,y):E(x,y)
 # Internal double domination only uses B. Enumerate each inclusion-maximal deficient neighborhood (all sets suffice).
 for x in range(k):
  for m in range(1<<k):
   if m>>x&1:continue
   if e[x]+sum(e[j] for j in range(k) if m>>j&1)<t:
    cs.append([E(x,j) for j in range(k) if j!=x and not(m>>j&1)])
 # Direct original connected graph; no edges removed/extra neighborhoods excluded.
 for x in range(k,n):
  for m in range(1<<k):
   if sum(e[j] for j in range(k) if m>>j&1)<t:
    cs.append([E(x,j) for j in range(k) if not(m>>j&1)])
  if x>k:
   pre=[]
   for j in range(k):
    X,Y=E(x-1,j),E(x,j);cs.append(pre+[X,-Y]);w=V(('ex',x,j))
    cs.extend([pre+[-X,-Y,w],pre+[X,Y,w]]);pre=[-w]
 # All nontrivial cuts through vertex 0 have an edge crossing the cut.
 for cut in range(1,(1<<n)-1,2):
  cs.append([E(i,j) for i,j in combinations(range(n),2) if ((cut>>i)^(cut>>j))&1])
 # Non-domination of each (a-1)-tuple, witnessed by vertex outside its closed neighborhood.
 for Q in combinations(range(n),a-1):
  W=[]
  for x in range(n):
   if x in Q:continue
   w=V(('w',Q,x));W.append(w)
   for y in Q:
    if adj(x,y):cs.append([-w,-E(x,y)])
  cs.append(W)
 # Symmetry constraints separately maximize internal B graph, then sort list of outside neighborhoods.
 for i,j in combinations(range(k),2):
  if e[i]!=e[j]:continue
  sw={i:j,j:i};seen=set();prev=[];z=0
  for u,v in combinations(range(k),2):
   X=E(u,v);Y=E(sw.get(u,u),sw.get(v,v))
   if X==Y or X in seen:continue
   seen.update((X,Y));cs.append(prev+[X,-Y]);z+=1;w=V(('p',i,j,z));cs.extend([prev+[-X,-Y,w],prev+[X,Y,w]]);prev=[-w]
 return ids,cs
if __name__=='__main__':
 base=Path(__file__).resolve().parent;solver=sys.argv[1];ver=sys.argv[2]
 for n,a,t,wt in [(12,5,2,[1]*7),(11,5,2,[1]*8),(11,5,2,[2]+[1]*6),(11,5,2,[2,2]+[1]*4),(11,5,2,[3]+[1]*5),(12,4,3,[1]*7)]:
  idx=f'conn_{n}_{a}_{t}_'+''.join(map(str,wt));t0=time.perf_counter();ids,cs=generate(n,a,t,wt)
  f=base/(idx+'.cnf');p=base/(idx+'.drat');f.write_text(f'p cnf {len(ids)} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs))
  run=subprocess.run([solver,'--no-binary','-t','45',str(f),str(p)],capture_output=True,text=True,timeout=50)
  res={'id':idx,'code':run.returncode,'nvar':len(ids),'nclauses':len(cs)}
  if run.returncode==20:
   rr=subprocess.run([ver,str(f),str(p)],capture_output=True,text=True,timeout=50)
   res['verified']='s VERIFIED' in rr.stdout.splitlines()
  if run.returncode==10:
   aset={int(s) for line in run.stdout.splitlines() if line.startswith('v ') for s in line[2:].split() if int(s)>0}
   edges=sorted((u,v) for key,vv in ids.items() if vv in aset and key[0]=='e' for u,v in [key[1:]])
   N=[{i} for i in range(n)]
   for i,j in edges:N[i].add(j);N[j].add(i)
   assert all(sum(wt[i] for i in row if i<len(wt))>=t for row in N)
   assert all(len(set.union(*(N[i] for i in Q)))<n for Q in combinations(range(n),a-1))
   res['edges']=edges
  res['wall']=round(time.perf_counter()-t0,3);print(json.dumps(res),flush=True)

