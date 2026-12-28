import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as P
def c(*a): return subprocess.run(["curl","-sG","-m","25",*a],capture_output=True,text=True).stdout
def aic(q):
    r=c("https://api.artic.edu/api/v1/artworks/search","--data-urlencode","q="+q,"-d","query[term][is_public_domain]=true&limit=6&fields=id,title,image_id,artist_title,date_display")
    try: return "\n".join(["#AIC "+q]+[f"  {d['title'][:75]} | {d['artist_title']} | {d['date_display']} | {d['image_id']}" for d in json.loads(r)['data']])
    except Exception as e: return "#AIC "+q+" ERR "+r[:80]
def cma(q):
    r=c("https://openaccess-api.clevelandart.org/api/artworks/","--data-urlencode","q="+q,"-d","cc0=1&has_image=1&limit=6")
    try: return "\n".join(["#CMA "+q]+[f"  {d['title'][:75]} | {d.get('creation_date')} | {d['images'].get('print',d['images']['web'])['url']}" for d in json.loads(r)['data']])
    except Exception as e: return "#CMA "+q+" ERR "+r[:80]
def ia(q):
    r=c("https://archive.org/advancedsearch.php","--data-urlencode","q="+q,"-d","fl[]=identifier&fl[]=title&rows=6&output=json")
    try: return "\n".join(["#IA "+q]+[f"  {d['identifier']} | {str(d.get('title'))[:80]}" for d in json.loads(r)['response']['docs']])
    except Exception as e: return "#IA "+q+" ERR "+r[:80]
j=[(aic,q) for q in ["Ellis Island Lewis Hine","Abraham Lincoln","Lincoln Civil War photograph","New York harbor steamship","storm lightning night sea","Lake Geneva","Haiti","telescope astronomer","Palermo","immigrants New York","slavery emancipation","New York tenement street","London 18th century street Hogarth"]]
j+=[(cma,q) for q in ["Ellis Island","Lincoln","immigrants","Julius Caesar","Haiti","slavery","Geneva"]]
j+=[(ia,q) for q in ['title:(Emancipation Proclamation) AND mediatype:image','title:(Ellis Island) AND mediatype:(image OR movies)','title:(frankenstein) AND date:[1818-01-01 TO 1831-12-31]','title:(immigrants landing ellis island)']]
with P(6) as p:
    for o in p.map(lambda a:a[0](a[1]),j): print(o)
