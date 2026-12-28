# name src t0 t1 n
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw
e=dict(os.environ); p=e.get("HTTPS_PROXY") or e.get("https_proxy")
if p: e["http_proxy"]=e["https_proxy"]=p
def go(name,src,a,b,n):
    if src.startswith("http"): src=src.replace(" ","%20").replace("(","%28").replace(")","%29")
    ts=[a+(b-a)*(i+.5)/n for i in range(n)]
    def f(i):
        o=f"/tmp/cs_{name}_{i}.jpg"; subprocess.run(["timeout","40","ffmpeg","-v","error","-y","-ss",str(ts[i]),"-i",src,"-frames:v","1","-vf","scale=230:-2",o],env=e,capture_output=True); return o
    with P(4) as p: fs=list(p.map(f,range(n)))
    ims=[Image.open(f).convert("RGB") if os.path.exists(f) else Image.new("RGB",(230,172)) for f in fs]; h=max(i.height for i in ims); c=8
    W=Image.new("RGB",(c*232,((n-1)//c+1)*(h+2)))
    for i,m in enumerate(ims):
        d=ImageDraw.Draw(m); d.rectangle((0,0,44,13),fill="yellow"); d.text((2,1),f"{ts[i]:.0f}",fill="black"); W.paste(m,((i%c)*232,(i//c)*(h+2)))
    W.save(f"cs_{name}.jpg",quality=80); [os.path.exists(f) and os.remove(f) for f in fs]
A=sys.argv[1:]; jobs=[(A[i],A[i+1],float(A[i+2]),float(A[i+3]),int(A[i+4])) for i in range(0,len(A),5)]
with P(4) as p: list(p.map(lambda j:go(*j),jobs))
