import json,re,math,unicodedata,collections
D=__import__('os').environ.get('LB_DATA','data/')
M=json.load(open(D+'mcfilms.json'));W=json.load(open(D+'wd.json'));DT=json.load(open(D+'detail.json'))
TT=json.load(open(D+'titles.json'));X=json.load(open(D+'filmcheck.json'));NEW=json.load(open(D+'newfilms.json'))
CUR=json.load(open(__import__('os').environ.get('LB_DATA','data/')+'films_now.json'))
def k(t):t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower();t=re.sub(r'^(the|a|an) ','',t);return re.sub(r'[^a-z0-9]','',t)
def clean(t):
    t=re.sub(r'\s*\((?:re-?release|restored|restoration|\d{4} re-?release|\d{4}|re-release \d{4})\)\s*$','',t,flags=re.I)
    t=re.sub(r'\s+Re[ -]Release$','',t,flags=re.I);return t.strip()
curdir={k(r[0])+str(r[1]):r[2] for r in CUR};curt={k(r[0])+str(r[1]):r[0] for r in CUR}
num=lambda v:float(str(v).replace(',','')) if v not in (None,'','null') else None
F={}
for x in M['critic']+M['user']:
    s=x['slug'];f=F.setdefault(s,dict(slug=s,t=x['t'],date=x['date'],ms=None,us=None,nc=None,nu=None))
    if x['ms'] is not None:f['ms']=x['ms']
    if x['us'] is not None:f['us']=x['us']
for sl,w in W.items():
    if sl not in F and sl in DT and w.get('y'):F[sl]=dict(slug=sl,t=w['label'] if not w['label'].startswith('Q') else sl.replace('-',' ').title(),date=DT[sl].get('date') or '',ms=None,us=None,nc=None,nu=None)
for s,d in DT.items():
    f=F.get(s)
    if not f:continue
    for kk in ('ms','us','nc','nu'):
        if num(d.get(kk)) is not None and (f.get(kk) is None or kk in ('nc','nu')):f[kk]=num(d[kk])
WX=dict(W)
for s,d in NEW.items():
    v=d['wd'];F[s]=dict(slug=s,t=v['t'] or d['t'],date=d['date'] or '',ms=num(d['ms']),us=num(d['us']) if d['nu'] else None,nc=num(d['nc']),nu=num(d['nu']))
    WX[s]=dict(label=v['t'] or d['t'],y=str(v['y']),dir=v['dir'],imdb=v['imdb'],links=v['links'],gen=v.get('g',''))
DROP={'carlos'};DOCS=[]
FIX={'donnie-darko-the-directors-cut':('Donnie Darko',2001,'Richard Kelly')}
rows=[];seen=set()
for s,f in F.items():
    if s in DROP:continue
    gx=' '.join(x.get('g','')+' '+x.get('ty','') for x in X.get(s,[]))+' '+WX.get(s,{}).get('gen','')
    if re.search(r'documentar|concert film|concert',gx,re.I) and s!='once-upon-a-time-in-america':DOCS.append(TT.get(s) or f['t']);continue
    w=WX.get(s,{});y=int(w['y']) if w.get('y') else None
    if y is None:
        m=re.search(r'(\d{4})',f['date'] or '');y=int(m.group(1)) if m else None
        if re.search(r'-re-release|-restoration|-\d{4}-re',s):continue
    if y is None or y<1940 or y>2026:continue
    if f['ms'] is None and f['us'] is None:continue
    key=w.get('imdb') or s
    if key in seen:continue
    seen.add(key)
    nc=f['nc'] or 4;nu=f['nu'] or 20
    C=((nc*f['ms']+5*65)/(nc+5)) if f['ms'] is not None else 55
    A=((nu*f['us']*10+100*65)/(nu+100)) if f['us'] is not None else 55
    R=0.5*min(1,math.log1p(w.get('links',0))/math.log1p(140))+0.5*min(1,math.log1p(nu)/math.log1p(5000))
    t=clean(TT.get(s) or f['t']);d=w.get('dir','')
    if s in FIX:t,y,d=FIX[s]
    xd=(X.get(s) or [{}])[0].get('dir','')
    rows.append(dict(t=t,y=y,dir=d,xdir=xd,slug=s,new=s in NEW,score=0.4*(C-50)/50+0.4*(A-50)/50+0.2*R))
rows.sort(key=lambda r:-r['score']);out=[];seenk={}
for r in rows:
    kk=k(r['t'])
    if any(abs(r['y']-y2)<=1 for y2 in seenk.get(kk,[])):continue
    seenk.setdefault(kk,[]).append(r['y']);out.append(r)
    if len(out)==750:break
def dirname(r):
    ck=k(r['t'])+str(r['y'])
    if curdir.get(ck):return curdir[ck]
    ds=[x for x in (r['xdir'] or r['dir']).split('|') if x]
    return ' and '.join(ds) if len(ds)<=2 else ds[0]+' and others'
TFIX={'Caché (Hidden)':'Caché','Mission: Impossible – Dead Reckoning':'Mission: Impossible – Dead Reckoning Part One'}
final=[]
for i,r in enumerate(out):
    ck=k(r['t'])+str(r['y']);t=curt.get(ck,r['t']);t=TFIX.get(t,t)
    final.append([t,str(r['y']),dirname(r),'',i+1,r['score'],r['new']])
json.dump(final,open(D+'films_res.json','w'),ensure_ascii=False);raise SystemExit
old={k(r[0])+r[1] for r in CUR};new={k(r[0])+r[1] for r in final}
print('IN:',', '.join(f"{r[0]} ({r[1]}) #{r[4]}" for r in final if k(r[0])+r[1] not in old))
print('OUT:',', '.join(f"{r[0]} ({r[1]}) was #{r[4]}" for r in CUR if k(r[0])+r[1] not in new))
print('no director:',[r[0] for r in final if not r[2]])

print('documentaries/concert films removed:',len(DOCS),DOCS)
