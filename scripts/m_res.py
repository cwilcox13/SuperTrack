import json,re,math,collections,unicodedata
D=__import__('os').environ.get('LB_DATA','data/')
M=json.load(open(D+'malrank.json'));WM=json.load(open(D+'wdmanga.json'));EN=json.load(open(D+'mangaen.json'));AW=json.load(open(D+'mangaaw.json'))
def k(t):t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower();return re.sub(r'[^a-z0-9]','',t)

EXTRA={'728':('Tetsuwan Atom',1952,7.41,11295,'Osamu Tezuka','Astro Boy',36),'733':('Kochira Katsushikaku Kameari Kouenmae Hashutsujo',1976,7.49,3503,'Osamu Akimoto','Kochikame',22),
'13192':('Sazae-san',1946,6.72,935,'Machiko Hasegawa','Sazae-san',23),'438':('Lupin III',1967,7.31,5738,'Monkey Punch','Lupin III',40),'10499':('GeGeGe no Kitarou',1960,7.30,4892,'Shigeru Mizuki','GeGeGe no Kitaro',16)}
for i,(t,y,sc,mem,au,en,l) in EXTRA.items():
    M[i]={'t':t,'ty':'Manga','mem':mem,'sc':sc,'y':y};WM[i]={'t':en,'links':l,'au':au,'won':'','nom':''}
rows=[];why=collections.Counter();LK=json.load(open(D+'mlinks.json'));DROPM={'115710','6036','58007','21419','12471'}
for i,m in M.items():
    if m['ty'] not in ('Manga','Manhwa','Manhua'):why['type']+=1;continue
    if i in DROPM or re.search(r'21st Century Boys|Umineko no Naku Koro ni|Higurashi no Naku Koro ni',m['t']):why['manual']+=1;continue
    if m['sc'] is None or not m['y']:why['noscore']+=1;continue
    if re.search(r'\b(Full Colou?r|Colou?red|Digital Colou?red|Kanzenban|Shinsouban|Aizouban|Bunkoban|Perfect Edition)\b',m['t'],re.I):why['edition']+=1;continue
    w=WM.get(i,{}) or ({'t':'Golgo 13','links':30,'au':'Takao Saito','won':'','nom':''} if i=='1298' else None) or ({'t':'Phoenix','links':20,'au':'Osamu Tezuka','won':'','nom':''} if i=='1325' else {});pts=0
    for aw,v in (AW.get(EN.get(i,''),{})).items():pts+=v
    pts+=2*len([x for x in w.get('won','').split('|') if x])+len([x for x in w.get('nom','').split('|') if x])
    pr=20000*(1-0.8*max(0,min(1,(2005-m['y'])/25)));U=(m['mem']*m['sc']+pr*7.5)/(m['mem']+pr);U=max(0,min(1,(U-6.5)/2.8))
    old=max(0,min(1,(2005-m['y'])/25))  # 0 for 2005+, 1 for 1980 and earlier
    top=800000*(1-0.85*old)
    RM=min(1,math.log1p(m['mem'])/math.log1p(top));RL=min(1,math.log1p(max(w.get('links',0),LK.get(i,0)))/math.log1p(60))
    R=(0.7-0.3*old)*RM+(0.3+0.3*old)*RL
    C=min(1,math.log1p(pts)/math.log1p(8))
    au=[x for x in w.get('au','').split('|') if x];au=' and '.join(au) if len(au)<=2 else au[0]+' and others'
    en=w.get('t') or ''
    t=en if en and not re.fullmatch(r'Q\d+',en) else m['t']
    rows.append(dict(t=t,alt=m['t'] if k(m['t'])!=k(t) else '',y=m['y'],au=au,mal=i,sc=m['sc'],mem=m['mem'],pts=pts,score=0.35*U+0.25*C+0.4*R))
MUST={'107562','703','1023','1325','728','733','13192','438','10499','1789','1045','1298','1639'}
rows.sort(key=lambda r:-r['score'])
for r in rows:
    if r['mal'] in MUST:r['score']+=0
out=[];seen=set()
for r in rows:
    kk=k(r['t'])
    if kk in seen:continue
    seen.add(kk);out.append(r)
    if len(out)==800:break
print('eligible',len(rows),dict(why))
for i,r in enumerate(out[:40]):print(i+1,r['t'],'|',r['alt'],r['y'],r['au'],r['sc'],r['mem'],r['pts'])
print('...');[print(i+481,r['t'],'|',r['alt'],r['y'],r['sc'],r['mem']) for i,r in enumerate(out[480:500])]
print(sorted(collections.Counter(r['y']//10*10 for r in out).items()),'no author',sum(1 for r in out if not r['au']))
json.dump(out,open(D+'m_res.json','w'),ensure_ascii=False);raise SystemExit

# keep the hand-picked classics inside the top 400
top=out[:500];have={r['mal'] for r in top}
add=[r for r in rows if r['mal'] in MUST and r['mal'] not in have]
if add:
    keep=[r for r in top if r['y']<1990 or r['mal'] in MUST];rest=[r for r in top if not(r['y']<1990 or r['mal'] in MUST)]
    cut=rest[len(rest)-len(add):];rest=rest[:len(rest)-len(add)]
    top=keep+rest+add;top.sort(key=lambda r:-r['score'])
json.dump(top,open(D+'m400.json','w'),ensure_ascii=False)
print('final',len(top),'added',[r['t'] for r in add],'removed',[r['t'] for r in cut])
