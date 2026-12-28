import json,sys,os,numpy as np,soundfile as sf
from concurrent.futures import ProcessPoolExecutor
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
voice=sys.argv[1]; out=S+'ch/vo_'+voice; only=sys.argv[2:]; os.makedirs(out,exist_ok=True)
FIX={"Gonaïves":"Gonaheev","Dessalines":"Dessaleen","Piazzi":"Pyatsi","Giuseppe":"Jooseppy","Gauss":"Gowss","Segeda":"Seggehda","ARPANET":"Arpanet","TCP":"T C P","B.C.":"B C"}
def job(a):
    os.environ["OMP_NUM_THREADS"]="1"
    from kokoro_onnx import Kokoro
    k=Kokoro(S+'kokoro-v1.0.onnx',S+'voices-v1.0.bin')
    for id,t,_ in a:
        for x,y in FIX.items(): t=t.replace(x,y)
        w,sr=k.create(t,voice=voice,speed=0.95,lang='en-gb' if voice[0]=='b' else 'en-us')
        sf.write(f'{out}/{id}.wav',w,sr)
L=json.load(open(S+'ch/script.json'))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: list(p.map(job,[[x for x in L if not only or x[0] in only][i::4] for i in range(4)]))
    d=sum(sf.info(f'{out}/{i}.wav').duration for i,_,_ in L); print(voice,d,d+sum(x[2] for x in L))
