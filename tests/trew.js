const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now(),get=id=>p.evaluate(id=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const q=r.result.transaction('items').objectStore('items').get(id);q.onsuccess=()=>res(q.result)}}),id);
await p.evaluate(a=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');for(const x of a)tx.objectStore('items').put(x);const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');tx.oncomplete=res}}),
 [{id:'rw1',t:'Done Show',type:'show',st:'done',s:9,d:'2026-05-01',w:{'1x1':'2026-04-01','1x2':'2026-04-02','2x1':'2026-05-01'},up:now,at:now},{id:'rw2',t:'Going Show',type:'show',st:'doing',w:{'1x1':'2026-04-01'},up:now-1,at:now}]);
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const ok=(v,m)=>{if(!v)errs.push('FAIL '+m)};
await p.click('#types .chip[data-t="show"]');await p.click('[data-tab="doing"]');await p.waitForTimeout(200);await p.click('#list .item .meta');await p.waitForTimeout(300);
ok(!(await p.isVisible('#erew')),'no rewatch on in-progress show');await p.click('#ex');await p.waitForTimeout(200);
await p.click('[data-tab="done"]');await p.waitForTimeout(200);await p.click('#list .item .meta');await p.waitForTimeout(300);
const box=await p.locator('#erew').boundingBox();console.log('button y',box&&Math.round(box.y));ok(await p.isVisible('#erew'),'rewatch shown');
const s0=(await get('rw1')).s;await p.click('#erew');await p.waitForTimeout(400);let x=await get('rw1');console.log(x.st,JSON.stringify(x.w),x.s,x.d,await p.textContent('#eprog'));
ok(x.st==='doing'&&!Object.keys(x.w).length&&x.s===s0,'cleared, in progress, rating kept');ok(!(await p.isVisible('#erew')),'button hidden after');
await p.click('#tu');await p.waitForTimeout(400);x=await get('rw1');ok(x.st==='done'&&Object.keys(x.w).length===3,'undo');
await p.screenshot({path:'rew.png'});console.log('errors',errs);await b.close()})();
