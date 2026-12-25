"""Haalt foto's en tekeningen van het Spuihuis (Spui 1, Bergen op Zoom) van Wikimedia Commons naar referentie/."""
import json,re,time,os,sys,urllib.request,urllib.parse,urllib.error
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/referentie')
UA={'User-Agent':'building-model-script/1.0'}
def haal(u):
    """netjes ophalen: bij 429/503 wachten zolang de server vraagt"""
    for t in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code not in(429,503): raise
            w=int(e.headers.get('Retry-After') or 20*(t+1)); print('wachten',w,flush=True); time.sleep(w+5)
    raise SystemExit('server blijft weigeren; later opnieuw draaien (gaat verder waar het bleef)')
def api(**k): time.sleep(1); return json.loads(haal('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(k,action='query',format='json',maxlag=5))))
if not os.path.exists('commons.json'):
    F={}
    for c in('Spuihuis (Bergen op Zoom)',):
        v={}
        while 1:
            d=api(generator='categorymembers',gcmtitle='Category:'+c,gcmlimit=100,gcmtype='file',prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=1280,**v)
            for p in d.get('query',{}).get('pages',{}).values(): F.setdefault(p['title'],p).update(p)
            if 'continue' not in d: break
            v=d['continue']
        print(c,len(F))
    json.dump(list(F.values()),open('commons.json','w'))
F={p['title']:p for p in json.load(open('commons.json'))}
if 'lijst' in sys.argv: raise SystemExit
# eerst tekeningen en overzichten van na de restauratie, dan de rest
KIES=[r'RM9243|9243-',r'2003(34|31)',r'^File:']
def rang(k): return next((i for i,r in enumerate(KIES) if re.search(r,k)),None)
F={k:p for k,p in F.items() if p.get('imageinfo') and rang(k) is not None}; print('te halen',len(F),flush=True)
for k,p in sorted(F.items(),key=lambda q:(rang(q[0]),q[0])):
    n=re.sub(r'[^\w.\-]+','_',k[5:]); m=re.search(r'(20\d{6}) - RCE',k); n=m.group(1)+'.jpg' if m else n
    if os.path.exists(n): continue
    d=haal(p['imageinfo'][0].get('thumburl') or p['imageinfo'][0]['url']); open(n,'wb').write(d); time.sleep(5)
