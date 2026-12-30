import json,subprocess,time,re,urllib.parse
D=__import__('os').environ.get('LB_DATA','data/')
EN=json.load(open(D+'tven.json'));INTRO=json.load(open(D+'tvintro.json'));inv={v:k for k,v in EN.items()}
for rnd in range(3):
    titles=[t for t,s in inv.items() if s not in INTRO];print('round',rnd,'remaining',len(titles),flush=True)
    for i in range(0,len(titles),20):
        q='https://en.wikipedia.org/w/api.php?action=query&format=json&prop=extracts&exintro=1&explaintext=1&exlimit=20&redirects=1&titles='+urllib.parse.quote('|'.join(titles[i:i+20]))
        r=subprocess.run(['curl','-s','-A','SuperTrackListBuilder/1.0 (personal, low-volume)','--max-time','25',q],capture_output=True).stdout
        try:j=json.loads(r)
        except Exception:time.sleep(40);continue
        red={}
        for x in j['query'].get('normalized',[])+j['query'].get('redirects',[]):red[x['to']]=red.get(x['from'],x['from'])
        for p in j['query']['pages'].values():
            t=p.get('title');t=red.get(t,t)
            if t in inv:INTRO[inv[t]]=(p.get('extract') or '')[:600]
        json.dump(INTRO,open(D+'tvintro.json','w'),ensure_ascii=False);time.sleep(10)
print('done',len(INTRO),'of',len(inv))
