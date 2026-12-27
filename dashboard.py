import json
from pathlib import Path
data=json.loads(Path('live.json').read_text())
assert data['pack'].startswith('relay-') and data['sdk']['rank']>0
data['old']=Path('baseline.mts').read_text()
page="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>RelayIQ | Contract review</title>
<style>
*{box-sizing:border-box}body{margin:auto;padding:24px 4%;max-width:1400px;background:#11131b;color:#f5f4fb;font:17px/1.45 system-ui}
header,nav,.row{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px}
header{border-bottom:1px solid #414455;padding-bottom:17px;font-size:24px}small{font:600 14px monospace;letter-spacing:.5px;color:#b6b8cf}
h1{font-size:clamp(30px,3.8vw,52px);line-height:1.08;letter-spacing:-1.4px;margin:28px 0 12px}
h2{font-size:23px;margin:10px 0}p{margin:8px 0 16px;color:#ced2df}button{background:#252838;border:1px solid #55596f;color:white;font:inherit;padding:10px 16px;cursor:pointer;border-radius:9px}
button:hover{border-color:#a49aff}button[aria-pressed=true]{background:#c7befd;color:#201842}nav{margin:20px 0}
main{display:grid;grid-template-columns:1fr 1fr;gap:16px}article{background:#1c202d;border-radius:14px;padding:19px 22px;min-width:0}
pre{background:#0e1017;color:#cfddff;border-radius:10px;font:16px/1.6 monospace;padding:16px;white-space:pre-wrap;overflow-wrap:anywhere;min-height:165px}
.good,strong{color:#7ae3c5}.bad{color:#ffad9e}#checks{margin:18px 0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
#checks div{background:#232736;padding:12px 16px;border-radius:10px}footer{color:#acb3c9;font-size:15px}summary{cursor:pointer;color:#c7befd}
@media(max-width:700px){main,#checks{grid-template-columns:1fr}pre{font-size:14px}button{font-size:14px;padding:8px}article{padding:15px}}
</style>
<header><b>⇄ RelayIQ</b><small id="pack"></small></header>
<h1>One decision, two coding agents</h1>
<p>A Python agent writes the API contract to Meko. A TypeScript agent retrieves it before generating the client.</p>
<nav><div><button id="base">Before handoff</button> <button id="sync">After handoff</button></div>
<div><button id="one">First page</button> <button id="two">Final page</button></div>
<button id="view">Show source code</button></nav>
<main><article><small>01 / PYTHON API</small><h2 id="left"></h2><pre id="server"></pre><div id="api"></div></article>
<article><small>02 / TYPESCRIPT SDK</small><h2 id="right"></h2><pre id="client"></pre><div id="sdk"></div></article></main>
<div id="checks"></div><div class="row"><b id="score"></b><small>2 RESPONSES × 3 FIELDS</small></div>
<footer><p id="reason"></p><details><summary>Inspect the review agent’s Meko lookups</summary><p id="proof"></p></details></footer>
<script type="application/json" id="report">REPORT</script><script>
const el=id=>document.getElementById(id),d=JSON.parse(el('report').textContent);
let shared=false,page=0,code=false;
el('pack').textContent='LIVE MEKO RUN  /  '+d.pack;
function draw(){
 for(const [id,on] of Object.entries({base:!shared,sync:shared,one:!page,two:!!page})) el(id).setAttribute('aria-pressed',on);
 const result=shared?d.after:d.before,keys=shared?d.sdk.keys:d.baseline.keys;
 el('view').textContent=code?'Show responses':'Show source code';
 el('left').textContent=code?'Generated page function':'Wire response';
 el('right').textContent=code?'Generated client':'Decoded result';
 el('server').textContent=code?d.server:JSON.stringify(d.wire[page],null,2);
 el('client').textContent=code?(shared?d.client:d.old):JSON.stringify(result[page],null,2);
 el('api').textContent='Standards rank '+d.api.rules_rank+' · Wrote ADR-17';
 el('sdk').textContent=shared?'Read ADR-17 at rank '+d.sdk.rank+' · Saved SDK receipt':'Independent field defaults · No shared decision';
 el('checks').replaceChildren();
 keys.forEach((k,i)=>{const box=document.createElement('div');const ok=!d.failures[+shared].includes('page '+(page+1)+' / '+['items','next','trace'][i]);box.className=ok?'good':'bad';box.textContent=(ok?'✓ ':'× ')+k+' → '+['items','next','trace'][i];el('checks').append(box)});
 el('score').textContent=d.failures[+shared].length+' of 6 contract checks failed';
 el('reason').textContent=!shared?'The default SDK reads three absent keys. JavaScript drops undefined values when it serializes the result.':page?'A null cursor explicitly ends pagination. The review rejects a missing field even on an empty page.':'The SDK reads the field names chosen by the API agent and preserves the request identifier.';
 el('proof').textContent='Review retrieved ADR-17 at rank '+d.review_ranks[0]+' and the SDK receipt at rank '+d.review_ranks[1]+'. The reviewer compared both schemas and executed both responses. Recorded results only.'
}
for(const [id,fn] of Object.entries({base:()=>shared=false,sync:()=>shared=true,one:()=>page=0,two:()=>page=1,view:()=>code=!code}))el(id).onclick=()=>{fn();draw()};draw()
</script></html>"""
Path('RelayIQ.html').write_text(page.replace('>REPORT<','>'+json.dumps(data).replace('<',r'\u003c')+'<'))
