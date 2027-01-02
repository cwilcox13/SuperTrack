/* two Best-list rows with one title: matched by year */
const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now();await p.evaluate(a=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');for(const x of a)tx.objectStore('items').put(x);const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');tx.oncomplete=res}}),
 [{id:'tm1',t:'Teenage Mutant Ninja Turtles',type:'show',st:'done',rd:'2012',up:now,at:now}]);
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('#types .chip[data-t="show"]');await p.click('#best');await p.waitForTimeout(300);await p.uncheck('#ghide');await p.waitForTimeout(300);
const rows=await p.$$eval('#glist .gb',a=>a.filter(e=>/Ninja Turtles/.test(e.textContent)).map(e=>e.textContent.replace(/\s+/g,' ').slice(0,90)));console.log(rows,await p.textContent('#gsum'));
if(!(rows.length===2&&/2012.*Finished/.test(rows.find(r=>/2012/.test(r))||'')&&!/Finished/.test(rows.find(r=>/2003/.test(r))||'')))errs.push('FAIL year match');
console.log('errors',errs);await b.close()})();
