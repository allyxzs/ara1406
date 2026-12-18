"""Trilingual page (EN default, PT, ES)."""
PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1406 — Telescope Logbook</title>
<style>
:root{--acc:#f59e0b}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 10% -10%,#f59e0b33,transparent),radial-gradient(800px 520px at 110% 110%,#f59e0b22,transparent),#070b14;color:#eef4ff}
.wrap{max-width:1160px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#dbeafe;font-weight:700;cursor:pointer}
.pill button.on{background:var(--acc);color:#0b1020}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#b9c7de;max-width:760px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.hero{border-radius:14px 28px 28px 14px;border-left:10px solid var(--acc);background-image:repeating-linear-gradient(transparent,transparent 31px,rgba(255,255,255,.07) 32px)}.grid{display:grid;grid-template-columns:1.5fr minmax(280px,1fr);gap:16px}@media(max-width:760px){.grid{grid-template-columns:1fr}}
.big{font-size:clamp(44px,8vw,76px);font-weight:900;color:var(--acc);line-height:1}
.row{display:flex;flex-wrap:wrap;gap:8px 14px;justify-content:space-between;align-items:center;padding:13px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px}
.bar{height:10px;border-radius:99px;background:rgba(255,255,255,.15);margin-top:8px;overflow:hidden;flex:1 1 140px}
.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--acc),#fff)}
label{display:block;margin-top:12px;color:#c9d6ee;font-size:14px}
input,select,textarea{width:100%;margin-top:6px;border-radius:14px;border:1px solid rgba(255,255,255,.22);background:#0b1220;color:#eef4ff;padding:11px 13px;font-size:16px}
textarea{min-height:150px;font-family:monospace;font-size:13px}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:var(--acc);color:#0b1020;cursor:pointer;margin-top:16px}
.note{color:#9fb2cf;font-size:14px;line-height:1.55;margin-top:16px}
.chip{border:1px solid var(--acc);color:var(--acc);border-radius:999px;padding:3px 12px;font-size:13px;font-weight:700}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1406</strong><span class="chip" data-i18n="badge"></span></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card hero"><svg viewBox="0 0 700 150" style="width:100%;max-width:700px" aria-hidden="true"><g stroke="#f59e0b" stroke-width="2" opacity=".75"><line x1="30" y1="35" x2="470" y2="35"/><line x1="30" y1="70" x2="540" y2="70"/><line x1="30" y1="105" x2="420" y2="105"/><line x1="30" y1="140" x2="500" y2="140"/></g><circle cx="610" cy="75" r="46" fill="none" stroke="#f59e0b" stroke-width="5"/><polyline points="580,95 605,60 630,80 648,55" fill="none" stroke="#fff" stroke-width="2.5"/><g fill="#fff"><circle cx="580" cy="95" r="4"/><circle cx="605" cy="60" r="4"/><circle cx="630" cy="80" r="4"/><circle cx="648" cy="55" r="4"/></g></svg><div class="big" id="heroValue">–</div><p class="note" data-i18n="heroLabel"></p></section>
<div class="grid">
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p><textarea id="input" aria-label="JSON"></textarea>
<button class="btn" id="run" data-i18n="run"></button><p id="msg" class="note"></p></section>
<section class="card"><h2 data-i18n="results"></h2><div id="rows"></div></section>
</div>
<p class="note" data-i18n="limits"></p></div>
<script id="i18n-data" type="application/json">{"en": {"badge": "brass logbook", "title": "Telescope Logbook", "subtitle": "A brass-bound observing desk: log each session's seeing, transparency, target and sketch notes, and the logbook totals your hours and ranks your targets. Local and private.", "heroLabel": "total hours under the stars in this log", "try": "Log your sessions", "tryhint": "Paste JSON like the example ({\"sessions\":[...]}) with seeing/transparency 1–5; everything stays on this machine.", "run": "Update the logbook", "results": "Targets ranked by sessions", "limits": "Honest limits: seeing and transparency are your own 1–5 estimates — the logbook organizes and totals them, it does not measure the sky. Notes never leave this computer.", "ok": "Logbook updated.", "err": "Invalid JSON or session values.", "m_sessions": "sessions", "m_avgSeeing": "avg seeing", "m_bestQuality": "best quality /100"}, "pt": {"badge": "diário de latão", "title": "Diário do Telescópio", "subtitle": "Uma escrivaninha de observação com latão: registre seeing, transparência, alvo e notas de desenho de cada sessão, e o diário soma suas horas e classifica seus alvos. Local e privado.", "heroLabel": "horas totais sob as estrelas neste diário", "try": "Registre suas sessões", "tryhint": "Cole JSON como o exemplo ({\"sessions\":[...]}) com seeing/transparência 1–5; tudo fica nesta máquina.", "run": "Atualizar o diário", "results": "Alvos classificados por sessões", "limits": "Limites honestos: seeing e transparência são suas estimativas de 1–5 — o diário organiza e soma, não mede o céu. As notas nunca saem deste computador.", "ok": "Diário atualizado.", "err": "JSON ou valores de sessão inválidos.", "m_sessions": "sessões", "m_avgSeeing": "seeing médio", "m_bestQuality": "melhor qualidade /100"}, "es": {"badge": "diario de latón", "title": "Diario del Telescopio", "subtitle": "Un escritorio de observación con latón: registra seeing, transparencia, objetivo y notas de dibujo de cada sesión, y el diario suma tus horas y clasifica tus objetivos. Local y privado.", "heroLabel": "horas totales bajo las estrellas en este diario", "try": "Registra tus sesiones", "tryhint": "Pega JSON como el ejemplo ({\"sessions\":[...]}) con seeing/transparencia 1–5; todo queda en esta máquina.", "run": "Actualizar el diario", "results": "Objetivos clasificados por sesiones", "limits": "Límites honestos: seeing y transparencia son tus estimaciones de 1–5; el diario organiza y suma, no mide el cielo. Las notas nunca salen de esta computadora.", "ok": "Diario actualizado.", "err": "JSON o valores de sesión no válidos.", "m_sessions": "sesiones", "m_avgSeeing": "seeing medio", "m_bestQuality": "mejor calidad /100"}}</script>
<script>
const I18N=JSON.parse(document.getElementById("i18n-data").textContent);
const FIELDS=[];
let lang=localStorage.getItem("ara1406-lang") || "en"; if(!I18N[lang])lang="en";
let data=null;
function fmt(v){return typeof v==="number"?(Math.round(v*100)/100).toString():String(v);}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]||e.dataset.i18n);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const t=I18N[lang];
 document.getElementById("heroValue").textContent=fmt(data["totalHours"]);
 const items=data["targets"]||[];
 document.getElementById("rows").innerHTML=items.map(it=>{
   const meta=["sessions", "avgSeeing", "bestQuality"].map(k=>'<span>'+(t["m_"+k]||k)+': <strong>'+(t[it[k]]||fmt(it[k]))+'</strong></span>').join("");
   const bar=it["avgSeeingPct"]!==undefined?'<div class="bar"><i style="width:'+Math.max(0,Math.min(100,it["avgSeeingPct"]))+'%"></i></div>':"";
   return '<div class="row"><strong>'+it["target"]+'</strong>'+meta+bar+'</div>';}).join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1406-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{
 let payload;
 const ta=document.getElementById("input");
 if(ta){payload=JSON.parse(ta.value);}
 else{payload={};FIELDS.forEach(f=>{const el=document.getElementById("in_"+f.key);
   payload[f.key]=f.type==="number"?parseFloat(el.value):el.value;});}
 const r=await fetch("/api/log",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
 if(!r.ok)throw 0; data=await r.json(); render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({"sessions": [{"date": "2026-12-02", "target": "Orion Nebula (M42)", "seeing": 4, "transparency": 5, "durationMin": 95, "magnification": 90, "notes": "Trapezium split cleanly; sketch of the wings."}, {"date": "2026-12-05", "target": "Jupiter", "seeing": 3, "transparency": 4, "durationMin": 60, "magnification": 180, "notes": "Two belts, Io shadow transit near the limb."}, {"date": "2026-12-07", "target": "Orion Nebula (M42)", "seeing": 5, "transparency": 5, "durationMin": 120, "magnification": 120, "notes": "Best night of the season; green tint visible."}, {"date": "2026-12-09", "target": "47 Tucanae", "seeing": 4, "transparency": 4, "durationMin": 70, "magnification": 110, "notes": "Core resolved to the center."}, {"date": "2026-12-12", "target": "Saturn", "seeing": 2, "transparency": 3, "durationMin": 40, "magnification": 160, "notes": "Boiling image; Cassini division glimpsed twice."}, {"date": "2026-12-15", "target": "Eta Carinae Nebula", "seeing": 4, "transparency": 5, "durationMin": 105, "magnification": 60, "notes": "Keyhole dark lane obvious; wide sketch."}]},null,2);
apply();
</script></body></html>
'''
