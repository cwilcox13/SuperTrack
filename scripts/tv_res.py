import json,re,math,glob,sys,unicodedata
D=__import__('os').environ.get('LB_DATA','data/');sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));from tvrules import classify
M=json.load(open(D+'mctv.json'));W=json.load(open(D+'wdtv.json'));DT={}
for f in glob.glob(D+'tvdet[0-9].json')+glob.glob(D+'tvdetB[0-9].json'):DT.update(json.load(open(f)))
num=lambda v:float(str(v).replace(',','')) if v not in (None,'','null') else None
def k(t):t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower();t=re.sub(r'^(the|a|an) ','',t);return re.sub(r'[^a-z0-9]','',t)
import os
INTRO=json.load(open(D+'tvintro.json')) if os.path.exists(D+'tvintro.json') else {}
def first(x):return re.split(r'(?<=[a-z0-9\)])\. ',x or '',maxsplit=1)[0]
BADI=re.compile(r'anthology|television film|TV film|made-for-television|television special|reality (?:television|tv|competition)|documentary (?:television |tv )?(?:series|film)|docuseries|talk show|game show|soap opera|sketch comedy television film',re.I)
KEEP={'the-larry-sanders-show'}
MANUAL={'cory-in-the-house','fargo','the-hollow-crown','the-normal-heart','tosh0','toshdot0','the-angry-video-game-nerd'}
def what(x):
    m=re.search(r'\b(?:is|was|are|were) (?:an?|the) (.{0,160})',first(x))
    if not m:return ''
    return re.split(r' created| developed| produced| directed| written| based| that | which | starring| for | on | from |,|\(',m.group(1))[0]
rows=[];why=dict(year=0,genre=0,noscore=0,anthology_or_film=0,season=0)
for s,d in DT.items():
    if '/' in s:why['season']+=1;continue
    if s not in KEEP and BADI.search(what(INTRO.get(s,''))):why['anthology_or_film']+=1;continue
    w=W.get(s,{});text='|'.join([w.get('gen',''),w.get('ty',''),'|'.join(g.replace('-',' ') for g in d.get('gen',[]))])
    g=classify(text)
    if not g:why['genre']+=1;continue
    y=int(w['y']) if w.get('y') else None
    if y is None:
        m=re.search(r'(\d{4})',d.get('date') or '');y=int(m.group(1)) if m else None
    if y is None or y<1990:why['year']+=1;continue
    ms,us,nc,nu=num(d.get('ms')),num(d.get('us')),num(d.get('nc')),num(d.get('nu')) or 20
    if nc is None and ms is not None:ms=min(ms,80);nc=2
    nc=nc or 4
    if us is None or (ms is None and w.get('links',0)<40):why['noscore']+=1;continue
    if s in MANUAL:why['manual']=why.get('manual',0)+1;continue
    A0=((nu*us*10+100*65)/(nu+100))
    C=((nc*ms+5*65)/(nc+5)) if ms is not None else min(A0,88)-6
    if ms is not None:A0=max(min(A0,C+20),C-20)
    A=A0
    R=0.5*min(1,math.log1p(w.get('links',0))/math.log1p(140))+0.5*min(1,math.log1p(nu)/math.log1p(5000))
    cr=[c for c in (w.get('cr') or '').split('|') if c];cr=' and '.join(cr) if len(cr)<=2 else cr[0]+' and others'
    t=d.get('t') or w.get('label') or s
    rows.append(dict(t=t,y=y,cr=cr,g=g,C=C,A=A,L=w.get('links',0),nu=nu,slug=s,score=0.4*(C-50)/50+0.4*(A-50)/50+0.2*R))
rows.sort(key=lambda r:-r['score'])
out=[];seen=set()
for r in rows:
    kk=k(re.sub(r'\s*\((?:us|uk|\d{4})\)$','',r['t'],flags=re.I))+str(r['y'])
    if kk in seen:continue
    seen.add(kk);out.append(r)
    if len(out)==750:break
print('scored',len(rows),'skipped',why)
for i,r in enumerate(out[:30]):print(i+1,r['t'],r['y'],round(r['C']),round(r['A']),r['L'],'/'.join(r['g']))
print('...');[print(i+481,r['t'],r['y']) for i,r in enumerate(out[480:500])]
from collections import Counter;print(sorted(Counter(r['y']//10*10 for r in out).items()));print(Counter(g for r in out for g in r['g']))
json.dump(out,open(D+'tv_res.json','w'),ensure_ascii=False)
