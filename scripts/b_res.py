import json,re,math,collections,urllib.parse,unicodedata
D=__import__('os').environ.get('LB_DATA','data/')
W=json.load(open(D+'wdbook.json'));AW=json.load(open(D+'bookaw.json'))
WA=json.load(open(D+'raw/bookawards_wiki.json'));BR=set(json.load(open(D+'raw/bigread_arts.json')));BN=set(json.load(open(D+'raw/bestnovels_arts.json')))
GEN={'Fantasy':r'fantasy|sword and sorcery|fairy','Sci-fi':r'science fiction|sci-fi|speculative|dystop|post-apocalyp|cyberpunk|space opera|alternate history|time.travel|steampunk|utopian','Mystery':r'mystery|detective|whodunit|crime|police procedural|noir','Thriller':r'thriller|spy|espionage','Suspense':r'suspense|(?<!southern )gothic','Horror':r'horror|vampire|weird fiction|zombie|ghost'}
BADG=r'short story|novelette|poem|poetry|play\b|comic(?! novel)|manga|graphic novel|picture book|anthology'
MAJOR=r'^(Hugo Award for Best Novel|Nebula Award for Best Novel|World Fantasy Award for Best Novel|Arthur C\. Clarke Award|John W\. Campbell Memorial Award|BSFA Award for Best Novel|Bram Stoker Award for (?:Best )?Novel|Locus Award for Best (?:Science Fiction |Fantasy |Horror )?Novel|Philip K\. Dick Award|Mythopoeic Fantasy Award(?: for Adult Literature)?|Edgar Award for Best Novel|Edgar Allan Poe Award|Gold Dagger|Hugo Award for Best Novella|Nebula Award for Best Novella|World Fantasy Award for Best Collection|Retro Hugo Award for Best Novel|International Fantasy Award)'
LISTS=r'NPR Top 100|20th Century.s Greatest Hits|Le Monde.s 100|The Big Read|Time 100|TIME|Modern Library'
def k(t):t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower();t=re.sub(r'^(the|a|an) ','',t);return re.sub(r'[^a-z0-9]','',t)
EST=float(__import__('os').environ.get('EST','0.45'))
DROP=set(["Q331804","Q165068","Q277021","Q1142887","Q194424","Q219437","Q192258","Q17439649","Q115977819","Q332388", "Q332581", "Q208002", "Q45875", "Q271764", "Q808549", "Q1396889", "Q127149", "Q212340", "Q135515", "Q4305774", "Q374204", "Q179021", "Q1629456", "Q1195350", "Q645906", "Q655296", "Q742753", "Q2267287", "Q13912", "Q1783411", "Q2446285", "Q374098", "Q682733", "Q1784288", "Q2743935", "Q36097", "Q1077445", "Q1212160", "Q184222", "Q604418", "Q538390", "Q1401127", "Q756675", "Q471024", "Q4063196", "Q589868", "Q1292533", "Q446612", "Q759330", "Q838776", "Q35714", "Q1212855", "Q465065", "Q1211660", "Q4165168"])
CAP=int(__import__('os').environ.get('CAP','10'))
FORM=json.load(open(D+'bookform.json'))
AUF={'Q1216940': 'John Wyndham', 'Q905449': 'John Wyndham', 'Q2303196': 'John Wyndham', 'Q907553': 'John Wyndham', 'Q1148208': 'John Wyndham', 'Q3209703': 'J.-H. Rosny aîné', 'Q3210845': 'J.-H. Rosny aîné', 'Q443991': 'Alfred Kubin', 'Q3202526': 'Pierre Benoit', 'Q4342308': 'Rudyard Kipling', 'Q1872840': 'Raymond E. Feist', 'Q224965': 'Salman Rushdie', 'Q2059694': 'Eric Flint', 'Q28127814': 'E. K. Johnston', 'Q261281': 'Stanisław Lem', 'Q1283523': 'Stanisław Lem', 'Q931113': 'Stanisław Lem', 'Q2499707': 'Stanisław Lem', 'Q727159': 'Stanisław Lem', 'Q1196725': 'Stanisław Lem', 'Q1197675': 'Stanisław Lem', 'Q1048615': 'Stanisław Lem', 'Q2661598': 'Stanisław Lem', 'Q1198633': 'Stanisław Lem', 'Q650297': 'Stanisław Lem', 'Q2985729': 'Stanisław Lem', 'Q2165883': 'Stanisław Lem', 'Q937248': 'Stanisław Lem', 'Q1217093': 'Stanisław Lem', 'Q1452666': 'Stanisław Lem', 'Q1536250': 'Stanisław Lem', 'Q2026669': 'Stanisław Lem', 'Q1627253': 'Stanisław Lem', 'Q8717304': 'Stanisław Lem'}
FM=json.load(open(D+'bfame.json'))
IDTOP=sorted(v['ids'] for v in FM.values())[int(len(FM)*0.99)]
rows=[];why=collections.Counter()
START={'Mystery':1954,'Thriller':1954,'Suspense':1954,'Sci-fi':1953,'Fantasy':1975,'Horror':1987}
for q,w in W.items():
    if not w['t'] or re.fullmatch(r'Q\d+',w['t']):why['nolabel']+=1;continue
    ty=w['ty'].lower()
    if (re.search(r'series|trilogy|cycle',ty) and w['t']!='The Lord of the Rings') or q in DROP:why['series_or_manual']+=1;continue
    if w['y'] and int(w['y'])>2026:why['year']+=1;continue
    if re.search(BADG,w['g'].lower()) and not re.search(r'novel',ty):why['badform']+=1;continue
    if re.search(r'short story|novelette',ty) and 'novel' not in ty:why['badform']+=1;continue
    fm=FORM.get(q,'') if q!='Q837934' else 'novel'
    if q=='Q837934':w=dict(w,y='1966')
    if re.search(r'short story(?! collection)|novelette|play|picture book|poem|anthology|chapter book',fm) and not re.search(r'novel(?!ette)|collection',fm.replace('short story collection','collection')):why['shortform']+=1;continue
    if re.match(r'The Adventure of |The Problem of Thor Bridge|The Final Problem',w['t']):why['shortform']+=1;continue
    if re.search(r'collection|anthology',fm+' '+ty) and w['t']!='The Silmarillion':why['collection']+=1;continue
    g=[n for n,p in GEN.items() if re.search(p,w['g'].lower())]
    if not g:why['genre']+=1;continue
    y=int(w['y']) if w['y'] else 0
    if y<1927:why["year"]+=1;continue
    a=AW.get(q,{});en=urllib.parse.unquote(a.get('en','').rsplit('/',1)[-1]).replace('_',' ') if a.get('en') else ''
    pts=0;seen=set()
    for lab,mult in [(x,3) for x in a.get('won','').split('|') if x]+[(x,1) for x in a.get('nom','').split('|') if x]:
        if re.search(LISTS,lab):key=lab;val=4
        elif re.search(MAJOR,lab):key=re.sub(r' for .*','',lab);val=mult
        else:key=lab;val=mult/3
        if key in seen:continue
        seen.add(key);pts+=val
    for aw,v in (WA.get(en) or {}).items():
        if not any(aw.split()[0] in s2 for s2 in seen):pts+=3 if v==2 else 1
    if en in BR:pts+=4
    if en in BN:pts+=4
    A=min(1,math.log1p(pts)/math.log1p(25));P=min(1,math.log1p(w['links'])/math.log1p(90))
    if y<min(START[x] for x in g):A=max(A,EST*P)
    if q in AUF:w=dict(w,au=AUF[q])
    au=[x for x in w['au'].split('|') if x];au=' and '.join(au) if len(au)<=2 else au[0]+' and others'
    rows.append(dict(t=w['t'],y=y,au=au,g=g,pts=round(pts,1),links=w['links'],q=q,score=0.3*A+0.3*P+0.4*min(1,math.log1p(FM.get(q,{}).get('ids',0))/math.log1p(IDTOP))))
rows.sort(key=lambda r:-r['score']);out=[];seen=set();per=collections.Counter()
for r in rows:
    if r['au'] and per[r['au']]>=CAP:continue
    kk=k(r['t'])+k(r['au'])[:12]
    if kk in seen:continue
    seen.add(kk);out.append(r);per[r['au']]+=1
    if len(out)==750:break
print('eligible',len(rows),dict(why))
for i,r in enumerate(out[:50]):print(i+1,r['t'],r['y'],r['au'],r['pts'],r['links'],'/'.join(r['g']))
print('...');[print(i+471,r['t'],r['y'],r['au'],r['pts'],r['links']) for i,r in enumerate(out[470:500])]
print(sorted(collections.Counter(r['y']//10*10 for r in out).items()));print(collections.Counter(x for r in out for x in r['g']))
json.dump(out,open(D+'b_res.json','w'),ensure_ascii=False);raise SystemExit
