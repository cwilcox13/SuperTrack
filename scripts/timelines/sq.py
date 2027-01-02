import json,subprocess,sys,time
def sparql(q,to=120):
    for a in range(6):
        r=subprocess.run(['curl','-s','-A','SuperTrackListBuilder/1.0 (personal, low-volume)','--max-time',str(to),'-G','--data-urlencode','query='+q,'-H','Accept: application/sparql-results+json','https://query.wikidata.org/sparql'],capture_output=True,text=True).stdout
        try:
            out=json.loads(r)['results']['bindings'];time.sleep(1.5);return out
        except Exception:print('retry',r[:200],file=sys.stderr);time.sleep(15+a*15)
    return None
