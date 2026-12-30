import json,subprocess,time,sys
D=__import__('os').environ.get('LB_DATA','data/')
def sparql(q):
    for a in range(4):
        r=subprocess.run(['curl','-s','-A','SuperTrackListBuilder/1.0 (personal, low-volume)','--max-time','150','-G','--data-urlencode','query='+q,'-H','Accept: application/sparql-results+json','https://query.wikidata.org/sparql'],capture_output=True).stdout
        try:return json.loads(r)['results']['bindings']
        except Exception:time.sleep(15)
    print('failed',q[:150],file=sys.stderr);return []
F='''(MIN(YEAR(?d)) AS ?y) (MAX(?n) AS ?links) (GROUP_CONCAT(DISTINCT ?dl;separator="|") AS ?dev) (GROUP_CONCAT(DISTINCT ?tl;separator="|") AS ?ty) (SAMPLE(?lab) AS ?label)'''
B='''?item wikibase:sitelinks ?n . OPTIONAL { ?item rdfs:label ?lab FILTER(LANG(?lab)="en") }
 OPTIONAL { ?item wdt:P577 ?d } OPTIONAL { ?item wdt:P178 ?d0 . ?d0 rdfs:label ?dl FILTER(LANG(?dl)="en") }
 OPTIONAL { ?item wdt:P31 ?t0 . ?t0 rdfs:label ?tl FILTER(LANG(?tl)="en") }'''
def row(b):
    v=lambda k:b.get(k,{}).get('value','')
    return dict(label=v('label'),y=v('y'),links=int(v('links') or 0),dev=v('dev'),ty=v('ty'))
def by_slugs(slugs):
    W={}
    for i in range(0,len(slugs),80):
        vals=' '.join('"game/'+s+'"' for s in slugs[i:i+80])
        for b in sparql(f'SELECT ?mc {F} WHERE {{ VALUES ?mc {{ {vals} }} ?item wdt:P1712 ?mc . {B} }} GROUP BY ?mc'):W[b['mc']['value'][5:]]=row(b)
        time.sleep(2)
    return W
if __name__=='__main__':
    W={}
    for b in sparql(f'SELECT ?mc {F} WHERE {{ ?item wdt:P1712 ?mc ; wikibase:sitelinks ?n . FILTER(STRSTARTS(?mc,"game/")) FILTER(?n >= 30) {B} }} GROUP BY ?mc'):
        W[b['mc']['value'][5:]]=row(b)
    json.dump(W,open(D+'wdgame.json','w'),ensure_ascii=False);print('popular games',len(W))
