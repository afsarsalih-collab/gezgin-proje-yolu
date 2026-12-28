import subprocess,urllib.parse,os
from concurrent.futures import ThreadPoolExecutor as P
J={"frank":("frankenstein-1910-1080p-hd-2017-restoration","Frankenstein (1910, 1080p HD 2017 restoration).mp4"),"caesar":("silent-julius-caesar","Julius Caesar.mp4"),"cabiria":("silent-cabiria","Cabiria.mp4"),"troops":("loc-film-00694179-colored-troops-disembarking","00048502.mp4"),"haiti":("Introduc1942","Introduc1942.mp4"),"prague":("gov.archives.arc.1536549","gov.archives.arc.1536549.mp4"),"czech48":("gov.archives.arc.1538222","gov.archives.arc.1538222.mp4"),"liberty":("the-statue-of-liberty-1898","The Statue of Liberty 1898.mp4"),"sky":("loc-film-00694365-sky-scrapers-of-new-york-city-from-the-north-river","00045654.mp4"),"bargain":("loc-film-00694373-bargain-day-14th-street-new-york","00045700.mp4"),"london":("SeeingLo1920","SeeingLo1920.mp4"),"printing":("Printing1947","Printing1947.mp4"),"lunik":("1959-09-14_Reds_Lunik_Hits_The_Moon","1959-09-14_Reds_Lunik_Hits_The_Moon.mp4"),"mint":("fc-fc-472","fc-fc-472.mp4"),"vets":("CivilWarVeteransReunion","CivilWarVeteranFootage.mp4"),"bell":("Century21964","Century21964.mp4"),"times":("6195_HM_Paris_Times_Square_China_etc_01_00_43_17","6195_HM_Paris_Times_Square_China_etc_01_00_43_17_3mb.mp4")}
def size(u):
    o=subprocess.run(["curl","-sIL","-m","30",u],capture_output=True,text=True).stdout.lower(); return int([l.split(":")[1] for l in o.splitlines() if l.startswith("content-length")][-1])
def part(a):
    u,s,e,f=a
    for _ in range(8):
        subprocess.run(["curl","-sL","-m","300","-r",f"{s}-{e}","-o",f,u])
        if os.path.exists(f) and os.path.getsize(f)==e-s+1: return
def one(k):
    i,f=J[k]; u="https://archive.org/download/"+i+"/"+urllib.parse.quote(f)
    try:
        n=size(u); c=12*10**6; ps=[(u,s,min(s+c,n)-1,f"clip/{k}.{j:03}") for j,s in enumerate(range(0,n,c))]
        with P(3) as p: list(p.map(part,ps))
        with open(f"clip/{k}.mp4","wb") as o:
            for x in ps: o.write(open(x[3],"rb").read()); os.remove(x[3])
        print(k,n//10**6,flush=True)
    except Exception as ex: print("ERR",k,ex,flush=True)
with P(6) as p: list(p.map(one,J))
print("DONE",flush=True)
