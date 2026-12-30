import re
OK={'Drama':r'drama','Comedy':r'comed|sitcom|satir|humou?r|parody|black comedy|dramedy','Sci-fi/fantasy':r'speculative fiction|science fiction|sci-fi|fantasy|space opera|superhero|supernatural|cyberpunk|dystopi|post-apocalyp|alternate history|time travel',
 'Crime/thriller':r'crime|thriller|detective|police|mystery|espionage|spy|neo-noir|noir|heist|legal|courtroom|procedural|gangster|mafia','Horror':r'horror|zombie|vampire|slasher|gothic','Animation':r'animat|anime|cartoon|stop.motion|adult animation'}
NO=r'reality|documentar|docuseries|docu-series|soap opera|telenovela|talk show|late-night|game show|quiz show|news program|newscast|news magazine|anthology|variety show|competition|cooking|stand-up|stand up|television special|concert|makeover|dating show|panel show|chat show|award ceremony'
def classify(text):
    t=(text or '').lower()
    if re.search(NO,t):return None
    g=[k for k,p in OK.items() if re.search(p,t)]
    return g or None
