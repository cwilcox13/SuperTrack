import json,re,subprocess,time,os,html,sys
W_,N_=int(sys.argv[1]),int(sys.argv[2])
D=__import__('os').environ.get('LB_DATA','data/')
slugs=json.load(open(D+'tvneed.json'))[W_::N_];OUT=D+f'tvdetB{W_}.json';out=json.load(open(OUT)) if os.path.exists(OUT) else {}
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
for n,s in enumerate(slugs):
    if s in out:continue
    try:h=subprocess.run(['curl','-sL','-A',UA,'--max-time','30',f'https://www.metacritic.com/tv/{s}/'],capture_output=True,timeout=40).stdout.decode('utf8','ignore')
    except Exception:h=''
    g=lambda p:(re.search(p,h) or [None,None])[1]
    out[s]=dict(ms=g(r'aria-label="Metascore (\d+) out of 100"'),us=g(r'aria-label="User score ([\d.]+) out of 10"'),nc=g(r'Based on ([\d,]+) Critic Review'),nu=g(r'Based on ([\d,]+) User Rating'),
        gen=list(dict.fromkeys(re.findall(r'href="/browse/tv/all/([a-z0-9-]+)/"',h)))[:6],t=html.unescape(g(r'<h1[^>]*>\s*([^<]+?)\s*</h1>') or ''),date=g(r'Initial Release Date:?</span><span[^>]*>([^<]+)<') or g(r'Release Date:?</span><span[^>]*>([^<]+)<'))
    if n%25==0:json.dump(out,open(OUT,'w'));print(n,len(slugs),flush=True)
    time.sleep(0.2)
json.dump(out,open(OUT,'w'));print('done',len(out))
