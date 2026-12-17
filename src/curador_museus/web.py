"""Trilingual gallery page for ARA 1310 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1310 — Museum Curator</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 480px at 50% -12%,rgba(255,233,168,.20),transparent),radial-gradient(700px 500px at 108% 112%,rgba(217,164,65,.14),transparent),#100d08;color:#fff7e6}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,247,224,.07);border:1px solid rgba(255,233,168,.22);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#f3e5c3;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fff3c4,#f7d774);color:#2b1f05}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;letter-spacing:-.02em}.sub{color:#d8c9a3;max-width:760px;line-height:1.55}
.card{background:rgba(255,247,224,.055);border:1px solid rgba(255,233,168,.16);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.wall{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(190px,100%),1fr));gap:18px;align-items:start;padding:26px 18px 18px;border-radius:20px;background:linear-gradient(180deg,rgba(255,233,168,.10),rgba(0,0,0,.25) 70%),repeating-linear-gradient(90deg,transparent 0 118px,rgba(255,233,168,.05) 118px 120px);border:1px solid rgba(255,233,168,.14)}
.frame{cursor:pointer;background:linear-gradient(145deg,#f7ead0,#c9a961 45%,#8a6d2f);padding:10px;border-radius:6px;box-shadow:0 18px 34px rgba(0,0,0,.55);border:2px solid transparent}
.frame.sel{border-color:#fff3c4;box-shadow:0 0 0 3px rgba(255,243,196,.45),0 18px 34px rgba(0,0,0,.55)}
.canvas{min-height:118px;border-radius:3px;display:flex;align-items:flex-end;padding:12px;background:radial-gradient(120px 80px at 30% 20%,rgba(255,243,196,.85),transparent),linear-gradient(160deg,#3a2f1c,#171208);color:#fff7e0}
.canvas b{font-size:34px;line-height:1}
.plaque{margin-top:10px;background:#fff7e0;color:#2b1f05;border-radius:4px;padding:9px 11px}
.plaque strong{display:block;font-size:14px}.plaque span{font-size:12px;color:#6b5726}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr));gap:14px}
.kpi{background:rgba(255,247,224,.06);border:1px solid rgba(255,233,168,.14);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block}.kpi span{color:#d8c9a3;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:12px 15px;border-radius:15px;background:rgba(255,247,224,.06);margin-top:9px}
.context{font-size:17px;line-height:1.65;color:#fff3c4}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,233,168,.25);background:#0c0a06;color:#fff7e6;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#fff3c4,#f7d774);color:#2b1f05;cursor:pointer;margin-top:12px}
.note{color:#cbbd97;font-size:14px;line-height:1.55;margin-top:14px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1310</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card"><h2 data-i18n="gallery"></h2><div class="wall" id="wall"></div>
<p class="note" data-i18n="galleryhint"></p><p class="context" id="context"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="selected"></span><b id="k-sel">–</b></div>
<div class="kpi"><span data-i18n="themes"></span><b id="k-themes">–</b></div>
<div class="kpi"><span data-i18n="periods"></span><b id="k-periods">–</b></div>
<div class="kpi"><span data-i18n="avgscore"></span><b id="k-avg">–</b></div>
<div class="kpi"><span data-i18n="excluded"></span><b id="k-exc">–</b></div></div>
<h2 data-i18n="reserve"></h2><div id="reserve"></div>
<h2 data-i18n="excludedtitle"></h2><div id="excluded"></div></section>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="curate"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Museum Curator",subtitle:"Hang the exhibition on an ivory-neon gallery wall: greedy selection by score with theme and period diversity bonuses, conservation exclusions with reasons, and a context text for every piece — private and offline.",gallery:"Gallery wall",galleryhint:"Click a frame to read the curatorial context of that piece.",indicators:"Exhibition indicators",selected:"Selected / slots",themes:"Theme coverage",periods:"Period coverage",avgscore:"Average score",excluded:"Excluded",reserve:"Reserve bench",excludedtitle:"Excluded for conservation",try:"Curate your collection",tryhint:"Paste JSON like the example ({\\"slots\\":5,\\"objects\\":[...]}) and curate locally.",curate:"Curate",limits:"Honest limits: a transparent scoring aid over data you provide. It does not replace curators, conservators, provenance research or museum policy.",score:"score",bonus:"diversity bonus",loanable:"loanable",inhouse:"in-house",none:"None.",ok:"Exhibition updated.",err:"Invalid JSON or collection."},
pt:{title:"Curador de Museus",subtitle:"Pendure a exposição numa parede de galeria marfim neon: seleção gulosa por score com bônus de diversidade de tema e período, exclusões por conservação com motivo e texto de contexto para cada peça — privado e offline.",gallery:"Parede da galeria",galleryhint:"Clique numa moldura para ler o contexto curatorial da peça.",indicators:"Indicadores da exposição",selected:"Selecionadas / vagas",themes:"Cobertura de temas",periods:"Cobertura de períodos",avgscore:"Score médio",excluded:"Excluídas",reserve:"Banco de reservas",excludedtitle:"Excluídas por conservação",try:"Faça a curadoria do acervo",tryhint:"Cole JSON como o exemplo ({\\"slots\\":5,\\"objects\\":[...]}) e faça a curadoria localmente.",curate:"Fazer curadoria",limits:"Limites honestos: ajuda transparente de pontuação sobre dados que você fornece. Não substitui curadores, conservadores, pesquisa de proveniência nem políticas de museu.",score:"score",bonus:"bônus de diversidade",loanable:"emprestável",inhouse:"na casa",none:"Nenhuma.",ok:"Exposição atualizada.",err:"JSON ou acervo inválido."},
es:{title:"Curador de Museos",subtitle:"Cuelga la exposición en una pared de galería marfil neón: selección voraz por puntuación con bonos de diversidad de tema y período, exclusiones por conservación con motivo y texto de contexto para cada pieza — privado y sin conexión.",gallery:"Pared de la galería",galleryhint:"Haz clic en un marco para leer el contexto curatorial de la pieza.",indicators:"Indicadores de la exposición",selected:"Seleccionadas / plazas",themes:"Cobertura de temas",periods:"Cobertura de períodos",avgscore:"Puntuación media",excluded:"Excluidas",reserve:"Banco de reservas",excludedtitle:"Excluidas por conservación",try:"Haz la curaduría de la colección",tryhint:"Pega JSON como el ejemplo ({\\"slots\\":5,\\"objects\\":[...]}) y haz la curaduría localmente.",curate:"Hacer curaduría",limits:"Límites honestos: ayuda transparente de puntuación sobre datos que aportas. No sustituye a curadores, conservadores, investigación de procedencia ni políticas de museo.",score:"puntuación",bonus:"bono de diversidad",loanable:"prestable",inhouse:"en casa",none:"Ninguna.",ok:"Exposición actualizada.",err:"JSON o colección no válidos."}};
let lang=localStorage.getItem("ara1310-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-sel").textContent=d.selected.length+"/"+d.slots;
 document.getElementById("k-themes").textContent=d.theme_coverage.pct+"%";
 document.getElementById("k-periods").textContent=d.period_coverage.pct+"%";
 document.getElementById("k-avg").textContent=d.avg_score;
 document.getElementById("k-exc").textContent=d.excluded.length;
 document.getElementById("wall").innerHTML=d.selected.map((o,i)=>
  '<div class="frame'+(i===sel?" sel":"")+'" data-i="'+i+'"><div class="canvas" style="filter:hue-rotate('+(i*28)+'deg)"><b>'+o.score+'</b></div>'+
  '<div class="plaque"><strong>'+esc(o.title)+'</strong><span>'+esc(o.theme)+' · '+esc(o.period)+'<br>'+t.score+' '+o.score+' · '+t.bonus+' +'+o.diversity_bonus+' · '+(o.loanable?t.loanable:t.inhouse)+'</span></div></div>').join("");
 const cur=d.selected[sel];
 document.getElementById("context").textContent=cur?cur.context[lang]:"";
 document.getElementById("reserve").innerHTML=d.reserve.length?d.reserve.map(o=>'<div class="row"><strong>'+esc(o.title)+'</strong><span>'+esc(o.theme)+' · '+esc(o.period)+' · '+t.score+' '+o.score+'</span></div>').join(""):'<p class="note">'+t.none+'</p>';
 document.getElementById("excluded").innerHTML=d.excluded.length?d.excluded.map(o=>'<div class="row"><strong>'+esc(o.title)+'</strong><span>'+esc(o.reason_text[lang])+'</span></div>').join(""):'<p class="note">'+t.none+'</p>';
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1310-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/curate",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({slots:2,objects:[{title:"Portrait of the Archivist",period:"19th century",theme:"portrait",condition:88,rarity:92,loanable:true},{title:"Fragile Silk Banner",period:"early 20th century",theme:"textile",condition:28,rarity:99,loanable:false}]},null,2);
apply();
</script></body></html>
"""
