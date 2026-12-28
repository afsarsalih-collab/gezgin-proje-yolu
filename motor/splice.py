import json,subprocess as sp,os
os.chdir('rem'); Z=1920*1080*3//2
D=json.load(open('src/data.json'));R=json.load(open('pt/r.json')); r=[x for x in D['rw'] if x['id']=='i4'][0]; R.append(['rwi',round(r['a']*24),round(r['b']*24)-1]); R.sort(key=lambda x:x[1])
dec=lambda a:sp.Popen(['ffmpeg','-v','error',*a,'-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=sp.PIPE,bufsize=Z)
B=dec(['-f','concat','-i','o/l.txt'])
E=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-r','24','-i','-','-i','../mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','22','-maxrate','8M','-bufsize','16M','-c:a','aac','-b:a','256k','-movflags','+faststart','../v2.mp4'],stdin=sp.PIPE)
P={n:None for n,_,_ in R}; f=0; used={n:0 for n in P}
while True:
    x=B.stdout.read(Z)
    if len(x)<Z: break
    for n,a,b in R:
        if a<=f<=b:
            if P[n] is None: P[n]=dec(['-i',f'pt/{n}.mp4'])
            y=P[n].stdout.read(Z)
            if len(y)==Z: x=y; used[n]+=1
    E.stdin.write(x); f+=1
E.stdin.close(); E.wait(); print(f,used,[b-a+1 for _,a,b in R])
