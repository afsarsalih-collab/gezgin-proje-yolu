import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
vo,outf=sys.argv[1:3]; P=json.load(open('plan.json')); SR=48000; N=int(P['total']*SR)+SR; rg=np.random.default_rng(4)
L={l['id']:l for l in P['lines']}
def q(i,w): l=L[i]; return l['t0']+l['v']*l['s'].index(w)/len(l['s'])
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def add(b,x,t,g=1):
    i=int(t*SR); 
    if i<0 or i>=len(b): return
    x=x[:len(b)-i]; b[i:i+len(x)]+=x*g
voice=np.zeros(N)
for l in P['lines']:
    w,sr=sf.read(f"{vo}/{l['id']}.wav"); w=w if w.ndim==1 else w.mean(1); w=resample_poly(w,SR,sr); add(voice,w,l['t0'])
voice=sosfilt(butter(2,70,'high',fs=SR,output='sos'),voice); voice*=.2/np.sqrt(np.mean(voice[np.abs(voice)>.02]**2))
f=lambda m:440*2**((m-69)/12)
def note(m,d,v=1):
    t=np.arange(int(d*SR))/SR; x=sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*t)*a*np.exp(-t*(1.1+.7*k)) for k,a in[(1,1),(2,.38),(3,.14),(4,.06)]); return v*x*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.1)
def pad(ms,d):
    t=np.arange(int(d*SR))/SR; x=0
    for m in ms:
        for de in(-.09,0,.08): x=x+np.sin(2*np.pi*f(m+de)*t+rg.random()*6)+.25*np.sin(4*np.pi*f(m+de)*t)
    return x/len(ms)/3*np.minimum(1,t/2)*np.minimum(1,(d-t)/2)
mL=np.zeros(N);mR=np.zeros(N)
dark=[[38,50,57,62,65],[34,46,53,58,62],[41,53,57,60,65],[36,48,55,60,64]]; warm=[[41,53,57,60,65],[36,48,55,60,64],[38,50,57,62,65],[34,46,53,58,62]]; tense=[[38,50,57,62,64],[37,49,57,61,64],[36,48,55,60,63],[34,46,53,58,60]]; maj=[[34,46,53,58,62],[41,53,57,60,65],[36,48,55,60,64],[41,53,60,65,69]]
mood={'a':tense,'b':warm,'n':dark,'c':tense,'d':dark,'e':warm,'f':dark,'g':tense,'h':warm,'i':dark,'j':warm,'k':tense,'l':tense,'m':maj}
secs={}
for l in P['lines']: s=secs.setdefault(l['id'][0],[l['t0'],0]); s[1]=l['end']-l['tr']
for k,(a,b) in secs.items():
    bar=60/(84 if k in'cln' else 66)*4; n=max(1,round((b-a)/bar)); bar=(b-a)/n; pat=[0,2,3,4,3,2,4,3] if k in'cinl' else [0,3,4,2]
    for i in range(n):
        ch=mood[k][i%4]; p=pad(ch[:4],bar+2); add(mL,p,a+i*bar,.16); add(mR,np.roll(p,300),a+i*bar,.16)
        for j,o in enumerate(pat):
            m=ch[o]+(12 if o and k!='l' else 0); v=(.11 if j else .15)*(.8+.3*rg.random()); x=note(m,3.2,v); pn=.35+.3*rg.random(); t=a+i*bar+j*bar/len(pat); add(mL,x,t,1-pn); add(mR,x,t,pn)
t=np.arange(int(2.6*SR))/SR
def rev(x): 
    ir=rg.standard_normal(len(t))*np.exp(-t*2.6); ir=lp(ir,4200); ir/=np.sqrt(np.sum(ir**2)); return x*.75+.42*fftconvolve(x,ir)[:len(x)]
mL,mR=rev(mL),rev(mR)
fx=np.zeros(N)
def click(g=1): u=np.arange(int(.03*SR))/SR; return g*(bp(rg.standard_normal(len(u)),1800,6000)*np.exp(-u*240)+.5*np.sin(2*np.pi*900*u)*np.exp(-u*200))
def thud(g=1,f0=95): u=np.arange(int(.6*SR))/SR; return g*(np.sin(2*np.pi*(f0*u-45*u*u*.6))*np.exp(-u*9)+.3*lp(rg.standard_normal(len(u)),700)*np.exp(-u*40))
def whoosh(d,g=1): u=np.arange(int(d*SR))/SR; return g*bp(rg.standard_normal(len(u)),300,2400)*np.sin(np.pi*u/d)**2
def ring(fr,d,g=1): u=np.arange(int(d*SR))/SR; return g*sum(np.sin(2*np.pi*fr*k*u)*a*np.exp(-u*(5+3*k)) for k,a in[(1,1),(2.76,.6),(5.4,.35)])
def paper(g=1): u=np.arange(int(.32*SR))/SR; return g*bp(rg.standard_normal(len(u)),1200,7000)*np.exp(-u*11)*(.6+.4*np.sign(np.sin(u*260)))
for l in P['lines']:
    if l['tr']:
        s=l['end']-l['tr']; d=l['tr']-.25; add(fx,whoosh(d,.55),s)
        for e in np.linspace(0,1,46): p=(e/4)**(1/3) if e<.5 else 1-((1-e)*2)**(1/3)/2; add(fx,click(.22),s+p*d)
        add(fx,thud(.55),s+d)
for i,w,fn in[('a1','January first',thud(.25)),('b2','until',thud(.3)),('n1','wakes up',thud(.4,70)),('n3','neither',thud(.5)),('c2','switched off',thud(.45)),('c3','The engineers',thud(.25)),('d1','happened',click(.3)),('e4','And it was',thud(.55)),('h3','And there',thud(.3)),('i3','look there',ring(1320,.9,.1)),('i3','And there',ring(1760,1.6,.12)),('e2','ten dollar',ring(2300,.9,.12)),('j1','It began on',paper(.35)),('j2','was March',paper(.45)),('l1','Rome orders',thud(.4)),('l3','start early',thud(.4))]: add(fx,fn,q(i,w))
t0=L['a3']['t0'];add(fx,thud(.6),t0)
def zap(g=1):
    u=np.arange(int(.22*SR))/SR; return g*bp(rg.standard_normal(len(u)),900,5200)*(np.sin(2*np.pi*31*u)>0)*np.exp(-u*9)
SHOTS=json.load(open('../rem/src/data.json'))['shots']
for s in SHOTS:
    a=s['a']
    if a<.1: continue
    if s['tin']=='whip': add(fx,whoosh(.42,.5),a-.22)
    elif s['tin']=='zoom': add(fx,whoosh(.6,.32),a-.3)
    elif s['tin']=='burn': add(fx,lp(whoosh(1.0,.9),900),a-.5)
    elif s['tin']=='flash': add(fx,click(.35),a); add(fx,thud(.16,80),a)
    elif s['tin']=='glitch': add(fx,zap(.22),a)
    for o in s['ov']:
        if o['k'] in('big','stamp') and o['t']-a>.3: add(fx,thud(.45 if o['k']=='stamp' else .2,85),o['t'])
        if o['k']=='strike': add(fx,whoosh(.2,.4),o.get('at',o['t']+.2))
td=q('b3','it became')-.1+.45; T=.55; 
for g in(.3,.2,.12,.07): add(fx,ring(2600,.8,g),td); td+=T; T*=.64
for j in range(16): add(fx,thud(.13,150+rg.random()*60),q('l1','is building')+.1+j*.3)
u=L['m1']['t0']
for i in range(12): add(fx,lp(rg.standard_normal(SR),500)*np.exp(-np.arange(SR)/SR*5),u+.6+i*.7,.35)
env=np.sqrt(lp(voice**2,4).clip(0)); duck=1-.62*np.clip(env/.1,0,1)
fade=np.ones(N); k=int((P['total']-3)*SR); fade[k:k+3*SR]=np.linspace(1,0,3*SR)[:N-k]; fade[k+3*SR:]=0
mus=np.stack([mL,mR],1); mus*=.05/np.sqrt(np.mean(mus**2))*1.45
mix=(mus*duck[:,None]+fx[:,None]*.75*(1-.35*np.clip(env/.1,0,1))[:,None])*fade[:,None]+voice[:,None]
mix=np.tanh(mix*1.1)/1.1; sf.write(outf,mix[:int(P['total']*SR)],SR)
