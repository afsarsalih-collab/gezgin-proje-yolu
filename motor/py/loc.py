import json,urllib.parse,subprocess,time,sys
qs=sys.argv[1:]
for q in qs:
    u="https://www.loc.gov/photos/?"+urllib.parse.urlencode({"q":q,"fo":"json","c":8})
    r=subprocess.run(["curl","-sL","-m","40","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    print("##",q)
    try:
        for x in json.loads(r)["results"]:
            im=x.get("image_url") or []
            print(" ",x.get("title","")[:95],"|",x.get("date"),"|",x["id"][-14:],"|",(im[-1] if im else "-").split('#')[0])
    except Exception as e: print("ERR",e,r[:100])
    time.sleep(2)
