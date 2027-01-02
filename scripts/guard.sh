#!/bin/sh
# usage: sh guard.sh APP_CHECKOUT   (run after committing, before pushing main)
# Refuses unless the new commit(s) on top of origin/main change only:
#   best.js: the BEST_MORE line (main lists, notes and everything else identical)
#   tl.js:   the TL and TL_AT lines (story orders: data only, checked below)
#   app.js:  the VERSION line;  sw.js: the media-log-vN line
set -e
cd "$1"
git fetch -q origin main
files=$(git diff --name-only origin/main HEAD | sort | tr '\n' ' ')
for f in $files; do case "$f" in best.js|tl.js|app.js|sw.js) ;; *) echo "GUARD FAIL: changed $f"; exit 1;; esac; done
bad=$(git diff -U0 origin/main HEAD -- app.js | grep '^[+-][^+-]' | grep -v '^[+-]const VERSION="[0-9]*";$' || true)
[ -z "$bad" ] || { echo "GUARD FAIL: app.js changed beyond VERSION"; echo "$bad" | cut -c1-200; exit 1; }
bad=$(git diff -U0 origin/main HEAD -- sw.js | grep '^[+-][^+-]' | grep -v '^[+-]const C="media-log-v[0-9]*";$' || true)
[ -z "$bad" ] || { echo "GUARD FAIL: sw.js changed beyond the cache name"; echo "$bad" | cut -c1-200; exit 1; }
bad=$(git diff -U0 origin/main HEAD -- best.js | grep '^[+-][^+-]' | grep -v '^[+-]const BEST_MORE=' || true)
[ -z "$bad" ] || { echo "GUARD FAIL: best.js changed outside BEST_MORE"; echo "$bad" | cut -c1-200; exit 1; }
OLD=$(mktemp); git show origin/main:best.js > "$OLD"
OLD="$OLD" node -e '
const fs=require("fs");const L=f=>new Function(fs.readFileSync(f,"utf8")+";return {BEST,BEST_FROM,BEST_MORE}")();
const o=L(process.env.OLD),n=L("best.js");
if(JSON.stringify(o.BEST)!==JSON.stringify(n.BEST)||JSON.stringify(o.BEST_FROM)!==JSON.stringify(n.BEST_FROM))throw "main lists changed";
const ok=s=>typeof s==="string"&&s.length<=200&&!/[<>`]|javascript:/i.test(s);
for(const t of ["film","show","game","book","manga"]){const R=n.BEST_MORE[t];if(!Array.isArray(R)||R.length>200)throw t+": bad spares";
 for(const r of R)if(!Array.isArray(r)||r.length!==5||!ok(r[0])||!ok(String(r[2]))||!ok(String(r[3]))||!/^\d{4}$/.test(String(r[1]))||!Number.isInteger(r[4]))throw t+": bad row "+JSON.stringify(r).slice(0,120)}
if(Object.keys(n.BEST_MORE).length!==5)throw "unexpected categories";' || { echo "GUARD FAIL: best.js content check"; exit 1; }
if echo " $files " | grep -q ' tl.js '; then
bad=$(git diff -U0 origin/main HEAD -- tl.js | grep '^[+-][^+-]' | grep -v '^[+-]const TL=\|^[+-]const TL_AT="[0-9-]*";$' || true)
[ -z "$bad" ] || { echo "GUARD FAIL: tl.js changed outside TL"; echo "$bad" | cut -c1-200; exit 1; }
OLDT=$(mktemp); git show origin/main:tl.js > "$OLDT"
OLDT="$OLDT" node -e '
const fs=require("fs");const L=f=>new Function(fs.readFileSync(f,"utf8")+";return {TL,WD_KIND,WD_ROOTS}")();
const o=L(process.env.OLDT),n=L("tl.js");
if(JSON.stringify(o.WD_KIND)!==JSON.stringify(n.WD_KIND)||o.WD_ROOTS!==n.WD_ROOTS)throw "class data changed";
const ok=s=>typeof s==="string"&&s.length>0&&s.length<=200&&!/[<>`]|javascript:/i.test(s),K=["film","show","game","manga","book"];
const ks=Object.keys(n.TL);if(ks.length>400)throw "too many franchises";
for(const f of Object.keys(o.TL))if(!n.TL[f])throw "franchise removed "+f;
for(const f of ks){const v=n.TL[f];if(!/^Q\d{1,12}$/.test(f)||!ok(v.n)||!ok(v.why)||!Number.isInteger(v.y)||v.y<1900||v.y>2100||!Array.isArray(v.l)||v.l.length<2||v.l.length>400)throw "bad franchise "+f;
 for(const r of v.l)if(!Array.isArray(r)||r.length!==4||!K.includes(r[0])||!ok(r[1])||!Number.isInteger(r[2])||r[2]<1900||r[2]>2100||!(r[3]===""||/^Q\d{1,12}$/.test(r[3])))throw f+": bad row "+JSON.stringify(r).slice(0,120);
 const old=o.TL[f];if(old){const keep=new Set(v.l.map(r=>r[0]+"|"+r[1]));const lost=old.l.filter(r=>!keep.has(r[0]+"|"+r[1]));if(lost.length)throw f+": titles removed "+JSON.stringify(lost).slice(0,120)}}' || { echo "GUARD FAIL: tl.js content check"; exit 1; }
fi
echo "GUARD OK: $files"
