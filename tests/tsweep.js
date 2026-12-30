const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|ERR_FAILED|net::/.test(m.text()))errs.push('console: '+m.text())});
await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now();const T=['film','show','game','book','manga'],S=['want','doing','done','drop'];const items=[];let n=0;
for(const t of T)for(const st of S)for(let i=0;i<6;i++){n++;items.push({id:'aaaaaaaa-'+n,t:(i==3?'A very long title that goes on and on and on to test wrapping on the phone '+n:'Item '+t+' '+st+' '+i),type:t,st,s:st==='done'&&i%2?(i%5)+1:0,rd:String(1990+i),d:st==='done'?'2025-0'+(i+1)+'-01':'',pf:t==='game'?'Steam':t==='book'?'Kindle':'',up:now-i*1e5,at:now-i*1e5,...(t==='show'?{tv:{id:i+1,n:8,eps:[[1,1,'Pilot','2020-01-01'],[1,2,'Two','2020-01-08']],end:i%2?1:0}}:{}) ,...(t==='manga'&&i==1?{mc:{c:'12',v:'3'}}:{})})}
items.push({id:'aaaaaaaa-x1',t:'<img src=x onerror=alert(1)>',type:'film',st:'want',up:now,at:now});
await p.evaluate(items=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');items.forEach(i=>tx.objectStore('items').put(i));const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');tx.oncomplete=res}}),items);
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const over=async w=>{const o=await p.evaluate(()=>{const W=innerWidth;return [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>W+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('[style*="overflow"],.hzs,#types,.eps,dialog:not([open])')}).slice(0,3).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right))});if(o.length)errs.push('overflow '+w+': '+o.join(', '))};
const chips=await p.$$eval('#types .chip',a=>a.map(e=>e.dataset.t));
for(const t of chips){await p.click(`#types .chip[data-t="${t}"]`);for(const tab of ['now','doing','done']){await p.click(`[data-tab="${tab}"]`);await p.waitForTimeout(80);
  const so=await p.$$eval('#so option',a=>a.map(o=>o.value));for(const v of so){await p.selectOption('#so',v);await p.waitForTimeout(40)}await over(t+'/'+tab);
  const cnt=await p.$$eval('#list .item',a=>a.length);if(cnt===0&&t!=='old')errs.push('empty list '+t+'/'+tab)}}
console.log('alert fired?',await p.evaluate(()=>window.__a||0));
// open each type item dialog, then close
await p.click('#types .chip[data-t="all"]').catch(()=>{});
for(const t of T){await p.click(`#types .chip[data-t="${t}"]`);await p.click('[data-tab="now"]');await p.click('#list .item .meta');await p.waitForTimeout(250);
  const open=await p.$$eval('dialog[open]',a=>a.map(d=>d.id));if(!open.length)errs.push('no dialog for '+t);await over('dialog '+t);await p.keyboard.press('Escape');await p.waitForTimeout(150);
  if((await p.$$('dialog[open]')).length)errs.push('dialog stuck open '+t)}
// header buttons
for(const id of ['stats','best','set','add']){const vis=await p.isVisible('#'+id);if(!vis)continue;await p.click('#'+id);await p.waitForTimeout(400);await over('btn '+id);
  const open=await p.$$eval('dialog[open]',a=>a.map(d=>d.id));if(!open.length)errs.push('nothing opened for '+id);await p.keyboard.press('Escape');await p.waitForTimeout(200);await p.keyboard.press('Escape');await p.waitForTimeout(150)}
// best list across categories
for(const t of T){await p.click(`#types .chip[data-t="${t}"]`);await p.click('#best');await p.waitForTimeout(400);await over('best '+t);const k=await p.$$eval('#glist > *',a=>a.length);console.log('best',t,k,await p.textContent('#gtype'));
  await p.uncheck('#ghide');await p.waitForTimeout(300);console.log('  all',await p.$$eval('#glist > *',a=>a.length));await p.check('#ghide');await p.click('#gdone');await p.waitForTimeout(150)}
await p.keyboard.press('Escape');
// rapid double taps on start buttons
await p.click('#types .chip[data-t="film"]');await p.click('[data-tab="now"]');const st=await p.$('[data-start]');if(st){await st.click();await st.click().catch(()=>{});await p.waitForTimeout(400)}
const doing=await p.evaluate(()=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const q=r.result.transaction('items').objectStore('items').getAll();q.onsuccess=()=>res(q.result.filter(x=>x.type==='film'&&x.st==='doing').length)}}));console.log('films in progress after start',doing);
console.log('errors',errs);await b.close()})();
