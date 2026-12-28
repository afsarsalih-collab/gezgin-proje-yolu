import re,html,sys
for f in sys.argv[1:]:
    s=open(f,errors='ignore').read()
    s=re.sub(r'(?s)<(script|style).*?</\1>','',s); s=re.sub(r'<(p|li|h\d|br|div|tr)[^>]*>','\n',s); s=html.unescape(re.sub(r'<[^>]+>','',s)); s=re.sub(r'\n\s*\n+','\n',s)
    open(f[:-5]+'.txt','w').write(s); print(f,len(s),s.strip()[:70].replace('\n','|'))
