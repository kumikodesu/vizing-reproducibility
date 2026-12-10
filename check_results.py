import json,sys
def read(f):
 a=[json.loads(s) for s in open(f,encoding='utf8')]
 assert len(a)==205 and {r['index'] for r in a}==set(range(205))
 return {r['index']:r for r in a}
a,b=map(read,sys.argv[1:])
for i in a:
 assert a[i]['drat_trim']=='VERIFIED' and a[i]['result']=='unsat' and a[i]['cnf_sha256']==b[i]['cnf_sha256'],i
print('VERIFIED: all 205, same CNF hashes')
