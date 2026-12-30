import json,subprocess,time,sys
D=__import__('os').environ.get('LB_DATA','data/')
exec(open(D+'wdbook.py').read().split("ROOTS=")[0])
M=json.load(open(D+'malrank.json'));ids=[i for i,m in M.items() if m['ty']=='Manga']
L={}
for k in range(0,len(ids),400):
    v=' '.join('"%s"'%i for i in ids[k:k+400])
    q='''SELECT ?mal (MAX(?l) AS ?L) WHERE { VALUES ?mal {%s} ?it wdt:P4087 ?mal .
    { ?it wikibase:sitelinks ?l } UNION { ?it wdt:P8345 ?f . ?f wikibase:sitelinks ?l } UNION { ?it wdt:P179 ?f . ?f wikibase:sitelinks ?l } UNION { ?x wdt:P144 ?it . ?x wikibase:sitelinks ?l } UNION { ?it wdt:P4969 ?x . ?x wikibase:sitelinks ?l } } GROUP BY ?mal'''%v
    r=sparql(q)
    if r is None:print('fail',k);continue
    for b in r:L[b['mal']['value']]=int(b['L']['value'])
    print(k,len(L),flush=True);time.sleep(2)
json.dump(L,open(D+'mlinks.json','w'))
