/* "Not for me" titles go into backups and come back on restore */
const {chromium,devices}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max'],acceptDownloads:true});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));const ok=(v,m)=>{if(!v)errs.push('FAIL '+m)};
await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now();
const seed=a=>p.evaluate(a=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const d=r.result;const tx=d.transaction(['items','meta'],'readwrite');for(const x of a.items)tx.objectStore('items').put(x);tx.objectStore('meta').put(a.gone,'recGone');tx.objectStore('meta').put(Date.now(),'lastBackup');tx.objectStore('meta').put(99,'bkCount');tx.oncomplete=res}}),a);
const wipe=()=>p.evaluate(()=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');tx.objectStore('items').clear();tx.objectStore('meta').delete('recGone');tx.oncomplete=res}}));
const gone=()=>p.evaluate(()=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const q=r.result.transaction('meta').objectStore('meta').get('recGone');q.onsuccess=()=>res(q.result)}}));
await seed({items:[{id:'k1',t:'Keep Me',type:'film',st:'done',up:now,at:now}],gone:{film:[{t:'Bad Movie',type:'film',st:'drop',rd:'2001',c:'Someone',up:now-5,at:now}],show:[{t:'Dull Show',type:'show',st:'drop',up:now-4,at:now}]}});
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.evaluate(()=>{try{Object.defineProperty(navigator,'canShare',{value:undefined})}catch(e){}});
await p.click('#menu').catch(()=>{});await p.waitForTimeout(200);
const [dl]=await Promise.all([p.waitForEvent('download'),p.evaluate(()=>document.getElementById('exp').click())]);const path=await dl.path();const j=JSON.parse(fs.readFileSync(path,'utf8'));
console.log('backup notForMe',JSON.stringify(j.notForMe));ok(j.notForMe&&j.notForMe.film[0].t==='Bad Movie'&&j.notForMe.film[0].c==='Someone'&&j.notForMe.show[0].t==='Dull Show','exported');
ok(!('s' in j.notForMe.film[0])&&!('n' in j.notForMe.film[0]),'only identifying fields');
/* wipe, restore */
await wipe();
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
/* a backup with a Not-for-me title that is also in the log: that one is left out */
j.items.push({id:'k2abcdefg',t:'Dull Show',type:'show',st:'want',up:now,at:now});fs.writeFileSync('gone-backup.json',JSON.stringify(j));
await p.evaluate(()=>document.getElementById('imp').click());await p.waitForTimeout(200);await p.setInputFiles('#ifile','gone-backup.json');await p.waitForTimeout(300);await p.evaluate(()=>document.getElementById('inext').click());await p.waitForTimeout(800);
console.log('toast:',await p.textContent('#toast').catch(()=>''));
const g=await gone();console.log('restored',JSON.stringify(g&&Object.fromEntries(Object.entries(g).map(([k,v])=>[k,v.map(x=>x.t)]))));
ok(g&&g.film&&g.film.some(x=>x.t==='Bad Movie'),'film restored');ok(!(g.show||[]).some(x=>x.t==='Dull Show'),'in-log title left out');
/* a broken notForMe is ignored */
j.notForMe={film:'x',show:[null,7,{t:'<b>x</b>'}]};fs.writeFileSync('gone-backup.json',JSON.stringify(j));await p.evaluate(()=>document.getElementById('imp').click());await p.waitForTimeout(200);await p.setInputFiles('#ifile','gone-backup.json');await p.waitForTimeout(300);await p.evaluate(()=>document.getElementById('inext').click());await p.waitForTimeout(800);
console.log('errors',errs);await b.close()})();
