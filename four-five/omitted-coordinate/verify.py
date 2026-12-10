from pathlib import Path
import hashlib,sys,json,subprocess
from connected import generate
base=Path(__file__).resolve().parent; h=json.loads((base/'hashes.json').read_text())
for pref,v in sorted(h.items()):
 _,n,a,t,w=pref.split('_'); ids,cs=generate(int(n),int(a),int(t),list(map(int,w)))
 content=f'p cnf {len(ids)} {len(cs)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cs)
 file=base/(pref+'.cnf');dr=base/(pref+'.drat');assert content.encode()==file.read_bytes()
 for f in (file,dr):assert hashlib.sha256(f.read_bytes()).hexdigest()==v[f.suffix[1:]]
 p=subprocess.run([sys.argv[1],str(file),str(dr)],capture_output=True,text=True,timeout=90)
 assert 's VERIFIED' in p.stdout.splitlines(),(pref,p.stdout[-800:],p.stderr[-300:]);print('VERIFIED',pref)
