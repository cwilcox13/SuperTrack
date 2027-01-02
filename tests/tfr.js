const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY,bypass:'localhost,127.0.0.1'}});const c=await b.newContext({...devices['iPhone 17 Pro Max'],ignoreHTTPSErrors:true});
await c.route(/^https:/,async r=>{if(!/wikidata\.org/.test(r.request().url()))return r.abort();try{const resp=await r.fetch({timeout:80000,headers:{...r.request().headers(),'user-agent':'SuperTrackListBuilder/1.0 (personal, low-volume)'}});await r.fulfill({response:resp,headers:{...resp.headers(),'access-control-allow-origin':'*'}})}catch(e){r.abort()}});
const p=await c.newPage();p.on('response',r=>{if(/wikidata/.test(r.url()))console.log('RESP',r.status(),decodeURIComponent(r.url()).slice(0,260).replace(/\s+/g,' '))});const errs=[];p.on('pageerror',e=>errs.push(e.message+' @ '+String(e.stack).split('\n').slice(1,3).join(' | ')));p.on('requestfailed',r=>errs.push('FAIL '+r.url().slice(0,80)+' '+(r.failure()||{}).errorText));p.on('console',m=>{if(m.type()==='error')errs.push('console '+m.text())});
await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now(),its=[{id:'fr-1',t:'Iron Man',type:'film',st:'doing',rd:'2008',tm:1726,up:now,at:now},{id:'fr-2',t:'Loki',type:'show',st:'doing',up:now-1,at:now},{id:'fr-3',t:'The Legend of Zelda: Breath of the Wild',type:'game',st:'doing',gm:{id:'Q17185964',at:now},up:now-2,at:now}];
await p.evaluate(a=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');for(const x of a)tx.objectStore('items').put(x);const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');tx.oncomplete=res}}),its);
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const which=process.argv[2]||'fr-1';console.log('early errors',errs,await p.evaluate(()=>typeof openForm));
await p.click('#types .chip[data-t="'+(process.argv[3]||'film')+'"]');await p.click('[data-tab="doing"]');await p.waitForTimeout(300);await p.click('#list .item .meta');
await p.waitForFunction(()=>{const e=document.querySelector('dialog[open] .srbox[id$="fr"]');return e&&/titles|Couldn/.test(e.textContent)},null,{timeout:90000}).catch(()=>{});
const el=await p.$('dialog[open] .srbox[id$="fr"]');console.log((await el.textContent()).replace(/\s+/g,' ').slice(0,900));
if(await p.$('dialog[open] [data-frord="tl"]')){await p.click('dialog[open] [data-frord="tl"]');await p.waitForTimeout(300);console.log('STORY:',(await el.textContent()).replace(/\s+/g,' ').slice(0,900))}
await p.screenshot({path:'fr-'+which+'.png'});
console.log('errors',errs);await b.close()})();
