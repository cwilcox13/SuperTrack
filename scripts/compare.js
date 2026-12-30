// usage: node compare.js OLD_best.js NEW_best.js : what changed in the spares, and a check that the main lists did not
const fs=require('fs');const load=f=>new Function(fs.readFileSync(f,'utf8')+';return {BEST,BEST_FROM,BEST_MORE}')();
const o=load(process.argv[2]),n=load(process.argv[3]);
console.log('main lists same:',JSON.stringify(o.BEST)===JSON.stringify(n.BEST)&&JSON.stringify(o.BEST_FROM)===JSON.stringify(n.BEST_FROM));
const head=f=>fs.readFileSync(f,'utf8').replace(/\nconst BEST_MORE=[^\n]*/,'').trim();console.log('rest of file same:',head(process.argv[2])===head(process.argv[3]));
for(const t in n.BEST_MORE){const key=r=>r[0]+'|'+r[1],a=o.BEST_MORE[t],b=n.BEST_MORE[t],A=new Set(a.map(key)),B=new Set(b.map(key));
 const inn=b.filter(r=>!A.has(key(r))),out=a.filter(r=>!B.has(key(r)));
 console.log(`\n${t}: ${b.length} spares, ${inn.length} new, ${out.length} gone, no creator: ${b.filter(r=>!r[2]).map(r=>r[0]).join(', ')||'none'}`);
 inn.forEach(r=>console.log('  + '+r.join(' | ')));out.forEach(r=>console.log('  - '+r.join(' | ')));}
