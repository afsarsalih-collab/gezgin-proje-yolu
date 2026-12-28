import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as P
def f(i):
    r=json.loads(subprocess.run(["curl","-s","-m","25","https://archive.org/metadata/"+i],capture_output=True,text=True).stdout or "{}")
    m=r.get("metadata",{}); o=f"## {i} | {m.get('date')} | {m.get('licenseurl')} | {str(m.get('description'))[:260]!r}"
    for x in r.get("files",[]):
        if x["name"].lower().endswith((".mp4",".mov",".mpeg",".mpg",".m4v",".mkv",".ogv")): o+=f"\n   {x['name']} {int(x.get('size',0))//10**6}MB {x.get('length')} {x.get('width')}x{x.get('height')}"
    return o
with P(6) as p: print("\n".join(p.map(f,sys.argv[1:])))
