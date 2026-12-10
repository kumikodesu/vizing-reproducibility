#!/usr/bin/env python3
"""Reproduce all fixed-(4,4) traces with official standalone CaDiCaL and DRAT-trim."""
import argparse,concurrent.futures,hashlib,json,os,subprocess,time
from pathlib import Path
from catalog import cases
from encode import graph_cnf,write_cnf

def run(idx,rows,c,out,solver,checker):
 b=f'{idx:03d}';cnf=out/(b+'.cnf');proof=out/(b+'.drat');n,clauses=graph_cnf(rows,c);write_cnf(cnf,n,clauses)
 tick=time.perf_counter()
 p=subprocess.run([solver,'--no-binary',str(cnf),str(proof)],capture_output=True,text=True,timeout=45)
 if p.returncode!=20 or 's UNSATISFIABLE' not in p.stdout:raise RuntimeError((idx,p.returncode,p.stdout[-200:]))
 q=subprocess.run([checker,str(cnf),str(proof)],capture_output=True,text=True,timeout=45)
 if 's VERIFIED' not in q.stdout.splitlines():raise RuntimeError((idx,q.returncode,q.stdout[-700:],q.stderr[-200:]))
 return {'index':idx,'dims':[len(rows),c],'variables':n,'clauses':len(clauses),'result':'unsat','drat_trim':'VERIFIED','solver':'CaDiCaL 1.9.5','proof_bytes':proof.stat().st_size,'cnf_sha256':hashlib.sha256(cnf.read_bytes()).hexdigest(),'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),'seconds':round(time.perf_counter()-tick,3)}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--solver',default='cadical');p.add_argument('--checker',default='drat-trim');p.add_argument('--out',default='proofs');p.add_argument('--jobs',type=int,default=4);p.add_argument('--only',type=int,nargs='+')
 a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True);catalog=list(cases())
 ids=range(len(catalog)) if a.only is None else a.only
 def each(i):
  r,c,_=catalog[i]
  try:return run(i,r,c,out,a.solver,a.checker)
  except Exception as e:return {'index':i,'error':repr(e)}
 with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as ex:
  for row in ex.map(each,ids):print(json.dumps(row),flush=True)
if __name__=='__main__':main()

