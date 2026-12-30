import json,subprocess,time,sys
D=__import__('os').environ.get('LB_DATA','data/')
def sparql(q,to=170):
    for a in range(3):
        r=subprocess.run(['curl','-s','-A','SuperTrackListBuilder/1.0 (personal, low-volume)','--max-time',str(to),'-G','--data-urlencode','query='+q,'-H','Accept: application/sparql-results+json','https://query.wikidata.org/sparql'],capture_output=True).stdout
        try:return json.loads(r)['results']['bindings']
        except Exception:print('retry',r[:120],file=sys.stderr);time.sleep(20)
    return None
ROOTS={'crimefic':'Q5937792','horrorfic':'Q16575965','spyfic':'Q20664331','psych':'Q590103','techno':'Q580850','noir':'Q26221026','weird':'Q732782','vampire':'Q111019576','spec':'Q9326077','dyst':'Q15062348','postapoc':'Q197949','althist':'Q224989','crimelit':'Q20664530','fantasy':'Q132311','sf':'Q24925','horror':'Q193606','crime':'Q208505','detective':'Q186424','mystery':'Q6585139','thriller':'Q182015','spy':'Q2421191','suspense':'Q622370','horrorlit':'Q2627389'}
import os
W=json.load(open(D+'wdbook.json')) if os.path.exists(D+'wdbook.json') else {}
for name,q in ROOTS.items():
    Q=f'''SELECT ?b (SAMPLE(?lab) AS ?t) (MIN(YEAR(?d)) AS ?y) (MAX(?n) AS ?links) (GROUP_CONCAT(DISTINCT ?al;separator="|") AS ?au) (GROUP_CONCAT(DISTINCT ?gl;separator="|") AS ?g) (GROUP_CONCAT(DISTINCT ?tl;separator="|") AS ?ty) WHERE {{
 ?b wdt:P136/wdt:P279* wd:{q} ; wikibase:sitelinks ?n ; wdt:P577 ?d . FILTER(?n >= 6) FILTER(YEAR(?d) >= 1900)
 ?b wdt:P31 ?ty0 . VALUES ?ty0 {{ wd:Q7725634 wd:Q8261 wd:Q149537 wd:Q571 wd:Q47461344 wd:Q1667921 wd:Q277759 }}
 OPTIONAL {{ ?b rdfs:label ?lab FILTER(LANG(?lab)="en") }}
 OPTIONAL {{ ?b wdt:P50 ?a . ?a rdfs:label ?al FILTER(LANG(?al)="en") }}
 OPTIONAL {{ ?b wdt:P136 ?g0 . ?g0 rdfs:label ?gl FILTER(LANG(?gl)="en") }}
 ?ty0 rdfs:label ?tl FILTER(LANG(?tl)="en")
}} GROUP BY ?b'''
    t0=time.time();r=sparql(Q)
    if r is None:print(name,'FAILED');continue
    for b in r:
        v=lambda k:b.get(k,{}).get('value','')
        W[v('b').rsplit('/',1)[1]]=dict(t=v('t'),y=v('y'),links=int(v('links') or 0),au=v('au'),g=v('g'),ty=v('ty'))
    print(name,len(r),'total',len(W),round(time.time()-t0),flush=True);time.sleep(3)
json.dump(W,open(D+'wdbook.json','w'),ensure_ascii=False)
