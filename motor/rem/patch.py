import json,subprocess,os
from concurrent.futures import ThreadPoolExecutor as P
I=set("c2_1 j1_0 j3_0 g2_0 h3_0 d3_0 n2_1 g1_2 c3_1 b3_0 m3_1 h4_3".split())
R=[(s['id'],round(s['a']*24)-10,round(s['b']*24)+12) for s in json.load(open('src/data.json'))['shots'] if s['id'] in I]
json.dump(R,open('pt/r.json','w'))
def f(r): print(subprocess.run(['node','r.mjs','v','0','1',f'pt/{r[0]}.mp4',str(r[1]),str(r[2])],env={**os.environ,'CC':'2'},capture_output=True,text=True).stdout[-60:].strip(),r[0],flush=True)
with P(2) as p: list(p.map(f,R))
print('PATCHED')
