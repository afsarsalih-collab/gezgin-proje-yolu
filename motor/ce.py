import json,subprocess
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw
S=[s for s in json.load(open('rem/src/data.json'))['shots'] if s['kind']=='film']
def f(a):
    s,k=a; d=s['b']-s['a']; t=[.2,.2+(d+.3)*.33,.2+(d+.3)*.66,d+.45][k]
    o=f"ce/{s['id']}_{k}.jpg"; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f"rem/public/c/{s['id']}.mp4",'-frames:v','1','-vf','scale=150:-1',o])
with P(5) as p: list(p.map(f,[(s,k) for s in S for k in range(4)]))
for part in(0,1):
    X=S[part*60:part*60+60]; W=Image.new('RGB',(4*4*152+40,15*88))
    for i,s in enumerate(X):
        for k in range(4):
            try: im=Image.open(f"ce/{s['id']}_{k}.jpg")
            except Exception: continue
            if k==0: d=ImageDraw.Draw(im); d.rectangle((0,0,34,11),fill='yellow'); d.text((1,0),s['id'],fill='black')
            W.paste(im,((i%4)*(4*152+10)+k*152,(i//4)*88))
    W.save(f'ce{part}.jpg',quality=85)
print(len(S))
