# Periodic refresh, Metacritic part: browse the last two release years, then detail pages for titles that could reach the spares.
# usage: refresh_mc.py browse FROM_YEAR TO_YEAR | refresh_mc.py detail
import json,re,subprocess,time,os,html,sys,glob
D=os.environ.get('LB_DATA','data/')
UA='SuperTrackListBuilder/1.0 (personal, low-volume)'
WORK=os.environ.get('LB_WORK','/tmp/lbwork/');os.makedirs(WORK,exist_ok=True)
FL={'movie':(60,6),'tv':(60,6),'game':(72,7)}     # stop browsing below these scores
# metascore + 10*user score needed to be worth a detail page, worked out from the scoring formula and the spares' cut-off.
# Browse omits scores with few ratings; those shrink to about 66 and score low on reach, so they need more: (both known, one missing)
SUM={'movie':(146,152),'tv':(132,140),'game':(158,164)}
fails=0
def get(u):
    global fails
    r=subprocess.run(['curl','-sL','-A',UA,'--max-time','40','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','ignore')
    time.sleep(2.5);h,_,c=r.rpartition('\n')
    if c!='200':
        print('HTTP',c,u,flush=True)
        if c!='404':
            fails+=1
            if fails>=5:raise SystemExit('source keeps refusing, stopping')
        return ''
    fails=0;return h
def parse(s,kind):
    ms_=list(re.finditer(r'data-testid="product-title"[^>]*><span>(\d+)\. </span><span>([^<]+)</span>',s))
    for i,m in enumerate(ms_):
        sl=re.findall(rf'href="/{kind}/([^"/]+)/"',s[max(0,m.start()-4000):m.start()])
        if not sl:continue
        seg=s[m.end():ms_[i+1].start() if i+1<len(ms_) else m.end()+5000]
        g=lambda p:(re.search(p,seg) or [None,None])[1]
        yield dict(slug=sl[-1],t=html.unescape(m.group(2)).strip(),date=g(r'uppercase[^"]*"><span>([^<]*)</span>') or '',ms=g(r'aria-label="Metascore (\d+) out of 100"'),us=g(r'aria-label="User score ([\d.]+) out of 10"'))
def browse(y1,y2):
    for kind in FL:
        out={}
        for n,sort in enumerate(('metascore','userscore')):
            for pg in range(1,41):
                rows=list(parse(get(f'https://www.metacritic.com/browse/{kind}/all/all/all-time/{sort}/?releaseYearMin={y1}&releaseYearMax={y2}&page={pg}'),kind))
                for r in rows:
                    o=out.setdefault(r['slug'],dict(t=r['t'],date=r['date'],ms=None,us=None))
                    if r['ms']:o['ms']=int(r['ms'])
                    if r['us']:o['us']=float(r['us'])
                v=[float(r['ms' if n==0 else 'us'] or 0) for r in rows]
                if not v or v[-1]<FL[kind][n]:break
            print(kind,sort,'pages',pg,'titles',len(out),flush=True)
        json.dump(out,open(WORK+f'browse_{kind}.json','w'),ensure_ascii=False)
def detail(kind,s):
    h=get(f'https://www.metacritic.com/{kind}/{s}/')
    g=lambda p:(re.search(p,h) or [None,None])[1]
    d=dict(ms=g(r'aria-label="Metascore (\d+) out of 100"'),us=g(r'aria-label="User score ([\d.]+) out of 10"'),nc=g(r'Based on ([\d,]+) Critic Review'),nu=g(r'Based on ([\d,]+) User Rating'))
    if kind=='movie':d['date']=g(r'Release Date:</span><span[^>]*>([^<]+)<')
    if kind=='tv':d.update(gen=list(dict.fromkeys(re.findall(r'href="/browse/tv/all/([a-z0-9-]+)/"',h)))[:6],t=html.unescape(g(r'<h1[^>]*>\s*([^<]+?)\s*</h1>') or ''),date=g(r'Initial Release Date:?</span><span[^>]*>([^<]+)<') or g(r'Release Date:?</span><span[^>]*>([^<]+)<'))
    if kind=='game':
        i=h.find('hero-summary-developer');dev=re.findall(r'(?:href="/company/[^"]+/"[^>]*>|<span class="text-gray-800">)(?:<!--\[-->)?([^<]+)<',h[i:h.find('</p>',i)]) if i>=0 else []
        d.update(dev=[html.unescape(x).strip() for x in dev][:3],t=html.unescape(g(r'data-testid="hero-title"><h1[^>]*>([^<]+)</h1>') or ''),date=g(r'Initial Release Date:.{0,300}?([A-Z][a-z]{2} \d{1,2}, \d{4})') or g(r'Release Date:.{0,300}?([A-Z][a-z]{2} \d{1,2}, \d{4})'),genre=g(r'"genre":"([^"]+)"'),plat=g(r'"gamePlatform":\[([^\]]{0,300})\]'))
    return d if h else None
def need(kind):
    B=json.load(open(WORK+f'browse_{kind}.json'))
    return [s for s,b in B.items() if (b['ms'] or 62)+10*(b['us'] or 6.6)>=SUM[kind][b['ms'] is None or b['us'] is None]]
def details():
    for kind in FL:
        P=WORK+f'detail_{kind}.json';O=json.load(open(P)) if os.path.exists(P) else {};N=need(kind);print(kind,'details',len(N),flush=True)
        for n,s in enumerate(N):
            if s in O:continue
            d=detail(kind,s)
            if d:O[s]=d
            if n%20==0:json.dump(O,open(P,'w'),ensure_ascii=False);print(kind,n,flush=True)
        json.dump(O,open(P,'w'),ensure_ascii=False)
if __name__=='__main__':
    if sys.argv[1]=='browse':browse(sys.argv[2],sys.argv[3]);[print(k,'need',len(need(k))) for k in FL]
    else:details()
