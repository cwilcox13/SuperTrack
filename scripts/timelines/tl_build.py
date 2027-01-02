import os,sys
DATA=os.environ.get('LB_DATA',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data'))+os.sep
import sys,json,time,re,subprocess,unicodedata,collections,urllib.parse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from sq import sparql;import mq3
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timelines.py')).read())
UA='SuperTrackListBuilder/1.0 (personal, low-volume)'
def api(params):
    for a in range(8):
        r=subprocess.run(['curl','-s','--max-time','30','-A',UA,'https://www.wikidata.org/w/api.php?format=json&'+params],capture_output=True,text=True).stdout
        try:
            j=json.loads(r)
            if 'error' not in j:time.sleep(1.5);return j
        except Exception:pass
        time.sleep(20+a*15)
    return {}
def nk(t):
    t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower().replace('&',' and ')
    return re.sub(r'^the ','',re.sub(r"[^a-z0-9]+",' ',t).strip())
ORD=['x','film','show','game','manga','book']
def kinds(cs):return set().union(*[mq3.CM.get(c,set()) for c in cs]) if cs else set()
D=DATA
OUT=json.load(open(D+'tl2.json')) if len(sys.argv)>1 and sys.argv[1]=='resume' else {}
only=set(sys.argv[2:])
for name,(why,L) in T.items():
    if name in OUT and not (only and name in only):continue
    if only and name not in only:continue
    lab=sorted({t for _,t,_ in L});esc=lambda t:t.replace('\\','').replace('"','\\"')
    cand=collections.defaultdict(list)
    for i in range(0,len(lab),8):
        vals=' '.join('"%s"@en "%s"@mul'%(esc(t),esc(t)) for t in lab[i:i+8])
        for main,pr in ((1,'rdfs:label'),(0,'skos:altLabel')):
            r=sparql('SELECT ?it ?l (GROUP_CONCAT(DISTINCT ?c) AS ?cs) WHERE { VALUES ?l { %s } ?it %s ?l . ?it wikibase:sitelinks ?sl FILTER(?sl>=2) ?it wdt:P31 ?c } GROUP BY ?it ?l'%(vals,pr)) or []
            for b in r:
                cand[b['l']['value']].append({'q':b['it']['value'].rsplit('/',1)[1],'cs':[c.rsplit('/',1)[1] for c in b['cs']['value'].split()],'y':0,'main':main})
    mq3.classify(sorted({c for v in cand.values() for x in v for c in x['cs'] if c not in mq3.CM}))
    keep=sorted({x['q'] for v in cand.values() for x in v if 'x' not in kinds(x['cs']) and kinds(x['cs'])&set(mq3.ORD[1:])})
    yr={}
    for i in range(0,len(keep),80):
        for b in sparql('SELECT ?it (MIN(?d) AS ?date) WHERE { VALUES ?it { %s } ?it wdt:P577|wdt:P580 ?d } GROUP BY ?it'%' '.join('wd:'+q for q in keep[i:i+80])) or []:
            yr[b['it']['value'].rsplit('/',1)[1]]=int(b['date']['value'][:4] or 0)
    for v in cand.values():
        for x in v:x['y']=yr.get(x['q'],0)
    res=[];used=set()
    for k,t,y in L:
        best=None
        for x in cand.get(t,[]):
            ks=kinds(x['cs'])
            if 'x' in ks or k not in ks or x['q'] in used:continue
            if x['y'] and abs(x['y']-y)>1:continue
            sc=(x['main'],-abs(x['y']-y) if x['y'] else -5)
            if best is None or sc>best[0]:best=(sc,x['q'])
        q=best[1] if best else ''
        if not q and os.environ.get("TL_SEARCH"):  # the search API is often rate-limited; off unless asked
            sr=api('action=wbsearchentities&type=item&language=en&uselang=en&limit=8&search='+urllib.parse.quote(t)).get('search',[])
            ids=[h['id'] for h in sr if nk(h.get('label',''))==nk(t)][:6]
            if ids:
                rr=sparql('SELECT ?it (MIN(?d) AS ?date) (GROUP_CONCAT(DISTINCT ?c) AS ?cs) WHERE { VALUES ?it { %s } ?it wdt:P31 ?c . OPTIONAL{?it wdt:P577|wdt:P580 ?d} } GROUP BY ?it'%' '.join('wd:'+i for i in ids)) or []
                mq3.classify(sorted({c.rsplit('/',1)[1] for b in rr for c in b['cs']['value'].split()}-set(mq3.CM)))
                for b in rr:
                    cs=[c.rsplit('/',1)[1] for c in b['cs']['value'].split()];ks=kinds(cs);yy=int((b.get('date',{}).get('value','') or '0')[:4] or 0)
                    qq=b['it']['value'].rsplit('/',1)[1]
                    if 'x' not in ks and k in ks and qq not in used and (not yy or abs(yy-y)<=1):q=qq;break
        if q:used.add(q)
        res.append([k,t,y,q])
    qs=[e[3] for e in res if e[3]]
    fr=sparql('SELECT ?f ?p (COUNT(DISTINCT ?it) AS ?n) (SAMPLE(?fl) AS ?lab) WHERE { VALUES ?it { %s } { ?it wdt:P8345 ?f BIND("fr" AS ?p) } UNION { ?it wdt:P179 ?f BIND("se" AS ?p) } UNION { ?it wdt:P179 ?s . ?s wdt:P8345 ?f BIND("fr" AS ?p) } OPTIONAL{ ?f rdfs:label ?fl FILTER(LANG(?fl)="en"||LANG(?fl)="mul") } } GROUP BY ?f ?p ORDER BY DESC(?n)'%' '.join('wd:'+q for q in qs)) or [] if qs else []
    opts=[(int(b['n']['value']),b['p']['value'],b['f']['value'].rsplit('/',1)[1],b.get('lab',{}).get('value','')) for b in fr]
    frs=[o for o in opts if o[1]=='fr'];ses=[o for o in opts if o[1]=='se']
    pick=(frs[0] if frs and frs[0][0]>=max(2,len(qs)*0.3) else (ses[0] if ses else (frs[0] if frs else None)))
    F=pick[2] if pick else 'none:'+name
    OUT[name]={'F':F,'fl':pick[3] if pick else '','why':why,'l':res,'opts':opts[:6]}
    print(name,'->',F,pick[3] if pick else '','(%s of %d)'%(pick[0] if pick else 0,len(qs)),'unresolved',[e[1] for e in res if not e[3]],flush=True)
    json.dump(OUT,open(D+'tl2.json','w'),ensure_ascii=False);json.dump({k:sorted(v) for k,v in mq3.CM.items()},open(D+'classmap.json','w'))
