const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 17 Pro Max']});await c.route(/^https:/,r=>r.abort());
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
let t=Date.now();await p.goto('http://localhost:8765/');await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});console.log('first open splash ms',Date.now()-t);
t=Date.now();await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});console.log('reopen soon after ms',Date.now()-t);
await p.evaluate(()=>localStorage.setItem('seen',String(Date.now()-3600e3)));t=Date.now();await p.reload();await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:15000});console.log('reopen after an hour ms',Date.now()-t);
console.log('errors',errs);await b.close()})();
