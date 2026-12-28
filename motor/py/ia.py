import json,subprocess,sys
Q=sys.argv[1:]
from concurrent.futures import ThreadPoolExecutor as P
def f(q):
    if "mediatype" not in q: q+=" AND mediatype:movies"
    r=subprocess.run(["curl","-sG","-m","25","https://archive.org/advancedsearch.php","--data-urlencode","q="+q,"-d","fl[]=identifier&fl[]=title&fl[]=year&fl[]=licenseurl&rows=8&sort[]=downloads+desc&output=json"],capture_output=True,text=True).stdout
    try: return "## "+q+"\n"+"\n".join(f"  {d['identifier']} | {str(d.get('title'))[:75]} | {d.get('year')} | {(d.get('licenseurl') or '')[-28:]}" for d in json.loads(r)['response']['docs'])
    except Exception as e: return "## "+q+" ERR"
with P(6) as p: print("\n".join(p.map(f,Q)))
