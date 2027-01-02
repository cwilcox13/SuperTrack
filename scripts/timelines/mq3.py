import os,sys
DATA=os.environ.get('LB_DATA',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data'))+os.sep
import sys,time,collections;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from sq import sparql
def Q1(F): return f'''SELECT ?it (COALESCE(SAMPLE(?le),SAMPLE(?lm)) AS ?t) (GROUP_CONCAT(DISTINCT ?c) AS ?cs) (MIN(?d) AS ?date) (SAMPLE(?fo) AS ?f1) (SAMPLE(?fb) AS ?f2) WHERE {{
 {{ ?it wdt:P8345 wd:{F} }} UNION {{ ?it wdt:P179 wd:{F} }} UNION {{ ?it wdt:P179 ?s . ?s wdt:P8345 wd:{F} }}
 ?it wdt:P31 ?c .
 OPTIONAL {{ ?it rdfs:label ?le FILTER(LANG(?le)="en") }} OPTIONAL {{ ?it rdfs:label ?lm FILTER(LANG(?lm)="mul") }} OPTIONAL {{ ?it wdt:P577|wdt:P580 ?d }} OPTIONAL {{ ?it wdt:P155 ?fo }} OPTIONAL {{ ?it wdt:P156 ?fb }}
}} GROUP BY ?it LIMIT 3000'''
def Q2(cs): return '''SELECT ?c ?k WHERE { VALUES ?c { %s } ?c wdt:P279* ?root . VALUES (?root ?k) { (wd:Q11424 "film") (wd:Q5398426 "show") (wd:Q526877 "show") (wd:Q7889 "game") (wd:Q21198342 "manga") (wd:Q8274 "manga") (wd:Q74262765 "manga") (wd:Q8261 "book") (wd:Q747381 "book") (wd:Q149537 "book") (wd:Q7725634 "book") (wd:Q24862 "x") (wd:Q21191270 "x") (wd:Q3464665 "x") (wd:Q209163 "x") (wd:Q1066707 "x") (wd:Q18011172 "x") (wd:Q21514702 "x") (wd:Q26225765 "x") (wd:Q24856 "x") (wd:Q1667921 "x") (wd:Q7058673 "x") (wd:Q1004 "x") (wd:Q14406742 "x") (wd:Q838795 "x") (wd:Q7216866 "x") } }'''%' '.join('wd:'+c for c in cs)
ORD=['x','film','show','game','manga','book']
import os,json
CM={k:set(v) for k,v in json.load(open(os.path.join(DATA,'classmap.json'))).items()} if os.path.exists(os.path.join(DATA,'classmap.json')) else {}
def classify(need):
    for i in range(0,len(need),150):
        part=need[i:i+150];r=sparql(Q2(part))
        if r is None:continue
        for c in part:CM.setdefault(c,set())
        for b in r:CM[b['c']['value'].rsplit('/',1)[1]].add(b['k']['value'])
def members(F):
    r=sparql(Q1(F)) or [];rows=[]
    for b in r:
        q=b['it']['value'].rsplit('/',1)[1];t=b.get('t',{}).get('value','')
        if t:rows.append({'q':q,'t':t,'cs':[c.rsplit('/',1)[1] for c in b['cs']['value'].split()],'y':b.get('date',{}).get('value','')[:4],'f1':b.get('f1',{}).get('value','').rsplit('/',1)[-1],'f2':b.get('f2',{}).get('value','').rsplit('/',1)[-1]})
    need=sorted({c for x in rows for c in x['cs'] if c not in CM})
    classify(need)
    out=[]
    for x in rows:
        ks=set().union(*[CM.get(c,set()) for c in x['cs']])
        k=next((o for o in ORD if o in ks),None)
        if k and k!='x':x['k']=k;out.append(x)
    return out,len(rows),len(need)
if __name__=='__main__':
    for F in sys.argv[1:]:
        t=time.time();m,n,nc=members(F);print(F,len(m),'of',n,'classes',nc,round(time.time()-t,1),'s',collections.Counter(x['k'] for x in m))
        for x in sorted(m,key=lambda x:x['y'] or '9999')[:int(__import__('os').environ.get('SHOW','0'))]:print('  ',x['k'],x['y'],x['t'])
