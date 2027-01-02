import os,sys
DATA=os.environ.get('LB_DATA',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data'))+os.sep
import json,sys
D=DATA
tl2=json.load(open(D+'tl2.json'));exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timelines.py')).read());cm=json.load(open(D+'classmap.json')) if __import__('os').path.exists(D+'classmap.json') else {}
ORD=['x','film','show','game','manga','book']
K={c:next((o for o in ORD if o in v),'') for c,v in cm.items()};K['Q1261214']='film'
TL={}
for name,v in tl2.items():
    F=v['F']
    if not F.startswith('Q'):print('SKIP no franchise',name);continue
    if F in TL:print('DUPLICATE',F,name,'and',TL[F]['n']);continue
    TL[F]={'n':{'A Song of Ice and Fire':'Game of Thrones','Nier':'Drakengard and Nier'}.get(name,name),'why':T[name][0],'y':max(int(e[2]) for e in v['l']),'l':[[e[0],e[1],int(e[2]),e[3]] for e in v['l']]}
ROOTS='(wd:Q11424 "film") (wd:Q5398426 "show") (wd:Q526877 "show") (wd:Q1261214 "film") (wd:Q7889 "game") (wd:Q21198342 "manga") (wd:Q8274 "manga") (wd:Q74262765 "manga") (wd:Q8261 "book") (wd:Q747381 "book") (wd:Q149537 "book") (wd:Q7725634 "book") (wd:Q24862 "x") (wd:Q21191270 "x") (wd:Q3464665 "x") (wd:Q209163 "x") (wd:Q1066707 "x") (wd:Q18011172 "x") (wd:Q21514702 "x") (wd:Q26225765 "x") (wd:Q24856 "x") (wd:Q1667921 "x") (wd:Q7058673 "x") (wd:Q1004 "x") (wd:Q14406742 "x") (wd:Q838795 "x") (wd:Q7216866 "x")'
out='/* built-in story ("timeline") orders, by Wikidata franchise id: [kind, title, year, Wikidata id]. Built '+sys.argv[1]+' */\n'
out+='const TL_AT='+json.dumps(sys.argv[1])+';\nconst TL='+json.dumps(TL,ensure_ascii=False,separators=(',',':'))+';\n'
out+='/* Wikidata classes already sorted into a kind ("x" = left out: episodes, seasons, short films, DLC, film series...; "" = none of the five) */\nconst WD_KIND='+json.dumps(K,separators=(',',':'))+';\n'
out+='const WD_ROOTS='+json.dumps(ROOTS)+';\n'
open(os.path.join(sys.argv[2],'tl.js'),'w').write(out);print(len(TL),'franchises',sum(len(v['l']) for v in TL.values()),'titles',len(K),'classes',len(out)//1024,'KB')
