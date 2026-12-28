import json,subprocess
from concurrent.futures import ThreadPoolExecutor as P
D=json.load(open('rem/src/data.json')); C='rem/public/c/'
def go(a):
    i,r=a; f=[s for s in D['shots'] if s['kind']=='film' and s['a']>=r['b']-.01][:14]; f=f[::max(1,len(f)//5)][:5][::-1]
    inp=[];fl=''
    for k,s in enumerate(f): inp+=['-i',C+s['id']+'.mp4']; fl+=f"[{k}]trim=0.35:1.25,setpts=(PTS-STARTPTS)/2,fps=24,hue=s=0,reverse,setpts=PTS-STARTPTS[v{k}];"
    fl+=''.join(f'[v{k}]' for k in range(len(f)))+f'concat=n={len(f)},tpad=stop_mode=clone:stop_duration=1'
    r=subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fl,'-t','2.2','-c:v','libx264','-preset','veryfast','-crf','16','-g','12','-pix_fmt','yuv420p',C+f'rw_{i}.mp4'],capture_output=True,text=True); 
    if r.returncode: print(i,r.stderr[:260])
with P(4) as p: list(p.map(go,enumerate(D['rw'])))
