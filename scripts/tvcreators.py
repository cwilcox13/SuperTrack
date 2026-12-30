import json,re,subprocess,time,urllib.parse,unicodedata,os
D=__import__('os').environ.get('LB_DATA','data/')
T=json.load(open(D+'tv500.json'));EN=json.load(open(D+'tven.json'))
CUR=json.load(open(__import__('os').environ.get('LB_DATA','data/')+'tv_now.json'))
blank={r[4] for r in CUR if not r[2]}
OUT=D+'tvcr.json';out=json.load(open(OUT)) if os.path.exists(OUT) else {}
def clean(v):
    v=re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>','',v,flags=re.S);v=re.sub(r'\{\{(?:[Uu]bl|[Pp]lainlist|[Hh]list|[Ff]latlist)\s*\|','',v)
    v=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]+)\]\]',r'\1',v);v=re.sub(r'<br\s*/?>|\n\*|\||\{\{|\}\}',';',v);v=re.sub(r"''+",'',v)
    names=[x.strip(' ;*') for x in re.split(r';|,| and ',v) if x.strip(' ;*') and len(x.strip())<40 and not re.search(r'=|based on|uncredited',x,re.I)]
    return names
for i,r in enumerate(T):
    if i+1 not in blank or r['slug'] in out:continue
    art=EN.get(r['slug'])
    if not art:out[r['slug']]=None;continue
    h=subprocess.run(['curl','-sL','-A','SuperTrackListBuilder/1.0 (personal, low-volume)','--max-time','25',"https://en.wikipedia.org/w/index.php?action=raw&redirect=yes&title="+urllib.parse.quote(art)],capture_output=True).stdout.decode('utf8','ignore')
    m=re.match(r'#REDIRECT\s*\[\[([^\]#]+)',h,re.I)
    if m:
        time.sleep(4);h=subprocess.run(['curl','-sL','-A','SuperTrackListBuilder/1.0 (personal, low-volume)','--max-time','25',"https://en.wikipedia.org/w/index.php?action=raw&title="+urllib.parse.quote(m.group(1))],capture_output=True).stdout.decode('utf8','ignore')
    if 'too many requests' in h.lower():print('rate limited at',i,flush=True);time.sleep(60);continue
    m=re.search(r'\|\s*(?:creator|created_by|created by)\s*=\s*(.*?)\n\s*\|\s*[a-z_ ]+=',h,re.S|re.I)
    if not m:m=re.search(r'\|\s*(?:developer|developed_by|writer|director)\s*=\s*(.*?)\n\s*\|\s*[a-z_ ]+=',h,re.S|re.I)
    out[r['slug']]=clean(m.group(1)) if m else []
    json.dump(out,open(OUT,'w'),ensure_ascii=False);print(i+1,r['t'],out[r['slug']],flush=True);time.sleep(4)
print('done',len(out))
