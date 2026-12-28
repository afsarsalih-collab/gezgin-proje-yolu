import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor as P
D=json.load(open('rem/src/data.json')); e=dict(os.environ); p=e.get("HTTPS_PROXY"); e["http_proxy"]=e["https_proxy"]=p
A="https://archive.org/download/"
SRC=dict(linc=A+"abraham-lincoln-1930/Abraham%20Lincoln%20%281930%29.mp4",fw=A+"LC-58979/LC-58979.mov",pal='clip/pal1.mp4',ellis='img/ellis.mp4',ceres='clip/ceres.mkv')
CR=dict(nasa='616:462:12:10',prag45='696:464:12:8',cabiria='606:458:18:10',lunik='616:466:12:8',vets='564:472:36:4',printing='612:462:14:10',pal='696:520:12:12',usm='612:458:14:10',bell='612:462:14:10',mint='iw*.94:ih*.80:iw*.03:ih*.02',caesar='600:462:14:10',ellis='1400:1050:20:15',liberty='1380:1035:30:20',troops='1380:1035:30:20',times='iw*.94:ih*.94',haiti='620:464:10:8',london='616:462:12:8',sky='iw*.95:ih*.95',bargain='iw*.95:ih*.95',frank='1400:1050:20:15',linc='iw*.97:ih*.97',ceres='iw:ih',fw='iw*.9:ih*.9')
SQ=dict(usm='scale=640:480,',prag45='scale=654:480,scale=720:480,')
CO=dict(nasa="colorbalance=rm=-.07:gm=.02:bm=-.05:rh=-.05:gh=.01:bh=-.04,eq=saturation=.95:contrast=1.08",haiti="eq=saturation=1.12:contrast=1.04",usm="eq=saturation=1.1:contrast=1.08",pal="eq=saturation=1.1",bell="colorbalance=bm=-.06:rm=.02",frank="eq=contrast=1.12:brightness=.02",ceres="eq=contrast=1.05",fw="eq=contrast=1.25:brightness=-.02:saturation=1.35")
BW="hue=s=0,colorbalance=rm=.025:bm=-.035,eq=contrast=1.07"
Y=dict(linc=.12,frank=.35,haiti=.45,nasa=.35,ellis=.55,prag45=.35,cabiria=.4,caesar=.4,troops=.6,usm=.6,liberty=.35,vets=.1,london=.35,printing=.4,bargain=.75,sky=.6)
def cut(src,at,d,out,y=None,crop=None,extra=''):
    f=SRC.get(src,f'clip/{src}.mp4'); y=Y.get(src,.4) if y is None else y; ss=max(0,at)
    vf=f"fps=24,hqdn3d=2:2:4:4,{SQ.get(src,'')}crop={crop or CR[src]},scale=1920:-2:flags=lanczos,crop=1920:1080:0:(ih-1080)*{y},setsar=1,{CO.get(src,BW)},unsharp=5:5:.5{extra}"
    for _ in range(2):
        r=subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{ss:.3f}','-t',f'{d:.3f}','-i',f,'-an','-vf',vf,'-c:v','libx264','-preset','veryfast','-crf','15','-g','12','-pix_fmt','yuv420p','-threads','2',out],env=e,capture_output=True,text=True)
        if r.returncode==0 and os.path.exists(out) and os.path.getsize(out)>5000: return print(out[15:],end=' ',flush=True)
    print('FAIL',out,r.stderr[-200:])
def job(s):
    o=f"rem/public/c/{s['id']}.mp4"
    if only and s['id'] not in only: return
    if not only and os.path.exists(o): return
    d=s['b']-s['a']+.9
    if s['src']=='ceres': SQ['ceres']='crop=iw:ih,'
    cut(s['src'],s['at']-.35 if s['at']>.4 else 0,d,o,s.get('y'),s.get('crop'),',reverse' if s.get('rev') else '')
only=set(sys.argv[1:]); J=[s for s in D['shots'] if s['kind']=='film']
with P(4) as p: list(p.map(job,J))
print('done',len(os.listdir('rem/public/c')))
