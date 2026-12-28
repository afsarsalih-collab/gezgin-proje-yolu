import json
P=json.load(open('ch/plan.json')); L={l['id']:l for l in P['lines']}
def q(i,w):
    l=L[i]
    if w is None: return l['t0'] if i!='a0' else 0
    if isinstance(w,(int,float)): return l['t0']+w
    k=l['s'].index(w); return l['t0']+l['v']*k/len(l['s'])-.12
LB=dict(nasa='NASA film on Apollo computers, c. 1970',prag45='Prague, 1945 newsreel',frank='“Frankenstein”, 1910 film',caesar='“Julius Caesar”, 1914 film',cabiria='“Cabiria”, 1914 film',haiti='Haiti, filmed 1942',troops='Black US soldiers, 1898',lunik='Universal newsreel, 1959',vets='Civil War veterans, 1930s newsreel',london='London, 1920s film',printing='Printing works, 1947 film',pal='Palomar Observatory, California',ceres='Ceres, flyover from Dawn data. NASA/JPL-Caltech/UCLA/MPS/DLR/IDA',liberty='Statue of Liberty, 1898',bell='Bell Telephone film, 1964',usm='Coins being made, US Mint film',ellis='Ellis Island, filmed 1903',sky='New York, filmed 1903',bargain='14th Street, New York, 1905',linc='“Abraham Lincoln”, 1930 film',fw='Fireworks, Washington, 1976',times='New York, 1932 home movie',mint='US Post Office train, 1920s film')
T={} ; S=[]
def film(cue,src,at,**o): return dict(cue=cue,kind='film',src=src,at=at,**o)
def code(cue,**o): return dict(cue=cue,kind='code',**o)
F,C=film,code
def big(t,s,x=960,y=600,z=260,**o): return dict(k='big',t=t,s=s,x=x,y=y,z=z,**o)
D={
'a0':[F(None,'pal',52,tin='none',ov=[big('Nothing','NOTHING',y=520,z=300),big('begins','BEGINS TODAY',y=760,z=200,col='red')])],
'a1':[F(None,'nasa',210.5,tin='burn',nolb=1),C("The stars",tin='zoom')],
'a2':[F(None,'times',737.2,tin='flash',y=.2),F('a nation','haiti',272,tin='whip',ov=[big('a nation','1804',x=330,y=960,z=250)]),F('Millions','linc',3535,tin='whip',ov=[big('Millions','1863',x=330,y=960,z=250)]),F('A monster','frank',282,tin='whip',ov=[big('A monster','1818',x=330,y=960,z=250)]),F('And the internet','nasa',822,tin='glitch',ov=[big('And the internet','1983',x=330,y=960,z=250)])],
'a3':[C(None,tin='flash')],
'a4':[F(None,'caesar',2415,tin='whip',nolb=0),F('a war','cabiria',232,tin='burn',ov=[big('never heard','A WAR YOU’VE NEVER HEARD OF',y=960,z=108)])],
'a5':[F(None,'bargain',50,tin='zoom',rev=1,ov=[dict(k='q',t='we have',s='we have to go backwards',y=600,z=130)])],
'b1':[F(None,'usm',99.5,ov=[big('Midnight','00:00',y=640,z=360)]),C('twelve',tin='whip')],
'b2':[F(None,'printing',386,ov=[dict(k='count',t=.0,to=7400000000,s='banknotes')]),F('Thirty-eight','usm',73.5,tin='whip',ov=[dict(k='count',t='Thirty-eight',to=38200000000,s='coins')]),F('Not one','usm',117.5,tin='zoom',ov=[dict(k='clock',t='Not one',hit='twelve',a='23:59:59',b='00:00:00',c='LEGAL TENDER')])],
'b3':[F(None,'nasa',1021,tin='glitch',ov=[dict(k='q',t='only on',s='only on screens and statements',y=930,z=92),big('The euro','1999',x=1560,y=345,z=230)]),F('On January','usm',34,tin='flash'),F('you could','usm',74.5,tin='zoom',at2=1,ov=[dict(k='q',t='you could',s='something you could drop',y=930,z=92)])],
'n1':[F(None,'prag45',80,),F('an entire','prag45',190,tin='whip'),C('Czechoslovakia',tin='burn')],
'n2':[F(None,'prag45',171,tin='flash',ov=[dict(k='strike',t=.05,s='WAR')]),F('Not a shot','prag45',146.4,tin='cut',ov=[dict(k='strike',t='Not a shot',s='SHOTS')]),F('Not even','prag45',92.5,tin='cut',ov=[dict(k='strike',t='Not even',s='REFERENDUM',z=230)]),F('They called','prag45',153,tin='burn',ov=[dict(k='q',t='They called',s='The Velvet Divorce',y=600,z=190)]),F('They divided','mint',143,tin='whip',ov=[dict(k='split',t='the trains',s='TRAINS')]),F('the army','prag45',86,tin='whip',ov=[dict(k='split',t='the army',s='ARMY')]),F('The gold','usm',101.5,tin='whip',ov=[dict(k='split',t='The gold',s='GOLD',no=1)])],
'n3':[C(None,tin='flash')],
'c1':[F(None,'nasa',826,ov=[big('four hundred','400 COMPUTERS',y=950,z=170)]),F('They all','nasa',596,tin='glitch'),F('And they have','nasa',847,tin='zoom',ov=[big('a deadline','DEADLINE',y=640,z=330,col='red')])],
'c2':[F(None,'nasa',132,tin='glitch',ov=[dict(k='strike',t=.3,at='switched off',s='NCP',z=380)]),F('Learn','nasa',655.3,tin='glitch',ov=[big('Learn','TCP/IP',y=640,z=360,col='gold')])],
'c3':[F(None,'nasa',690,tin='whip'),F('Stragglers','nasa',965.8,tin='whip',ov=[big('took months','LATE',y=640,z=360,col='red')]),C('The engineers',tin='flash')],
'c4':[F(None,'nasa',1108,tin='glitch'),F('It is how','bell',22,tin='zoom',ov=[dict(k='play',t='this video')])],
'd1':[F(None,'nasa',555,ov=[dict(k='clock',t=.2,hit='Midnight',a='23:59:59',b='00:00:00',c='1 JANUARY 1970')]),F('And on this','nasa',614,tin='cut',ov=[big('nothing','NOTHING HAPPENED',y=640,z=190)])],
'd2':[F(None,'nasa',866,tin='burn',ov=[dict(k='q',t='the beginning',s='the beginning of time',y=600,z=160)]),F('They tell','nasa',150,tin='zoom',ov=[dict(k='epoch',t='They tell')])],
'd3':[F(None,'nasa',365.2,tin='whip',ov=[big('convenient','“CONVENIENT”',y=930,z=170,col='gold')]),C('So if',tin='zoom')],
'e1':[F(None,'liberty',12,),F('A seventeen','ellis',30,tin='burn'),C('named',tin='zoom'),F('comes down','ellis',72,tin='whip',nolb=0)],
'e2':[F(None,'ellis',90,tin='burn'),F('on a small','sky',14,tin='whip',nolb=1),F('An official','ellis',111,tin='flash',ov=[big('ten dollar','$10 IN GOLD',y=950,z=170,col='gold')])],
'e3':[F(None,'ellis',118,tin='zoom',nolb=1,ov=[dict(k='count',t='twelve million',to=12000000,s='people')]),F('These are','ellis',137,tin='flash',nolb=1,ov=[dict(k='real',t='These are',s='REAL FOOTAGE',s2='Ellis Island, 1903. Library of Congress')])],
'e4':[F(None,'bargain',40,tin='burn'),C('Annie headed',tin='whip'),F('It was repeated','bargain',62,tin='cut'),F('And it was','ellis',98,tin='flash',ov=[dict(k='stamp',t='And it was',s='WRONG ANNIE')])],
'e5':[C(None,tin='whip'),F('The real one','sky',88,tin='zoom',ov=[dict(k='q',t='never left',s='she never left New York',y=930,z=100)]),F('In two thousand','sky',122,tin='whip',ov=[big('In two thousand','2006',x=1560,y=345,z=230)]),F('in a cemetery','liberty',23,tin='burn',nolb=1,ov=[dict(k='q',t='In an unmarked',s='in an unmarked grave',y=930,z=100)])],
'e6':[F(None,'liberty',36,tin='burn',nolb=1,ov=[big(.2,'ANNIE MOORE',y=560,z=190),dict(k='q',t=.8,s='1874 – 1924',y=690,z=90)])],
'f1':[F(None,'linc',2790),F('Abraham','linc',3508,tin='burn'),F('shaking','linc',3614,tin='whip',ov=[big('hours','HOURS',x=360,y=960,z=190)])],
'f2':[F(None,'linc',2734,tin='whip'),C('And his hand',tin='zoom')],
'f3':[F(None,'linc',3527,tin='burn'),F('Then he','linc',3650,tin='whip'),F('and laughs','linc',4110,tin='zoom')],
'f4':[F(None,'linc',3536,tin='burn',ov=[dict(k='q',t='never, in',s='I never, in my life, felt more certain that I was doing right',y=790,z=100)]),F('And he signs','linc',2737,tin='flash',ov=[big('signs','SIGNED',y=640,z=360,col='red')])],
'f5':[C(None,tin='zoom'),F('Most of','vets',326.5,tin='whip',nolb=1) if 0 else F('Most of','linc',4384,tin='burn'),F('So nearly','troops',28,tin='whip',ov=[dict(k='count',t='two hundred',to=200000,s='Black soldiers and sailors, 1863–65')])],
'g1':[F(None,'london',66),C('A small',tin='zoom'),F('Five hundred','printing',561.6,tin='whip',ov=[big('Five hundred','500 COPIES',y=640,z=250)]),F('And no','printing',152,tin='flash',ov=[dict(k='q',t='no author',s='author: ————',y=600,z=170)])],
'g2':[F(None,'frank',22.3,tin='burn'),F('A poet','london',684,tin='whip'),F('He had','printing',466,tin='cut')],
'g3':[F(None,'frank',92,tin='flash',ov=[big('eighteen','18',x=960,y=700,z=480)]),F('She was twenty','frank',149,tin='cut',ov=[big('twenty','20',x=960,y=700,z=480)]),C('Her name',tin='zoom'),F('And the book','frank',279,tin='flash',ov=[big('Frankenstein','FRANKENSTEIN',y=930,z=230,col='red')])],
'h1':[F(None,'haiti',108),F('An army','haiti',432,tin='whip'),F('has just','haiti',459,tin='burn'),C('And Jean',tin='zoom')],
'h2':[F(None,'haiti',284,tin='flash',ov=[dict(k='q',t='founding',s='founded a nation',y=930,z=120)]),C('And then',tin='burn')],
'h3':[F(None,'printing',28.6,tin='whip'),F('Until','london',328,tin='flash',nolb=1,ov=[big('twenty ten','2010',y=680,z=420)]) if 0 else F('Until','printing',131,tin='flash',ov=[big('twenty ten','2010',x=1560,y=345,z=230)]),F('was reading','printing',142,tin='zoom'),C('And there',tin='flash')],
'h4':[F(None,'haiti',188,tin='burn',ov=[dict(k='q',t='squash soup',s='squash soup',y=600,z=200)]),F('Enslaved','haiti',540,tin='whip'),F('and were not','haiti',176,tin='cut',ov=[dict(k='stamp',t='not allowed',s='FORBIDDEN')]),F('So every','haiti',205.7,tin='zoom'),F('everyone','haiti',277,tin='flash',ov=[big('everyone','EVERYONE DOES',y=930,z=200)])],
'i1':[C(None),F('is mapping','pal',34,tin='zoom'),C('And one',tin='flash')],
'i2':[F(None,'pal',44,tin='whip',nolb=1),C('Then it',tin='burn')],
'i3':[F(None,'nasa',375,tin='whip',nolb=1) if 0 else F(None,'printing',132.5,tin='whip',nolb=1),C('takes',tin='zoom')],
'i4':[F(None,'ceres',5,tin='zoom',ov=[big(.1,'CERES',y=950,z=230)]),F('Two centuries','ceres',18,tin='whip'),F('This is','ceres',46,tin='burn',ov=[dict(k='q',t='that moving',s='this is that moving star',y=930,z=110)])],
'j1':[F(None,'london',426.4),F('the official','london',163,tin='whip'),C('It began',tin='zoom')],
'j2':[C(None,tin='zoom')],
'j3':[F(None,'london',717.3,tin='flash',ov=[dict(k='strike',t='not ancient',s='ANCIENT',z=300,until='or natural')]),F('or natural','london',228,tin='cut',ov=[dict(k='strike',t='or natural',s='NATURAL',z=300)]),F('or obvious','london',750,tin='cut',ov=[dict(k='strike',t='or obvious',s='OBVIOUS',z=300)]),F('It is a','times',737.2,tin='flash',nolb=1,ov=[big('decision','A DECISION',y=640,z=280,col='red')]),F('So whose','caesar',2872,tin='burn',nolb=1,ov=[dict(k='q',t='So whose',s='So whose was it?',y=600,z=190)])],
'k1':[F(None,'caesar',325),F('that Julius','caesar',57,tin='whip'),C('has to stretch',tin='zoom')],
'k2':[F(None,'caesar',2495,tin='flash'),C("But even",tin='burn')],
'k3':[F(None,'cabiria',302,tin='burn',nolb=1,ov=[dict(k='q',t=0,s='One more stop.',y=600,z=190)])],
'l1':[C(None),F('is building','cabiria',204,tin='burn',ov=[big('a wall','A WALL',x=1500,y=950,z=230)]),F('Rome orders','caesar',1410,tin='whip',ov=[big('to stop','STOP.',y=680,z=430,col='red')]),F('The town','cabiria',214,tin='flash',ov=[dict(k='q',t='refuses',s='No.',y=660,z=420)]),F('So, it','cabiria',262,tin='burn',ov=[big('is war','WAR',y=700,z=480)])],
'l2':[F(None,'caesar',1356,tin='whip'),F('and the new','caesar',866,tin='burn',ov=[dict(k='months',t='the new consuls',to=0)]),F('Rome cannot','caesar',2602,tin='whip',ov=[big('wait that','CANNOT WAIT',y=940,z=230)])],
'l3':[F(None,'caesar',1789,tin='flash',ov=[dict(k='months',t=.1,to=1,mv='The new')])],
'l4':[C(None,tin='flash')],
'm1':[F(None,'fw',1359,tin='flash'),F('the countdown','times',741,tin='whip'),F('All of it','fw',1339.6,tin='burn'),F('because','fw',1454,tin='cut') if 0 else F('because','caesar',2765,tin='whip'),F('one town','cabiria',303,tin='burn',ov=[dict(k='q',t='would not',s='one town would not stop building a wall',y=930,z=86)])],
'm2':[C(None,tin='flash')],
'm3':[F(None,'lunik',5.5,tin='burn'),F('straight','lunik',50.2,tin='whip',nolb=1),F('And misses','lunik',58.5,tin='flash',nolb=1,ov=[big('misses','MISSED',y=960,z=300,col='red',dur=2.2)]),C('$end',tin='zoom')],
}
YR=dict(b='2002',n='1993',c='1983',d='1970',e='1892',f='1863',g='1818',h='1804',i='1801',k='45 BC',l='153 BC')
for l in P['lines']:
    i=l['id']; E=l['end']-l['tr']; ss=D[i]; st=[]
    for s in ss: st.append(l['t0']+l['v']+1.3 if s['cue']=='$end' else q(i,s['cue']))
    for n,s in enumerate(ss):
        a=st[n]; b=st[n+1] if n+1<len(ss) else E
        s=dict(s); s.pop('cue'); s['line']=i; s['a']=round(a,3); s['b']=round(b,3)
        s['id']=f'{i}_{n}'; s['yr']=YR.get(i[0]); s.setdefault('tin','rw')
        if n==0 and i[0] in YR and i[1]=='1': s['yrin']=1
        if s['kind']=='film' and not s.get('nolb') : s['lb']=LB[s['src']]
        ov=[]
        for o in s.get('ov',[]):
            o=dict(o); o['t']=round(max(a,q(i,o['t'])) if not isinstance(o['t'],(int,float)) else max(a,l['t0']+o['t']),3)
            for k in('hit','at','mv','until'):
                if k in o: o[k]=round(q(i,o[k]),3)
            ov.append(o)
        s['ov']=ov; S.append(s)
R=[dict(id=l['id'],a=l['end']-l['tr'],b=l['end'],y=l['years'],next=L[P['lines'][n+1]['id']]['id']) for n,l in enumerate(P['lines']) if l['tr']]
json.dump(dict(total=P['total'],shots=S,rw=R),open('rem/src/data.json','w'),ensure_ascii=False,indent=0)
f=sum(s['b']-s['a'] for s in S if s['kind']=='film'); print(len(S),'shots, film',round(f),'s of',round(P['total'])); print('min',sorted((round(s['b']-s['a'],2),s['id']) for s in S)[:6],'max',sorted((round(s['b']-s['a'],2),s['id']) for s in S)[-10:])
