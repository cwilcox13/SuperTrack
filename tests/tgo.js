const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13']});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('.chip[data-t="film"]');await p.waitForTimeout(200);await p.click('#best');await p.waitForSelector('#glist .gb');
await p.screenshot({path:process.argv[2]+'/go0.png',clip:{x:0,y:250,width:400,height:300}});
await p.uncheck('#ghide');await p.click('#glist .gb [data-g="go"]');await p.waitForTimeout(400);console.log('film',await p.textContent('#glist .gb .gopen'),'|',await p.textContent('#gsum'));
await p.click('#gdone');await p.click('.chip[data-t="game"]');await p.waitForTimeout(200);await p.click('#best');await p.waitForSelector('#glist .gb');
await p.click('#glist .gb [data-g="go"]');await p.waitForTimeout(400);console.log('pdlg open',await p.evaluate(()=>document.getElementById('pdlg').open),JSON.stringify(await p.textContent('#gtype')),JSON.stringify(await p.textContent('#gsum')),JSON.stringify((await p.textContent('#glist .gb .recb')).replace(/\s+/g,' ')));
console.log('chips',await p.$$eval('#popts .chip',l=>l.map(c=>c.textContent).join(',')));await p.click('#popts .chip');await p.waitForTimeout(200);console.log('go disabled',await p.$eval('#pgo',e=>e.disabled));await p.screenshot({path:process.argv[2]+'/pd.png'});await p.waitForTimeout(400);console.log('game',await p.textContent('#glist .gb .gopen'),'|',await p.textContent('#gsum'));
console.log('errors',errs);await b.close()})();
