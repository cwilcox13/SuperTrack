/* franchise section with canned Wikidata answers: release groups, story order, a new title placed after the one it follows, add and open */
const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});
const sent=[];
const mem=[['Q192724','Iron Man','Q11424','2008-05-02'],['Q23010088','Loki','Q5398426','2021-06-09'],['Q466611','The Incredible Hulk','Q11424','2008-06-13'],['Q999001','Brand New Title','Q11424','2031-01-01','Q23010088'],['Q999002','Old Lego Thing','Q7889','2013-01-01'],['Q999003','An Episode','Q21191270','2021-06-09'],['Q182218',"Marvel's The Avengers",'Q11424','2012-05-04']];
await c.route(/^https:/,async r=>{const u=decodeURIComponent(r.request().url());if(!/wikidata\.org/.test(u))return r.abort();sent.push(u);
  const J=o=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:JSON.stringify(o)});
  const B=a=>J({results:{bindings:a}});const E=q=>({type:'uri',value:'http://www.wikidata.org/entity/'+q}),L=v=>({type:'literal',value:v});
  if(/wbsearchentities/.test(u))return J({search:[{id:'Q192724',label:'Iron Man',description:'2008 film directed by Jon Favreau'},{id:'Q5',label:'Iron Man',description:'fictional character'}]});
  if(/sparql/.test(u)){
    if(/wdt:P279\*/.test(u))return B([['Q11424','film'],['Q5398426','show'],['Q7889','game'],['Q21191270','x']].map(([c,k])=>({c:E(c),k:L(k)})));
    if(/GROUP BY \?it/.test(u))return B(mem.map(m=>({it:E(m[0]),te:L(m[1]),cs:L('http://www.wikidata.org/entity/'+m[2]),date:L(m[3]+'T00:00:00Z'),...(m[4]?{f1:E(m[4])}:{})})));
    if(/BIND\(1 AS \?w\)/.test(u))return B([{f:E('Q642878'),w:L('1'),le:L('Marvel Cinematic Universe')}]);
    if(/wdt:P4947|wdt:P345/.test(u))return B([]);
    return B([])}
  return J({entities:{}})});
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now();await p.evaluate(a=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');for(const x of a)tx.objectStore('items').put(x);const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');tx.oncomplete=res}}),
  [{id:'f1',t:'Iron Man',type:'film',st:'doing',rd:'2008',up:now,at:now},{id:'f2',t:'The Avengers',type:'film',st:'done',s:8,up:now-5,at:now}]);
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('#types .chip[data-t="film"]');await p.click('[data-tab="doing"]');await p.waitForTimeout(200);await p.click('#list .item .meta');
await p.waitForFunction(()=>/titles/.test(document.getElementById('ffr').textContent),null,{timeout:15000});
const T=async()=>(await p.textContent('#ffr')).replace(/\s+/g,' ');
let t=await T();console.log('RELEASE:',t.slice(0,600));
const ok=(c,m)=>{if(!c)errs.push('FAIL '+m)};
ok(!/An Episode/.test(t),'episode left out');ok(/Movies · \d/.test(t)&&/TV · 1/.test(t),'groups');ok(/Iron Man.*This one/.test(t),'this one');ok(/Marvel's The Avengers.*Finished/.test(t),'in log by story-order title');
ok(/Captain America: The First Avenger/.test(t),'built-in timeline titles added');
await p.click('#ffr [data-frord="tl"]');await p.waitForTimeout(150);t=await T();console.log('STORY:',t.slice(0,900));
const iCap=t.indexOf('Captain America: The First Avenger'),iIM=t.indexOf('Iron Man'),iLoki=t.indexOf('Loki'),iNew=t.indexOf('Brand New Title');
ok(iCap>=0&&iCap<iIM,'story: Cap before Iron Man');ok(iNew>iLoki&&iNew>=0,'new title after the one it follows');ok(/Brand New Title.*New/.test(t),'marked new');
ok(/Not in the story order · 1/.test(t),'old unplaced group');
const n0=await p.evaluate(()=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const q=r.result.transaction('items').objectStore('items').count();q.onsuccess=()=>res(q.result)}}));
await p.click('#ffr li:has-text("The Incredible Hulk") [data-fra]');await p.waitForTimeout(400);t=await T();ok(/The Incredible Hulk.*Up next/.test(t),'added shows Up next');
const n1=await p.evaluate(()=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const q=r.result.transaction('items').objectStore('items').count();q.onsuccess=()=>res(q.result)}}));ok(n1===n0+1,'saved '+n0+'->'+n1);
/* stored: only ids */
const fr=await p.evaluate(()=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const q=r.result.transaction('items').objectStore('items').get('f1');q.onsuccess=()=>res(q.result.fr)}}));console.log('stored fr',JSON.stringify(fr));ok(fr&&fr.f==='Q642878'&&fr.q==='Q192724','stored ids');
/* reopen: order remembered, no second lookup of the franchise */
const before=sent.length;await p.click('#dlg #fx, #dlg .top .btn').catch(()=>{});await p.keyboard.press('Escape');await p.waitForTimeout(200);await p.click('#list .item .meta');await p.waitForTimeout(500);t=await T();
ok(/aria-pressed|Story order/.test(t),'story');ok(sent.length===before,'cached: '+(sent.length-before)+' new requests');
/* what was sent: ids and the title, nothing else */
console.log('SENT',sent.map(u=>u.replace(/\s+/g,' ').slice(0,140)));
await p.click('#ffr [data-fro="f2"]');await p.waitForTimeout(400);ok(/The Avengers/.test(await p.textContent('#dt')),'open in-log title');
console.log('errors',errs);await b.close()})();
