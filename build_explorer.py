"""Build phase2_explorer.html: a self-contained interactive explorer for the Phase II results.

Usage:  python build_explorer.py
Input:  phase2_figures/explorer_data.json  (written by Section 10 of phase2-ai-group.ipynb)
Output: phase2_explorer.html  (works offline: data and Plotly are embedded)
"""
import json
from pathlib import Path
from plotly.offline import get_plotlyjs

data = json.loads(Path("phase2_figures/explorer_data.json").read_text())

HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Missed Diabetics Explorer</title>
<style>
:root{--ink:#333F48;--muted:#6B7580;--line:#E6E9EE;--bg:#FFFFFF;--card:#F5F7FA;--tn:#C9D2E3;--tp:#9EB8B0;--fp:#6E7FA3;--fn:#E98A7E;--fnd:#B5483B}
*{box-sizing:border-box}body{margin:0;font-family:Calibri,"Segoe UI",Arial,sans-serif;color:var(--ink);background:var(--bg)}
header{padding:16px 22px 8px;display:flex;gap:16px;align-items:flex-end;flex-wrap:wrap}
h1{font-size:22px;margin:0;font-weight:600}.sub{color:var(--muted);font-size:14px;margin-top:3px}
button{font:inherit;border:1px solid var(--line);background:#fff;border-radius:8px;padding:6px 12px;cursor:pointer;color:var(--ink)}
button:hover{background:var(--card)}#help{margin-left:auto}
.bar{display:flex;gap:10px;flex-wrap:wrap;padding:6px 22px 10px;align-items:center}
.chip{display:flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:999px;padding:4px 10px;font-size:13px;cursor:pointer;user-select:none}
.chip input{margin:0}.dot{width:10px;height:10px;border-radius:50%}
.kpis{display:flex;gap:10px;flex-wrap:wrap;padding:0 22px 8px}
.kpi{background:var(--card);border-radius:10px;padding:8px 14px;min-width:110px}.kpi b{font-size:22px;display:block}.kpi span{font-size:12px;color:var(--muted)}
main{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:14px;padding:0 22px 22px}
.panel{border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:#fff}
.panel h2{font-size:15px;margin:2px 0 2px}.panel p.q{font-size:12.5px;color:var(--muted);margin:0 0 4px}
#side{display:grid;gap:14px}
#card .empty{color:var(--muted);font-size:14px;padding:30px 6px;text-align:center}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
table{border-collapse:collapse;width:100%;font-size:12.5px}td{padding:2px 4px;border-bottom:1px solid var(--line)}td.v{text-align:right;font-weight:600}
.tag{display:inline-block;border-radius:6px;padding:1px 8px;font-size:12px;color:#fff}
#modal{position:fixed;inset:0;background:rgba(30,40,50,.45);display:none;align-items:center;justify-content:center;z-index:10}
#modal .box{background:#fff;border-radius:14px;max-width:640px;width:92%;padding:18px 22px;max-height:85vh;overflow:auto}
#modal li{margin-bottom:8px;font-size:14px;line-height:1.35}
@media(max-width:900px){main{grid-template-columns:1fr}}
</style></head><body>
<header><div><h1>Missed Diabetics Explorer</h1>
<div class="sub">Logistic Regression on Pima Indians Diabetes · 768 patients, out-of-sample (5-fold) · AI Club, Phase II</div></div>
<button id="help">? How to read this</button></header>
<div class="bar" id="filters"></div>
<div class="kpis" id="kpis"></div>
<main>
 <section class="panel"><h2>1 · Why is each patient on their side of the boundary?</h2>
  <p class="q">x = glucose contribution, y = all other features (SHAP, log-odds). Line = decision boundary. Click a patient for details, or drag a box / lasso to select a group; the selection is highlighted in the other chart.</p>
  <div id="decomp" style="height:540px"></div></section>
 <div id="side">
  <section class="panel"><h2>2 · Model problem or data problem?</h2>
   <p class="q">x = share of diabetic patients among the 15 nearest training neighbours (KNN), y = model probability.</p>
   <div id="knn" style="height:300px"></div></section>
  <section class="panel" id="card"><h2>3 · Patient</h2><div class="empty">Click a patient in chart 1 or 2.</div></section>
 </div>
</main>
<div id="modal"><div class="box"><h2 style="margin-top:0">How to read this explorer</h2><ol>
<li><b>Colours</b> are outcome groups of the Logistic Regression: <span class="tag" style="background:var(--tp)">TP</span> detected diabetic,
<span class="tag" style="background:var(--fn)">FN</span> missed diabetic, <span class="tag" style="background:var(--fp)">FP</span> false alarm,
<span class="tag" style="background:#9aa6bd">TN</span> correctly healthy. Missed diabetics are split into <b>Type A</b> (circles: glucose pushes towards diabetic, other features pull back) and <b>Type B</b> (triangles: normal glucose).</li>
<li><b>Chart 1</b> splits every decision into two parts that add up: glucose (x) and everything else (y). The model says "diabetic" above the diagonal line. The further a point is from the line, the more certain the model is.</li>
<li><b>Chart 2</b> asks whether a patient is hard for <i>this model</i> or for <i>any model</i>: if most of a missed diabetic's nearest neighbours are healthy (left of the dashed line), the data itself makes them look healthy.</li>
<li><b>Patient card</b>: raw values, each feature's contribution (coral = towards diabetic, slate = towards healthy), the predictions of three model variants, and for missed diabetics the glucose increase that would flip the decision.</li>
<li><b>Try this</b>: hide TP / TN / FP with the filters and drag a box around the Type B triangles. Chart 2 shows that almost all of them sit in healthy neighbourhoods.</li>
<li>All numbers are out-of-sample: each patient is explained by a model that never saw them during training.</li></ol>
<button onclick="document.getElementById('modal').style.display='none'">Got it</button></div></div>
<script>__PLOTLY__</script>
<script>
const DATA = __DATA__;
const P = DATA.patients, FEAT = DATA.features, THR = DATA.threshold;
const GROUPS = [
 {key:"TN", label:"TN · correctly healthy", color:"#C9D2E3", sym:"circle", size:5, f:p=>p.group==="TN"},
 {key:"TP", label:"TP · detected diabetic", color:"#9EB8B0", sym:"circle", size:7, f:p=>p.group==="TP"},
 {key:"FP", label:"FP · false alarm", color:"#6E7FA3", sym:"circle", size:7, f:p=>p.group==="FP"},
 {key:"A", label:"FN type A · glucose says yes", color:"#E98A7E", sym:"circle", size:9, f:p=>p.fn_type==="A"},
 {key:"B", label:"FN type B · glucose says no", color:"#E98A7E", sym:"triangle-up", size:10, f:p=>p.fn_type==="B"}];
const visible = Object.fromEntries(GROUPS.map(g=>[g.key,true]));
let selected = null;   // Set of ids or null
const byId = Object.fromEntries(P.map(p=>[p.id,p]));
const fmt = (v,d=2)=> (v===null||v===undefined||Number.isNaN(v))? "–" : Number(v).toFixed(d);

// filters
const fb = document.getElementById("filters");
GROUPS.forEach(g=>{ const l=document.createElement("label"); l.className="chip";
  l.innerHTML=`<input type="checkbox" checked><span class="dot" style="background:${g.color}"></span>${g.label}`;
  l.querySelector("input").onchange=e=>{visible[g.key]=e.target.checked; render();}; fb.appendChild(l); });
const clr=document.createElement("button"); clr.textContent="Clear selection"; clr.onclick=()=>{selected=null; render();}; fb.appendChild(clr);

function traces(xk, yk, hoverExtra){
  return GROUPS.map(g=>{ const pts=P.filter(g.f);
    const sel = selected? pts.map((p,i)=>selected.has(p.id)?i:-1).filter(i=>i>=0) : null;
    return {type:"scattergl", mode:"markers", name:g.label, x:pts.map(xk), y:pts.map(yk), customdata:pts.map(p=>p.id),
      visible: visible[g.key], selectedpoints: sel,
      marker:{color:g.color, symbol:g.sym, size:g.size, opacity:g.key==="TN"?0.55:0.9, line:{width:(g.key==="A"||g.key==="B")?1:0, color:"#B5483B"}},
      selected:{marker:{opacity:1}}, unselected:{marker:{opacity:0.08}},
      hovertemplate:"%{customdata}<extra></extra>",
      text: pts.map(p=>p.id),
      hovertext: pts.map(p=>`Patient ${p.id} · ${p.group}${p.fn_type?" type "+p.fn_type:""}<br>p(diabetic) = ${fmt(p.p_lr)}<br>Glucose ${p.Glucose} · BMI ${p.BMI} · Age ${p.Age}${hoverExtra?hoverExtra(p):""}`)}; })
    .map(t=>({...t, hovertemplate:"%{hovertext}<extra></extra>"}));
}
const layoutBase = {margin:{l:55,r:10,t:10,b:45}, showlegend:false, dragmode:"lasso", hovermode:"closest",
  font:{family:"Calibri, Segoe UI, Arial", color:"#333F48"}, plot_bgcolor:"#fff", paper_bgcolor:"#fff"};

function render(){
  const xs=[-2.8,3.6];
  const d1 = traces(p=>p.g_contrib, p=>p.rest_contrib, p=>`<br>KNN diabetic neighbours ${Math.round(p.knn*100)}%`);
  d1.push({type:"scatter", mode:"lines", x:xs, y:xs.map(x=>THR-x), line:{color:"#333F48", width:2}, hoverinfo:"skip"});
  Plotly.react("decomp", d1, {...layoutBase, xaxis:{title:{text:"Glucose contribution (SHAP, log-odds)"}, range:xs, zeroline:true, zerolinecolor:"#E6E9EE", gridcolor:"#F2F4F7"},
    yaxis:{title:{text:"All other features (SHAP, log-odds)"}, range:[-3,3], zeroline:true, zerolinecolor:"#E6E9EE", gridcolor:"#F2F4F7"},
    annotations:[{x:2.6,y:2.5,text:"predicted diabetic",showarrow:false,font:{color:"#B5483B"}},{x:-2.1,y:-2.6,text:"predicted healthy",showarrow:false,font:{color:"#56668A"}}]}, {displaylogo:false, responsive:true});
  const d2 = traces(p=>p.knn, p=>p.p_lr);
  d2.push({type:"scatter",mode:"lines",x:[0,1],y:[0.5,0.5],line:{color:"#333F48",width:1},hoverinfo:"skip"},
          {type:"scatter",mode:"lines",x:[0.5,0.5],y:[0,1],line:{color:"#333F48",width:1,dash:"dash"},hoverinfo:"skip"});
  Plotly.react("knn", d2, {...layoutBase, margin:{l:50,r:10,t:5,b:40}, xaxis:{title:{text:"KNN: diabetic share of neighbours"}, range:[-0.03,1.03], gridcolor:"#F2F4F7"},
    yaxis:{title:{text:"p(diabetic)"}, range:[-0.02,1.02], gridcolor:"#F2F4F7"}}, {displaylogo:false, responsive:true});
  kpis();
}
function kpis(){
  const pool = P.filter(p=>GROUPS.some(g=>visible[g.key]&&g.f(p))).filter(p=>!selected||selected.has(p.id));
  const c = k=>pool.filter(GROUPS.find(g=>g.key===k).f).length;
  const fn = pool.filter(p=>p.group==="FN"), amb = fn.filter(p=>p.knn<0.5).length;
  const items = [[pool.length, selected?"selected patients":"patients shown"],[c("TP"),"detected diabetics"],[c("A"),"missed · type A"],[c("B"),"missed · type B"],[c("FP"),"false alarms"],
                 [fn.length? Math.round(100*amb/fn.length)+"%":"–","of missed in healthy neighbourhoods"]];
  document.getElementById("kpis").innerHTML = items.map(([v,l])=>`<div class="kpi"><b>${v}</b><span>${l}</span></div>`).join("");
}
function shapBars(p){
  const vals = FEAT.map(f=>({f, v:p["shap_"+f], raw:p[f]})).sort((a,b)=>Math.abs(b.v)-Math.abs(a.v));
  const lim = Math.max(0.3, Math.abs(vals[0].v)) * 1.45;
  return {data:[{type:"bar", orientation:"h", y:vals.map(o=>o.f.replace("DiabetesPedigreeFunction","Pedigree")).reverse(), x:vals.map(o=>o.v).reverse(),
     marker:{color:vals.map(o=>o.v>0?"#E98A7E":"#6E7FA3").reverse()}, text:vals.map(o=>(o.v>0?"+":"")+o.v.toFixed(2)).reverse(), textposition:"outside", cliponaxis:false, hoverinfo:"skip"}],
   layout:{margin:{l:85,r:30,t:22,b:28}, height:220, title:{text:"Contribution to the decision (SHAP)", font:{size:13}, x:0.02}, xaxis:{zeroline:true, zerolinecolor:"#333F48", gridcolor:"#F2F4F7", range:[-lim, lim]},
     font:{family:"Calibri, Segoe UI, Arial", size:11, color:"#333F48"}, plot_bgcolor:"#fff", paper_bgcolor:"#fff"}};
}
function showPatient(id){
  const p = byId[id]; if(!p) return;
  const g = GROUPS.find(g=>g.f(p)); const card=document.getElementById("card");
  const probs=[["Logistic Regression",p.p_lr],["Neural network",p.p_nn],["Balanced LR",p.p_bal]];
  card.innerHTML = `<h2>3 · Patient ${p.id} <span class="tag" style="background:${g.key==="TN"?"#9aa6bd":g.color}">${g.label}</span></h2>
   <div class="grid2"><table>${FEAT.map(f=>`<tr><td>${f.replace("DiabetesPedigreeFunction","Pedigree")}</td><td class="v">${p[f]===0&&["Glucose","BloodPressure","SkinThickness","Insulin","BMI"].includes(f)?"missing":p[f]}</td></tr>`).join("")}</table>
   <div><table>${probs.map(([n,v])=>`<tr><td>${n}</td><td class="v" style="color:${v>=0.5?"#B5483B":"#56668A"}">${fmt(v)}</td></tr>`).join("")}
     <tr><td>KNN diabetic neighbours</td><td class="v">${Math.round(p.knn*100)}%</td></tr>
     ${p.group==="FN"?`<tr><td>Glucose increase to flip</td><td class="v">+${fmt(p.needed,0)} mg/dL</td></tr>`:""}</table>
     <p class="q" style="margin-top:6px">${p.group==="FN"? (p.knn<0.5? "Most similar training patients are healthy: the data itself makes this patient look healthy." : "Most similar training patients are diabetic: a more flexible model could catch this patient.") : ""}</p></div></div>
   <div id="shapbar"></div>`;
  const sb=shapBars(p); Plotly.newPlot("shapbar", sb.data, sb.layout, {displayModeBar:false, responsive:true});
}
function wire(id){
  const el=document.getElementById(id);
  el.on("plotly_click", ev=>{ if(ev.points[0].customdata!==undefined) showPatient(ev.points[0].customdata); });
  el.on("plotly_selected", ev=>{ if(!ev||!ev.points||!ev.points.length){return;} selected=new Set(ev.points.map(q=>q.customdata).filter(v=>v!==undefined)); render(); });
  el.on("plotly_deselect", ()=>{selected=null; render();});
}
document.getElementById("help").onclick=()=>document.getElementById("modal").style.display="flex";
render(); wire("decomp"); wire("knn");
window.showPatient = showPatient;
</script></body></html>"""

html = HTML.replace("__PLOTLY__", get_plotlyjs()).replace("__DATA__", json.dumps(data))
Path("phase2_explorer.html").write_text(html, encoding="utf-8")
print("wrote phase2_explorer.html", round(len(html) / 1e6, 1), "MB")
