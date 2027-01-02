/* franchise follows a rename; finishing a rewatch updates the finished date */
const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});let asked=[];
await c.route(/^https:/,async r=>{const u=decodeURIComponent(r.request().url());if(!/wikidata\.org/.test(u))return r.abort();asked.push(u);
  const J=o=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:JSON.stringify(o)}),B=a=>J({results:{bindings:a}}),E=q=>({type:'uri',value:'http://www.wikidata.org/entity/'+q}),L=v=>({type:'literal',value:v});
  if(/wbsearchentities/.test(u))return J({search:/Iron Man/.test(u)?[{id:'Q192724',label:'Iron Man',description:'2008 film'}]:[{id:'Q777',label:'Plain Film',description:'2001 film'}]});
  if(/GROUP BY \?it/.test(u))return B([{it:E('Q192724'),te:L('Iron Man'),cs:L('http://www.wikidata.org/entity/Q11424'),date:L('2008-05-02')}]);
  if(/BIND\(1 AS \?w\)/.test(u))return B([]);return B([])});
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));const ok=(v,m)=>{if(!v)errs.push('FAIL '+m)};
await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now(),get=id=>p.evaluate(id=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const q=r.result.transaction('items').objectStore('items').get(id);q.onsuccess=()=>res(q.result)}}),id);
await p.evaluate(a=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');for(const x of a)tx.objectStore('items').put(x);const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');tx.oncomplete=res}}),
 [{id:'a1',t:'Iron Man',type:'film',st:'doing',rd:'2008',up:now,at:now},{id:'s1',t:'Ended Show',type:'show',st:'done',d:'2020-01-01',w:{'1x1':'2019-12-31'},tv:{id:5,name:'Ended Show',st:'Ended',pr:'2019-01-01',e:{'1x1':['Pilot','2019-01-01']},at:now,v:9},up:now-1,at:now}]);
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('#types .chip[data-t="film"]');await p.click('[data-tab="doing"]');await p.waitForTimeout(200);await p.click('#list .item .meta');
await p.waitForFunction(()=>/titles/.test(document.getElementById('ffr').textContent),null,{timeout:15000});
ok(/Marvel/.test(await p.textContent('#ffr')),'franchise shown');
await p.fill('#ft','Plain Film');await p.click('#f button[type=submit]');await p.waitForTimeout(300);
let x=await get('a1');ok(x.fr&&x.fr.k==='film|iron man','sig stored before reopen: '+JSON.stringify(x.fr));
await p.click('#list .item .meta');await p.waitForTimeout(1200);x=await get('a1');
ok(!/Marvel/.test(await p.textContent('#ffr')),'old franchise gone after rename: '+(await p.textContent('#ffr')).slice(0,80));ok(x.fr&&x.fr.none&&x.fr.k==='film|plain film','looked again: '+JSON.stringify(x.fr));
await p.keyboard.press('Escape');await p.waitForTimeout(200);
/* rewatch then finish: date becomes the last episode watched */
await p.click('#types .chip[data-t="show"]');await p.click('[data-tab="done"]');await p.waitForTimeout(200);await p.click('#list .item .meta');await p.waitForTimeout(300);
await p.click('#erew');await p.waitForTimeout(300);await p.dispatchEvent('#eseas input[data-ep="1x1"]','click');await p.waitForTimeout(500);x=await get('s1');
console.log(x.st,x.d,JSON.stringify(x.w));ok(x.st==='done'&&x.d===Object.values(x.w)[0]&&x.d>'2020-01-01','finish date updated');
console.log('errors',errs);await b.close()})();
