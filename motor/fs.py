import json,subprocess
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image
T=[4.9*i+1.5 for i in range(100)]
D=json.load(open('rem/src/data.json'));g={s['id']:s for s in D['shots']}
T2=[g[i]['a']+x for i in "b3_0 n2_1 c2_1 c3_1 d3_0 g1_2 g2_0 h3_0 h4_3 j1_0 j3_0 m3_1".split() for x in(-.35,.2,g[i]['b']-g[i]['a']+.45)]+[371.9-1.5,370.8,369.9]
def go(T,out,c):
    def f(a): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a[1]),'-i','v2.mp4','-frames:v','1','-vf','scale=250:-1',f'ce/{out}{a[0]}.png'])
    with P(5) as p:list(p.map(f,enumerate(T)))
    W=Image.new('RGB',(c*252,((len(T)-1)//c+1)*143))
    for i in range(len(T)): W.paste(Image.open(f'ce/{out}{i}.png'),((i%c)*252,i//c*143))
    W.save(out+'.jpg',quality=85)
go(T,'fa',10);go(T2,'fb',9)
