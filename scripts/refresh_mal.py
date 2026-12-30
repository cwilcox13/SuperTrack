# Periodic refresh, MyAnimeList manga ranking: re-reads the first N places by popularity and merges into malrank.json.
# usage: refresh_mal.py POPULARITY_DEPTH RANKING_DEPTH [START]
import re,html,json,subprocess,time,sys,os
D=os.environ.get('LB_DATA','data/');UA='SuperTrackListBuilder/1.0 (personal, low-volume)'
M=json.load(open(D+'malrank.json'));old=set(M);bad=0
for mode,N in (('bypopularity',int(sys.argv[1])),('manga',int(sys.argv[2]))):
    for lim in range(int(sys.argv[3]) if len(sys.argv)>3 else 0,N,50):
        r=subprocess.run(['curl','-sL','-A',UA,'--max-time','40','-w','\n%{http_code}',f'https://myanimelist.net/topmanga.php?type={mode}&limit={lim}'],capture_output=True).stdout.decode('utf8','ignore');time.sleep(2.5)
        s,_,c=r.rpartition('\n');n=0
        for row in s.split('<tr class="ranking-list">')[1:]:
            m=re.search(r'href="https://myanimelist.net/manga/(\d+)/[^"]*" id="#area\d+" rel="#info\d+">([^<]+)</a></h3>',row)
            if not m:continue
            info=re.sub(r'\s+',' ',re.search(r'class="information di-ib mt4">(.*?)</div>',row,re.S).group(1))
            ty=re.match(r'\s*([A-Za-z\- ]+?) \(',info);mem=re.search(r'([\d,]+) members',info);sc=re.search(r'score-label score-\w+">([\d.]+|N/A)<',row)
            yr=re.search(r'<br> ?\w{3} (\d{4})|<br> ?(\d{4})',info);n+=1
            M[m.group(1)]=dict(t=html.unescape(m.group(2)),ty=ty.group(1) if ty else '',mem=int(mem.group(1).replace(',','')) if mem else 0,sc=float(sc.group(1)) if sc and sc.group(1)!='N/A' else None,y=int(yr.group(1) or yr.group(2)) if yr else None,info=info.strip())
        if not n:
            print('no rows',mode,lim,'HTTP',c);bad+=1
            if bad>=3:raise SystemExit('refused')
new=[i for i in M if i not in old];print('total',len(M),'new',len(new),[M[i]['t'] for i in new if M[i]['ty'] in ('Manga','Manhwa','Manhua')][:60])
json.dump(M,open(D+'malrank.json','w'),ensure_ascii=False)
