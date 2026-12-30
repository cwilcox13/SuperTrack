const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13']});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('.chip[data-t="film"]');await p.waitForTimeout(200);await p.click('#best');await p.waitForSelector('#glist .gb');await p.uncheck('#ghide');await p.waitForTimeout(200);
const t=await p.textContent('#glist .gb h3');await p.click('#glist .gb [data-g="nope"]');await p.waitForTimeout(400);
console.log('title',t,'| status',await p.textContent('#glist .gb .gopen'),'| sum',await p.textContent('#gsum'));
await p.screenshot({path:process.argv[2]+'/nope.png',clip:{x:0,y:0,width:390,height:520}});
await p.check('#ghide');await p.waitForTimeout(200);console.log('first after hide',await p.textContent('#glist .gb h3'));
await p.click('#gdone');await p.waitForTimeout(200);;
console.log('errors',errs);await b.close()})();
