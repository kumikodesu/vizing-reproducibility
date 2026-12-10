"""Replay supplied DRAT certificates; no SAT solver required."""
import argparse,hashlib,json,subprocess,tempfile
from pathlib import Path
from catalog import cases
from encode import graph_cnf,write_cnf
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--checker',required=True);p.add_argument('--only',type=int,nargs='+');a=p.parse_args()
home=Path(__file__).resolve().parent
indices=range(205) if a.only is None else a.only
lookup=lambda f:{v['index']:v for v in (json.loads(s) for s in (home/f).read_text().splitlines())}
original=lookup('official_verified.jsonl');trim=lookup('trimmed_verified.jsonl'); catalog=list(cases())
with tempfile.TemporaryDirectory() as tmp:
 for i in indices:
  r,c,_=catalog[i];n,clauses=graph_cnf(r,c);cnf=Path(tmp)/'case.cnf';write_cnf(cnf,n,clauses)
  drat=home/'certificates'/f'{i:03d}.drat'
  assert hashlib.sha256(cnf.read_bytes()).hexdigest()==original[i]['cnf_sha256'],('formula',i)
  assert hashlib.sha256(drat.read_bytes()).hexdigest()==trim[i]['proof_sha256'],('proof',i)
  q=subprocess.run([a.checker,str(cnf),str(drat)],capture_output=True,text=True,timeout=90)
  assert 's VERIFIED' in q.stdout.splitlines(),(i,q.stdout[-600:],q.stderr[-200:])
  print('VERIFIED',i,flush=True)
