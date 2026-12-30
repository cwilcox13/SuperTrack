# Periodic refresh: merge what refresh_mc.py fetched into data/, and get Wikidata facts for new entries.
# usage: refresh_merge.py mc | manga | books OLD_wdbook.json
import json,re,sys,os,time,urllib.parse
D=os.environ.get('LB_DATA','data/');WORK=os.environ.get('LB_WORK','/tmp/lbwork/');H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(H+'wdbook.py').read().split("ROOTS=")[0])
L=lambda f:json.load(open(D+f))
def S(o,f):json.dump(o,open(D+f,'w'),ensure_ascii=False)
def q_(tpl,ids,fmt,step=100):
    for i in range(0,len(ids),step):
        r=sparql(tpl%' '.join(fmt%x for x in ids[i:i+step]))
        if r is None:print('wikidata failed',i,flush=True)
        for b in r or []:yield (lambda k,b=b:b.get(k,{}).get('value',''))
        time.sleep(2)
LAB='?b rdfs:label ?lab FILTER(LANG(?lab)="en")'
def lab(p,v):return f'OPTIONAL {{ ?b wdt:{p} ?{v}0 . ?{v}0 rdfs:label ?{v}l FILTER(LANG(?{v}l)="en") }}'
def gc(v):return f'(GROUP_CONCAT(DISTINCT ?{v}l;separator="|") AS ?{v})'
def mc():
    # films
    B=json.load(open(WORK+'browse_movie.json'));N=json.load(open(WORK+'detail_movie.json'))
    M=L('mcfilms.json');W=L('wd.json');DT=L('detail.json');X=L('filmcheck.json');new=[s for s in N if s not in DT]
    for key,f in (('critic','ms'),('user','us')):
        ix={x['slug']:x for x in M[key]}
        for s,d in N.items():
            v=d.get(f)
            if v is None:continue
            v=int(v) if f=='ms' else float(v)
            if s in ix:ix[s][f]=v
            else:M[key].append(dict(slug=s,t=re.sub(r' \(\d{4}\)$','',B[s]['t']),date=d.get('date') or B[s]['date'],ms=v if f=='ms' else None,us=v if f=='us' else None))
    for s,d in N.items():DT[s]=dict(DT.get(s,{}),**{k:v for k,v in d.items() if v is not None})
    al={}
    for s in N:
        al[s]=s
        if re.search(r'-\d{4}$',s):al.setdefault(re.sub(r'-\d{4}$','',s),s)
    got=0
    for v in q_(f'SELECT ?mc ?b (SAMPLE(?lab) AS ?t) (MIN(YEAR(?d)) AS ?y) (MAX(?dur) AS ?mins) (SAMPLE(?im) AS ?imdb) (MAX(?n) AS ?links) {gc("ty")} {gc("dir")} {gc("g")} WHERE {{ VALUES ?mc {{ %s }} ?b wdt:P1712 ?mc ; wikibase:sitelinks ?n . OPTIONAL {{ {LAB} }} OPTIONAL {{ ?b wdt:P577 ?d }} OPTIONAL {{ ?b wdt:P345 ?im }} OPTIONAL {{ ?b wdt:P2047 ?dur }} {lab("P31","ty")} {lab("P57","dir")} {lab("P136","g")} }} GROUP BY ?mc ?b',list(al),'"movie/%s"'):
        a=v('mc')[6:];s=al[a]
        if a!=s and abs(int(v('y') or 0)-int(s[-4:]))>1:continue
        got+=1;W[s]=dict(label=v('t'),y=v('y'),dir=v('dir'),gen=v('g'),imdb=v('imdb'),links=int(v('links') or 0))
        X[s]=[dict(q=v('b').rsplit('/',1)[1],t=v('t'),ty=v('ty'),y=v('y'),mins=v('mins'),dir=v('dir'),g=v('g'))]
    S(M,'mcfilms.json');S(DT,'detail.json');S(W,'wd.json');S(X,'filmcheck.json');print('films',len(N),'new',len(new),'wikidata',got,'no facts',[s for s in N if s not in W])
    # tv and games: update in place, new ones go to file 4
    for kind,pre,files in (('tv','tvdet',['tvdet%d.json'%i for i in range(5)]+['tvdetB%d.json'%i for i in range(4)]),('game','gdet',['gdet%d.json'%i for i in range(5)])):
        N=json.load(open(WORK+f'detail_{kind}.json'));A={f:(L(f) if os.path.exists(D+f) else {}) for f in files};new=[]
        for s,d in N.items():
            hit=[f for f in files if s in A[f]]
            if not hit:new.append(s);hit=[pre+'4.json']
            for f in hit:A[f][s]=dict(A[f].get(s,{}),**{k:v for k,v in d.items() if v not in (None,'',[])})
        for f in files:
            if A[f]:S(A[f],f)
        print(kind,len(N),'new',len(new),flush=True)
        if kind=='tv':
            sys.path.insert(0,H);import wdtv
            W=L('wdtv.json');G=wdtv.by_slugs(list(N));W.update(G);S(W,'wdtv.json');print('tv wikidata',len(G),'no facts',[s for s in N if s not in W])
        else:
            sys.path.insert(0,H);import wdgame
            W=L('wdgame.json');G=wdgame.by_slugs(list(N));W.update(G);S(W,'wdgame.json');print('game wikidata',len(G))
def manga():
    M=L('malrank.json');WM=L('wdmanga.json');LK=L('mlinks.json');EN=L('mangaen.json');seen=set(json.load(open(sys.argv[2])))
    ids=[i for i,m in M.items() if m['ty'] in ('Manga','Manhwa','Manhua') and (i not in seen or (i not in WM and (m['y'] or 0)>=2020))];print('look up',len(ids))
    for v in q_(f'SELECT ?mal (SAMPLE(?lab) AS ?t) (MAX(?n) AS ?links) (SAMPLE(?a) AS ?en) {gc("au")} {gc("won")} {gc("nom")} WHERE {{ VALUES ?mal {{ %s }} ?b wdt:P4087 ?mal ; wikibase:sitelinks ?n . OPTIONAL {{ {LAB} }} OPTIONAL {{ ?a schema:about ?b ; schema:isPartOf <https://en.wikipedia.org/> }} {lab("P50","au")} {lab("P166","won")} {lab("P1411","nom")} }} GROUP BY ?mal',ids,'"%s"'):
        i=v('mal');WM[i]=dict(t=v('t'),links=int(v('links') or 0),au=v('au'),won=v('won'),nom=v('nom'))
        if v('en'):EN[i]=urllib.parse.unquote(v('en').rsplit('/',1)[1]).replace('_',' ')
    for v in q_('SELECT ?mal (MAX(?l) AS ?L) WHERE { VALUES ?mal { %s } ?it wdt:P4087 ?mal . { ?it wikibase:sitelinks ?l } UNION { ?it wdt:P8345 ?f . ?f wikibase:sitelinks ?l } UNION { ?it wdt:P179 ?f . ?f wikibase:sitelinks ?l } UNION { ?x wdt:P144 ?it . ?x wikibase:sitelinks ?l } UNION { ?it wdt:P4969 ?x . ?x wikibase:sitelinks ?l } } GROUP BY ?mal',ids,'"%s"',200):LK[v('mal')]=int(v('L'))
    S(WM,'wdmanga.json');S(LK,'mlinks.json');S(EN,'mangaen.json');print('facts for',sum(i in WM for i in ids))
def books():
    W=L('wdbook.json');FM=L('bfame.json');F=L('bookform.json');A=L('bookaw.json');old=json.load(open(sys.argv[2]))
    ids=[q for q in W if q not in FM or q not in F or q not in A or int(W[q]['y'] or 0)>=2024];print('new books',[(W[q]['t'],W[q]['y']) for q in W if q not in old],'look up',len(ids))
    for v in q_('SELECT ?b ?ids ?st (COUNT(DISTINCT ?e) AS ?ed) (COUNT(DISTINCT ?ds) AS ?desc) WHERE { VALUES ?b { %s } ?b wikibase:identifiers ?ids ; wikibase:statements ?st . OPTIONAL { ?b wdt:P747 ?e } OPTIONAL { ?b wdt:P1343 ?ds } } GROUP BY ?b ?ids ?st',ids,'wd:%s'):FM[v('b').rsplit('/',1)[1]]={k:int(v(k)) for k in ('ids','st','ed','desc')}
    for v in q_(f'SELECT ?b {gc("f")} WHERE {{ VALUES ?b {{ %s }} {lab("P7937","f")} }} GROUP BY ?b',ids,'wd:%s'):F[v('b').rsplit('/',1)[1]]=v('f')
    for v in q_(f'SELECT ?b (SAMPLE(?a) AS ?en) {gc("won")} {gc("nom")} WHERE {{ VALUES ?b {{ %s }} OPTIONAL {{ ?a schema:about ?b ; schema:isPartOf <https://en.wikipedia.org/> }} {lab("P166","won")} {lab("P1411","nom")} }} GROUP BY ?b',ids,'wd:%s'):A[v('b').rsplit('/',1)[1]]=dict(won=v('won'),nom=v('nom'),en=v('en'))
    S(FM,'bfame.json');S(F,'bookform.json');S(A,'bookaw.json')
{'mc':mc,'manga':manga,'books':books}[sys.argv[1]]()
