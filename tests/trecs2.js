const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});
// a tiny fake TMDB: three crime dramas you love; one sitcom you disliked
const K=(...a)=>a.map(i=>({id:i,name:'kw'+i}));
const show=(id,name,g,v,n,extra={})=>({id,name,original_name:name,first_air_date:'2015-01-01',genre_ids:g,vote_average:v,vote_count:n,original_language:'en',overview:'',...extra});
const C={
 201:show(201,'Crime Match',[80,18],7.8,900),           // crime drama, shares themes
 202:show(202,'Kids Cartoon',[16,10762],8.2,3000),     // kids animation, popular, well rated
 203:show(203,'Space Saga',[18,10765],8.6,9000),    // sci-fi action, very popular
 204:show(204,'Plain Crime',[80,18],7.4,400),          // crime drama, few shared themes
 205:show(205,'Laugh Track',[35],7.9,2500),            // sitcom, like the one disliked
 206:show(206,'Breaking Point',[18,80],8.0,2000),      // drama crime, shares themes, popular
};
const KW={201:[100,101,102,103],202:[900,901],203:[800,801],204:[100],205:[700,701],206:[100,101,102]};
const RECS={1:[203,202,205,204,206,201],2:[203,202,205,206,201],3:[203,202,205,206,204,201],9:[205,202]};
const seedDet={1:{genres:[{id:80},{id:18}],kw:[100,101,102,103]},2:{genres:[{id:18},{id:80}],kw:[100,101,104]},3:{genres:[{id:80},{id:9648}],kw:[102,103,105]},9:{genres:[{id:35}],kw:[700,701]}};
await c.route(/^https:\/\/api\.themoviedb\.org\/3\/tv\/(\d+)(.*)$/,async r=>{const m=r.request().url().match(/\/tv\/(\d+)([^?]*)\?(.*)$/);const id=+m[1],sub=m[2],q=m[3];
  if(sub==='/recommendations')return r.fulfill({json:{results:[]}});
  if(seedDet[id]){const d=seedDet[id];return r.fulfill({json:{id,name:'Seed'+id,genres:d.genres,original_language:'en',created_by:[],networks:[],keywords:{results:K(...d.kw)},recommendations:{results:RECS[id].map(i=>C[i])},similar:{results:[]}}})}
  if(C[id])return r.fulfill({json:{...C[id],keywords:{results:K(...KW[id])},created_by:[],networks:[]}});
  return r.fulfill({json:{}})});
await c.route(/^https:\/\/api\.themoviedb\.org\/3\/discover.*/,r=>r.fulfill({json:{results:[]}}));
await c.route(/^https:\/\/(?!api\.themoviedb).*/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
const now=Date.now();const it=(n,name,s)=>({id:'bbbbbbbb-'+n,t:name,type:'show',st:'done',s,s5:1,tm:n,wp:{id:n,c:'US',at:1},up:now,at:now});
await p.evaluate(items=>new Promise(res=>{const r=indexedDB.open('media-log');r.onsuccess=()=>{const tx=r.result.transaction(['items','meta'],'readwrite');items.forEach(i=>tx.objectStore('items').put(i));const m=tx.objectStore('meta');m.put(Date.now(),'lastBackup');m.put(99,'bkCount');m.put('abcdefabcdefabcdefabcdefabcdef12','tmdbKey');tx.oncomplete=res}}),[it(1,'Seed1',5),it(2,'Seed2',5),it(3,'Seed3',4),it(9,'Seed9',1)]);
await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('.chip[data-t="show"]');await p.click('#recs');await p.waitForFunction(()=>document.querySelectorAll('#xlist .rec').length>0,null,{timeout:60000});await p.waitForTimeout(500);
console.log((await p.$$eval('#xlist .rec h3',a=>a.map(e=>e.textContent.trim()))).join(' > '));console.log('errors',errs);await b.close()})();
