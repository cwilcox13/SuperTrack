const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices[process.argv[3]||'iPhone 13']});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});
await p.click('.chip[data-t="film"]');await p.waitForTimeout(200);await p.click('#best');await p.waitForSelector('#glist .gb');
await p.screenshot({path:process.argv[2]+'/fin0.png',clip:{x:0,y:250,width:400,height:260}});
await p.click('#glist .gb [data-g="fin"]');await p.waitForTimeout(500);console.log('rate open',await p.evaluate(()=>document.getElementById('rdlg').open),await p.textContent('#qt'));
await p.click('#qskip');await p.waitForTimeout(300);console.log('first row now',await p.textContent('#glist .gb h3'),'|',await p.textContent('#gsum'),'| checked',await p.isChecked('#ghide'));
console.log('errors',errs);await b.close()})();
