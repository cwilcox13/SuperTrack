import json,re,math,glob,unicodedata,collections
D=__import__('os').environ.get('LB_DATA','data/');DT={}
for f in glob.glob(D+'gdet[0-9].json'):DT.update(json.load(open(f)))
FX=json.load(open(D+'gfix.json'))
for s_,d_ in FX.items():
    if d_.get('ms') and d_.get('nu'):DT[s_]=dict(DT.get(s_,{}),**{k_:v_ for k_,v_ in d_.items() if k_ not in ('usall','ulabel')})
num=lambda v:float(str(v).replace(',','')) if v not in (None,'','null') else None
def k(t):t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower();t=re.sub(r'^(the|a|an) ','',t);return re.sub(r'[^a-z0-9]','',t)
MANUAL={'the-legend-of-zelda-ocarina-of-time-master-quest-2002','tekken-5-dark-resurrection','dragon-quest-xi-s-echoes-of-an-elusive-age','super-mario-galaxy-plus-super-mario-galaxy-2','metal-gear-solid-3-subsistence','marvels-spider-man-remastered','marvels-spider-man-game-of-the-year-edition','sid-meiers-civilization-v-the-complete-edition','videoverse','katawa-shoujo','umineko-when-they-cry-answer-arcs'};DLCSET=set(json.load(open(D+'gdlc.json'))) if __import__('os').path.exists(D+'gdlc.json') else set()
rows=[];why=collections.Counter()
for s,d in DT.items():
    m=re.search(r'(\d{4})',d.get('date') or '');y=int(m.group(1)) if m else None
    if y is None:why['nodate']+=1;continue
    if y<1990:why['old']+=1;continue
    if s in MANUAL:why['manual']+=1;continue
    ms,us,nc,nu=num(d.get('ms')),num(d.get('us')),num(d.get('nc')),num(d.get('nu'))
    if ms is None or us is None or not nc or not nu:why['noscore']+=1;continue
    C=(nc*ms+5*65)/(nc+5);A=(nu*us*10+100*65)/(nu+100);A=max(min(A,C+20),C-20)
    R=0.5*min(1,math.log1p(nc)/math.log1p(100))+0.5*min(1,math.log1p(nu)/math.log1p(10000))
    dev=[x.strip() for x in d.get('dev',[]) if x.strip() not in (',','')];dev=' and '.join(dev) if len(dev)<=2 else dev[0]+' and others'
    t=re.sub(r'\s*\((?:19|20)\d\d\)$','',d.get('t') or s).strip()
    rows.append(dict(t=t,y=y,dev=dev,C=C,A=A,nc=nc,nu=nu,slug=s,genre=d.get('genre'),score=0.4*(C-50)/50+0.4*(A-50)/50+0.2*R))
rows.sort(key=lambda r:-r['score'])
# remasters and compilations
SUF=re.compile(r'\s*(?:[:\-–]\s*)?(?:HD Remaster(?:ed)?|Remaster(?:ed)?|HD|3D|Definitive Edition|Royal|Golden|Game of the Year Edition|GOTY Edition|Complete Edition|Director\'s Cut|Anniversary Edition|Deluxe|Enhanced Edition|Special Edition|Reloaded|Redux|Remastered Collection|Ultimate Edition|Legendary Edition|Deluxe Edition|Plus|\+ .*|DX|Reforged)$',re.I)
COMP=re.compile(r'Collection|Trilogy|Remix|HD I\.5|/ X-2| & .* HD|All-Stars|Anthology|Orange Box|Legendary Edition|Master Chief|Bundle|Compilation|Double Pack',re.I)
base={k(r['t']) for r in rows if not SUF.search(r['t'])}
keep=[];drop=collections.Counter()
for r in rows:
    if COMP.search(r['t']):drop['compilation']+=1;continue
    b=SUF.sub('',r['t'])
    if b!=r['t'] and k(b) in base:drop['remaster']+=1;continue
    if re.search(r'Episode \d|Episode (?:One|Two|Three|Four|Five)\b|Chapter \d',r['t']) and not re.search(r'Half-Life 2',r['t']):drop['episode']+=1;continue
    if r['slug'] in DLCSET:drop['dlc']+=1;continue
    keep.append(r)
rows=keep;print('dropped',dict(drop))
# early-1990s games from published best-ever lists
WG=json.load(open(D+'raw/wikigames.json'))
have={k(r['t']) for r in rows}
sc=sorted((r['score'] for r in rows),reverse=True)
for g in WG:
    if not g['y'] or not 1990<=g['y']<=1995 or g['refs']<10:continue
    f=min(1,math.log(g['refs']/10)/math.log(65/10))
    rows.append(dict(t=g['t'],y=g['y'],dev=' and '.join(g['dev']),C=0,A=0,nc=0,nu=0,slug='wiki:'+g['art'],genre='',score=sc[450]+f*(sc[25]-sc[450])))
rows.sort(key=lambda r:-r['score']);out=[];seen=set()
REN={'Cyberpunk 2077: Ultimate Edition':('Cyberpunk 2077',2020),'Diablo III: Ultimate Evil Edition':('Diablo III',2012),'Rise of the Tomb Raider: 20 Year Celebration':('Rise of the Tomb Raider',2015),'The Witcher: Enhanced Edition':('The Witcher',2007),'Pokemon HeartGold Version':('Pokémon HeartGold and SoulSilver',2009),'Pokemon Black Version':('Pokémon Black and White',2010),'Pokemon Platinum Version':('Pokémon Platinum',2008),'Pokemon Legends: Arceus':('Pokémon Legends: Arceus',None),'Pokemon Ruby Version':('Pokémon Ruby and Sapphire',None),'Pokemon Emerald Version':('Pokémon Emerald',None),'Alan Wake II':('Alan Wake 2',None),'BioShock (2007)':('BioShock',None),'Overwatch (2016)':('Overwatch',None),'Pokemon Pokopia':('Pokémon Pokopia',None),'INSIDE':('Inside',None),'LIMBO':('Limbo',None),'DOOM Eternal':('Doom Eternal',None),'DOOM 3':('Doom 3',None),'DOOM':('Doom',None),'DAVE THE DIVER':('Dave the Diver',None),'PRAGMATA':('Pragmata',None),'CONTROL Resonant':('Control Resonant',None),'Starcraft II: Wings of Liberty':('StarCraft II: Wings of Liberty',None),'Death Stranding 2: On The Beach':('Death Stranding 2: On the Beach',None),'Resident Evil (Remake)':('Resident Evil',None),'God of War: Ragnarok':('God of War Ragnarök',None)}
WY={}
for g in WG:
    if g['y']:WY.setdefault(k(g['t']),g['y'])
for r in rows:
    if r['t'] in REN:
        t,y=REN[r['t']];r['t']=t;r['y']=y or r['y']
    wy=WY.get(k(r['t']))
    if wy and wy<r['y']-1 and not r['slug'].startswith('wiki:') and r['t'] not in ('Resident Evil','Silent Hill 2','Shadow of the Colossus','Demon\'s Souls','Resident Evil 2','Resident Evil 4','Dead Space','Tomb Raider','The Legend of Zelda: Link\'s Awakening','Final Fantasy VII Remake','The Legend of Zelda: Ocarina of Time'):r['y']=wy
    if r['y']<1990:continue
    kk=k(r['t'])+str(r['y'])
    if kk in seen:continue
    seen.add(kk);out.append(r)
    if len(out)==750:break
print('scored',len(rows),dict(why))
for i,r in enumerate(out[:40]):print(i+1,r['t'],r['y'],round(r['C']),round(r['A']),int(r['nu']),r['dev'])
print('...');[print(i+481,r['t'],r['y']) for i,r in enumerate(out[480:500])]
print(sorted(collections.Counter(r['y']//5*5 for r in out).items()))
json.dump(out,open(D+'g_res.json','w'),ensure_ascii=False);raise SystemExit
