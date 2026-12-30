const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});
// a tiny fake TMDB: three crime dramas you love; one sitcom you disliked
const K=(...a)=>a.map(i=>({id:i,name:'kw'+i}));
const show=(id,name,g,v,n,extra={})=>({id,name,original_name:name,first_air_date:'2015-01-01',genre_ids:g,vote_average:v,vote_count:n,original_language:'en',overview:'',...extra});
const C={
 301:show(301,'Theme Match',[80,18],7.6,600),
 302:show(302,'Popular Drama',[18,80],8.3,8000),
 303:show(303,'Popular Drama 2',[18,80],8.2,7000),
 304:show(304,'Theme Match 2',[18,80],7.5,500)};
const KW={301:[100,101,102,103,104],302:[950,951],303:[960,961],304:[100,101,102,103]};
const RECS={},seedDet={};
for(let i=1;i<=15;i++){RECS[i]=[302,303,301,304];seedDet[i]={genres:[{id:18},{id:80}],kw:[100,101,102,103,104].concat(Array.from({length:20},(_,j)=>1000+i*30+j))}}
RECS[9]=[];seedDet[99]={genres:[{id:35}],kw:[]};
await c.route(/^https:\/\/api\.themoviedb\.org\/3\/tv\/(\d+)(.*)$/,async r=>{const m=r.request().url().match(/\/tv\/(\d+)([^?]*)\?(.*)$/);const id=+m[1],sub=m[2],q=m[3];
  if(sub==='/recommendations')return r.fulfill({json:{results:[]}});
  if(seedDet[id]){const d=seedDet[id];return r.fulfill({json:{id,name:'Seed'+id,genres:d.genres,original_language:'en',created_by:[],networks:[],keywords:{results:K(...d.kw)},recommendations:{results:RECS[id].map(i=>C[i])},similar:{results:[]}}})}
  if(C[id])return r.fulfill({json:{...C[id],keywords:{results:K(...KW[id])},created_by:[],networks:[]}});
  return r.fulfill({json:{}})});
await c.route(/^https:\/\/api\.themoviedb\.org\/3\/discover.*/,r=>r.fulfill({json:{results:[]}}));
await c.route(/^https:\/\/(?!api\.themoviedb).*/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now();const it=(n,name,s)=>({id:'bbbbbbbb-'+n,t:name,type:'show',st:'done',s,s5:1,tm:n,wp:{id:n,c:'US',at:1},up:now,at:now});
await p.evaluate(items=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');items.forEach(i=>tx.objectStore('items').put(i));const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');m.put('abcdefabcdefabcdefabcdefabcdef12','tmdbKey');tx.oncomplete=res}}),Array.from({length:15},(_,i)=>it(i+1,'Seed'+(i+1),5)));
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('.chip[data-t="show"]');await p.click('#recs');await p.waitForFunction(()=>document.querySelectorAll('#xlist .rec').length>0,null,{timeout:60000});await p.waitForTimeout(500);
console.log((await p.$$eval('#xlist .rec h3',a=>a.map(e=>e.textContent.trim()))).join(' > '));console.log('errors',errs);await b.close()})();
