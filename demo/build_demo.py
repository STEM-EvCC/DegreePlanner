#!/usr/bin/env python3
"""Build demo/index.html from the live index.html.

The demo is the same planner pointed at demo/data.json (sciences, health
sciences, Advanced Manufacturing and Aviation), with the few spots that assume
Engineering/CS/IT made general. Run this again after changing the live
index.html so the demo picks up the change:

    python3 demo/build_demo.py

Each replacement must match exactly once, so a change to the live page that
breaks one stops the build with a message instead of producing a bad demo.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "index.html").read_text(encoding="utf-8")
EXPLORE = (ROOT / "demo" / "explore.js").read_text(encoding="utf-8").strip()

R = []  # (old, new, why)

# Course prefixes drawn in the "Health" lane of the map.
HEALTH_PREFIXES = ["NURS", "HLTH", "HCM", "MC", "HP", "EMS"]
# Course prefixes drawn in the "Aviation Maintenance" lane (AVIO gets its own "Avionics" lane).
AVIATION_PREFIXES = ["AMT", "AMT&"]


def rep(old, new, why):
    R.append((old, new, why))


# ---- page identity -------------------------------------------------------
rep('<meta name="description" content="EvCC engineering, computer science and IT courses, prerequisites and transfer requirements.">',
    '<meta name="description" content="Demo: EvCC science, health sciences, advanced manufacturing and aviation courses, prerequisites and transfer requirements.">',
    "description")
rep("<title>EvCC Degree Planner</title>", "<title>Degree Planner Demo</title>", "title")
rep('<h1>Degree Planner <span class="proto">Prototype</span></h1>',
    '<h1>Degree Planner <span class="proto">Demo</span></h1>', "badge")
rep('<div class="sub">Everett Community College · Engineering, Computer Science &amp; IT courses, prerequisites and transfer requirements</div>',
    '<div class="sub">Everett Community College · Sciences, Health Sciences, Advanced Manufacturing &amp; Aviation courses, prerequisites and transfer requirements</div>',
    "subtitle")
rep('<section class="trip" id="trip" aria-label="Your goal"></section>',
    '<div class="demobar" role="note"><b>Demo for review.</b> This page is separate from the live Degree Planner (Engineering, Computer Science and IT) and uses its own data. Facts here are still being checked, so don\'t use it for advising yet. <a href="../">Open the live planner</a></div>\n  <section class="trip" id="trip" aria-label="Your goal"></section>',
    "demo banner")
rep(".toast{position:fixed;",
    ".demobar{margin:2px 0 12px;padding:10px 14px;border:1px dashed var(--warn);border-radius:var(--r);background:color-mix(in srgb,var(--warn) 9%,var(--surface));font-size:.88rem;color:var(--ink-2)}.demobar b{color:var(--ink)}\n.toast{position:fixed;",
    "demo banner style")

# ---- separate saved state from the live planner (same github.io origin) ---
rep('localStorage.getItem("evccpath:"+k)', 'localStorage.getItem("evccdemo:"+k)', "storage read")
rep('localStorage.setItem("evccpath:"+k', 'localStorage.setItem("evccdemo:"+k', "storage write")

# ---- lanes: add earth science and health ---------------------------------
for theme in ("--l-it:#B23A6E; --l-mfg:#3E6A8A;",):
    rep(theme, theme + " --l-geo:#8A5A2B; --l-hlth:#C0396B; --l-amt:#6F4BB5; --l-avio:#1F7A73;", "light lane colors")
src_dark = "--l-it:#E57FA8; --l-mfg:#86B0CF;"
# two identical dark blocks: handled after the loop below
rep('{id:"bio",label:"Biology",v:"--l-bio"},{id:"engr",label:"Engineering",v:"--l-engr"},{id:"cs",label:"Comp Sci",v:"--l-cs"},{id:"it",label:"Info Tech",v:"--l-it"},{id:"mfg",label:"Advanced Manufacturing",v:"--l-mfg"},',
    '{id:"bio",label:"Biology",v:"--l-bio"},{id:"geo",label:"Earth Science",v:"--l-geo"},{id:"hlth",label:"Health",v:"--l-hlth"},{id:"engr",label:"Engineering",v:"--l-engr"},{id:"cs",label:"Comp Sci",v:"--l-cs"},{id:"it",label:"Info Tech",v:"--l-it"},{id:"mfg",label:"Advanced Manufacturing",v:"--l-mfg"},{id:"amt",label:"Aviation Maintenance",v:"--l-amt"},{id:"avio",label:"Avionics",v:"--l-avio"},',
    "lanes")
rep('const laneOf=c=>{const p=c.split(" ")[0];',
    'const HLTH=new Set(__HEALTH_PREFIXES__); const GEO=new Set(["GEOL","GEOL&","OCEA","OCEA&","ATM","ENVS","ENVS&","GEOG"]); const AMTP=new Set(__AVIATION_PREFIXES__);\nconst laneOf=c=>{const p=c.split(" ")[0]; if(p==="AVIO")return"avio"; if(AMTP.has(p))return"amt"; if(HLTH.has(p)||HLTH.has(c.replace(/\\s\\d.*$/,"")))return"hlth"; if(GEO.has(p))return"geo"; if(p.startsWith("ASTR"))return"phys"; if(p.startsWith("NUTR"))return"bio";',
    "laneOf")

# ---- areas ------------------------------------------------------------------
rep('if(!a.size)a.add("engineering"); return a }',
    'if(!a.size)a.add(D.programs[0].area); return a }', "default area")
rep("const menuOk=c=>/^(IT|CS|CL|STEM|WELD|MFG|ENG T|CT|MECH)\\b/.test(c);",
    "const menuOk=c=>/^(IT|CS|CL|STEM|WELD|MFG|ENG T|CT|MECH)\\b/.test(c)||laneOf(c)===\"hlth\";", "menuOk")
rep('const t=D.programs.filter(p=>p.majors.includes(m)); return t.length?t:D.programs.filter(p=>p.id==="general") }',
    'const t=D.programs.filter(p=>p.majors.includes(m)); return t.length?t:[FALLBACK_PROG(m)] }\nfunction FALLBACK_PROG(m){ return D.programs.find(p=>p.kind==="transfer") }',
    "tracksFor fallback")
rep('if(n.length<=3)return n.slice(0,-1).join(", ")+" & "+n[n.length-1]+" Engineering";',
    'if(n.length<=3)return n.slice(0,-1).join(", ")+" & "+n[n.length-1];', "majPhrase")

# ---- goal sentence ----------------------------------------------------------
rep('const GL={"civil-mech":"Engineering · Civil & Mechanical MRP","comp-ee":"Engineering · Computer & Electrical MRP","bio-chem":"Engineering · Bioengineering & Chemical MRP","general":"Engineering · General AS-T","cs-dta":"Computer Science · CS DTA/MRP","it-aast":"Information Technology · IT AAS-T / ATA"};',
    'const AREAL={science:"Sciences",health:"Health Sciences",amtec:"Advanced Manufacturing",aviation:"Aviation"}; const GL={}; D.programs.forEach(p=>GL[p.id]=(AREAL[p.area]||p.area)+" · "+p.name+" "+p.credential);',
    "group labels")
rep('const groups=S.goal==="work"?[["IT career paths",majorsAll().filter(m=>CAREER(m).area==="it")],["Advanced Manufacturing career paths",majorsAll().filter(m=>CAREER(m).area==="amtec")]].filter(g=>g[1].length):',
    'const groups=S.goal==="work"?[["Health career paths",majorsAll().filter(m=>CAREER(m).area==="health")],["Advanced Manufacturing career paths",majorsAll().filter(m=>CAREER(m).area==="amtec")],["Aviation career paths",majorsAll().filter(m=>CAREER(m).area==="aviation")],["Other career paths",majorsAll().filter(m=>!["health","amtec","aviation"].includes(CAREER(m).area))]].filter(g=>g[1].length):',
    "work groups")
rep("Most engineering and computer science jobs need a BS, which means transferring. Choose \"transfer and study\" for those.",
    "Science careers, and nursing beyond the RN, usually need a four-year degree, which means transferring. Choose \"transfer and study\" for those.",
    "work note")
rep("Not sure yet? Compare Engineering, Computer Science and IT below, then pick a goal.",
    "Not sure yet? Compare the sciences, health programs, Advanced Manufacturing and Aviation below, then pick a goal.",
    "explore note")

# ---- labels that said BS ------------------------------------------------------
rep('degree:{s:"BS",l:"Counts toward BS"}', 'degree:{s:"DEG",l:"Counts toward the degree"}', "category label")
rep('<span class="stag c-degree">${esc(sl[0].abbr)}</span>Counts toward BS</span>',
    '<span class="stag c-degree">${esc(sl[0].abbr)}</span>Counts toward the degree</span>', "route legend label")
rep('${LANES.filter(l=>l.id!=="bio"||S.major==="bioengineering"||S.major==="chemical").map(',
    '${LANES.filter(l=>[...r.quarters.flatMap(q=>q.items.filter(i=>i.c).map(i=>i.c)),...doneList].some(c=>laneOf(c)===l.id)).map(',
    "route legend lanes")

# ---- explore page -------------------------------------------------------------
start = src.index("function renderExplore(){")
end = src.index("/* ---------- careers ---------- */")
rep(src[start:end], EXPLORE + "\n", "explore page")

# ---- spec note: only programs that have specialization lists ----------------------
rep('note:"EvCC\'s catalog doesn\'t list specialization courses for this school, so the site uses the school\'s own transfer requirements. Confirm your picks with an advisor."};',
    'note:Object.keys(p.spec.by||{}).length?"EvCC\'s catalog doesn\'t list specialization courses for this school, so the site uses the school\'s own transfer requirements. Confirm your picks with an advisor.":""};',
    "spec note")

# ---- careers ------------------------------------------------------------------
rep('<p class="rowt" style="margin-top:6px">Certificates stack into the ATA. Pick a step to see its courses on the map, route and checklist.</p>',
    '<p class="rowt" style="margin-top:6px">${car.area==="amtec"||car.area==="it"||car.area==="aviation"?"Certificates stack into the ATA. ":""}Pick a step to see its courses on the map, route and checklist.</p>',
    "stack note")

# ---- map: fixed columns and "take all of these first" boxes ---------------------------------
# layout_overrides.col pins a course to a map column (one column per AMTS quarter).
rep('const lvl={}, OV=D.layout_overrides||{}; const visit=(c,stack=new Set())=>{ if(lvl[c]!=null)return lvl[c]; if(stack.has(c))return 0;',
    'const lvl={}, OV=D.layout_overrides||{}; const visit=(c,stack=new Set())=>{ if(lvl[c]!=null)return lvl[c]; if(OV[c]&&OV[c].col!=null)return lvl[c]=OV[c].col; if(stack.has(c))return 0;',
    "layout: fixed columns")
# When many courses share the same long list of prerequisites (every 200-level AMT class needs all 11
# General classes), draw one dashed box around the shared prerequisites, one around the courses that
# need them, and one arrow between, instead of hundreds of arrows. The individual arrows stay in the
# SVG and appear when one of their courses is selected.
rep('Object.keys(pos).forEach(c=>preEdges(c).forEach(o=>{const a=pos[o.course],b=pos[c];if(!a||!b)return;',
    'const BUN=new Set(), GATES=[]; { const sig={}; Object.keys(pos).forEach(c=>{ const ps=[...new Set(preEdges(c).map(o=>o.course))].filter(x=>pos[x]); if(ps.length>=6){ const k=ps.sort().join("|"); (sig[k]=sig[k]||[]).push(c) } });\n'
    '    Object.entries(sig).forEach(([k,ts])=>{ if(ts.length<3)return; const ss=k.split("|"); ss.forEach(x=>ts.forEach(t=>BUN.add(x+">"+t))); GATES.push({ss,ts}) }) }\n'
    '  Object.keys(pos).forEach(c=>preEdges(c).forEach(o=>{const a=pos[o.course],b=pos[c];if(!a||!b)return;',
    "gates: find shared prerequisite lists")
rep('${redundant(o.course,c)?" red":""}', '${redundant(o.course,c)?" red":""}${BUN.has(o.course+">"+c)?" bun":""}', "gates: bundled edges")
rep('s+=`</g><g id="nodes">`;',
    'const gbox=cs=>{const xs=cs.map(c=>pos[c].x),ys=cs.map(c=>pos[c].y);return{x0:Math.min(...xs)-7,x1:Math.max(...xs)+NW+7,y0:Math.min(...ys)-7,y1:Math.max(...ys)+NH+7}};\n'
    '  GATES.forEach(g=>{ const a=gbox(g.ss),b=gbox(g.ts),ln=laneOf(g.ss[0]),ya=(a.y0+a.y1)/2,yb=(b.y0+b.y1)/2;\n'
    '    s+=`<g class="gate" style="--ec:${laneColor(ln)}"><title>Every course in the right-hand box needs all ${g.ss.length} courses in the left-hand box first.</title><rect x="${a.x0}" y="${a.y0}" width="${a.x1-a.x0}" height="${a.y1-a.y0}" rx="12"/><rect x="${b.x0}" y="${b.y0}" width="${b.x1-b.x0}" height="${b.y1-b.y0}" rx="12"/><path d="M${a.x1} ${ya} C${(a.x1+b.x0)/2} ${ya} ${(a.x1+b.x0)/2} ${yb} ${b.x0-2} ${yb}" marker-end="url(#arr-${ln})"/></g>` });\n'
    '  s+=`</g><g id="nodes">`;',
    "gates: draw boxes")
rep('.edge.red.direct{display:inline}',
    '.edge.red.direct{display:inline}\n.edge.bun{display:none}.edge.bun.direct{display:inline}\n.gate rect{fill:none;stroke:var(--ec);stroke-width:1.6;stroke-dasharray:7 5;opacity:.75}.gate path{fill:none;stroke:var(--ec);stroke-width:2.6;opacity:.85}',
    "gates: style")
rep('Each arrow is a prerequisite; dashed arrows may be taken in the same quarter.',
    'Each arrow is a prerequisite; dashed arrows may be taken in the same quarter. A dashed box with an arrow to a second box means every course in the second box needs all the courses in the first. Aviation Maintenance shows one column per AMTS quarter.',
    "gates: caption")
# "Maintenance" (11 letters) needs the smaller lane-label size too
rep('l.label.split(" ").some(w=>w.length>11)', 'l.label.split(" ").some(w=>w.length>10)', "lane label size")

# next steps in the demo include BS programs too (CWU aviation management, CityU)
rep('title:"Keep going later: BAS options",group:', 'title:"Keep going later: BAS and BS options",group:', "next steps title (checklist)")
rep("Keep going later: BAS options (${car.next.length})", "Keep going later: BAS and BS options (${car.next.length})", "next steps title (careers)")

# ---- cohorts: courses sharing a "cohort" id go into the route as one block (Avionics) ----
rep('for(const c of cand){ if(q.credits+crNum(c)<=cap+0.6){q.items.push({c});q.credits+=crNum(c);inQ.add(c);left.delete(c);added=true;break} } }};',
    'for(const c of cand){ const grp=C(c).cohort?[...left].filter(x=>C(x).cohort===C(c).cohort&&!pinC[x]&&offered(x,t)&&(x===c||prereqMet(x,done,new Set([...inQ,c])))):[c]; const gc=grp.reduce((s,x)=>s+crNum(x),0);\n        if(q.credits+gc<=cap+0.6||(C(c).cohort&&!q.items.length)){grp.forEach(x=>{q.items.push({c:x});q.credits+=crNum(x);inQ.add(x);left.delete(x)});added=true;break} } }};',
    "cohort blocks in the route")
# a full-time cohort sets its own load: a quarter that is one cohort block isn't flagged as over the limit
rep('q.over=q.credits>(q.term==="Su"?Math.min(S.plan.cap,10):S.plan.cap)+0.6;',
    'q.over=q.credits>(q.term==="Su"?Math.min(S.plan.cap,10):S.plan.cap)+0.6&&!(q.items.length&&q.items.every(i=>i.c&&C(i.c).cohort&&C(i.c).cohort===C(q.items[0].c).cohort));',
    "cohort blocks: credit limit")
# keep a cohort going: its blocks come before gen ed, and in program order ("order") ahead of how rarely a block is offered
rep('const pri=c=>FIRST.has(c)?100:depth(c)+scarce(c)+series(c);', 'const pri=c=>FIRST.has(c)?100:depth(c)+scarce(c)+series(c)+(C(c).cohort?50-(C(c).order||0):0);', "cohort priority")
rep("Summer quarters are capped at 10 credits.", "Summer quarters are capped at 10 credits, except full-time cohorts such as the AMTS quarters.", "summer note")
# a cohort moves through its quarters in order: a block waits until earlier blocks of the same
# sequence (cohort ids "amts-…", "avionics-…") are done or placed
rep('const addCourses=minPri=>{',
    'const seqOk=c=>{ const k=C(c).cohort; if(!k)return true; const f=k.replace(/-[^-]*$/,""), o=C(c).order||0; return ![...left].some(x=>{const kx=C(x).cohort; return kx&&kx!==k&&kx.replace(/-[^-]*$/,"")===f&&(C(x).order||0)<o}) };\n    const addCourses=minPri=>{',
    "cohort sequence: helper")
rep('const cand=[...left].filter(c=>!pinC[c]&&!(hold[c]>o)&&offered(c,t)&&prereqMet(c,done,inQ)&&!inQ.has(c)&&pri(c)>=minPri)',
    'const cand=[...left].filter(c=>!pinC[c]&&!(hold[c]>o)&&offered(c,t)&&prereqMet(c,done,inQ)&&!inQ.has(c)&&pri(c)>=minPri&&seqOk(c))',
    "cohort sequence: gate")
# among equally urgent classes, follow the program's sequence ("order") before credits
rep('.sort((a,b)=>pri(b)-pri(a)||crNum(b)-crNum(a))', '.sort((a,b)=>pri(b)-pri(a)||(C(a).order??99)-(C(b).order??99)||crNum(b)-crNum(a))',
    "program sequence order")

# ---- groups the catalog counts as a fixed number of credits (the FAA A&P = 60) ----------
rep('p.groups.forEach(g=>g.items.forEach(it=>{ if(itemDone(it))earned+=it.credits??(it.course?crNum(it.course):it.one_of?crNum(it.one_of[0]):5) }));',
    'p.groups.forEach(g=>{ let ge=0; g.items.forEach(it=>{ if(itemDone(it))ge+=it.credits??(it.course?crNum(it.course):it.one_of?crNum(it.one_of[0]):5) }); earned+=g.capped?Math.min(ge,g.credits):ge });',
    "capped groups: progress")
rep('const groups=p.groups.map(g=>{ const rows=g.items.map(it=>{const d=itemDone(it); const cr=it.credits||(it.course?crNum(it.course):it.one_of?crNum(it.one_of[0]):5); if(d)earned+=cr;',
    'const groups=p.groups.map(g=>{ let ge=0; const rows=g.items.map(it=>{const d=itemDone(it); const cr=it.credits||(it.course?crNum(it.course):it.one_of?crNum(it.one_of[0]):5); if(d)ge+=cr;',
    "capped groups: panel rows")
rep('}).join("");\n    return`<div><div class="sect-t">${esc(g.label)} · ${g.credits} cr',
    '}).join(""); earned+=g.capped?Math.min(ge,g.credits):ge;\n    return`<div><div class="sect-t">${esc(g.label)} · ${g.credits} cr',
    "capped groups: panel total")

# ---- data & sources -------------------------------------------------------------
rep('Everything the site shows comes from one shared file, <code>data.json</code> in <a href="https://github.com/STEM-EvCC/PathwaysData" target="_blank" rel="noopener">STEM-EvCC/PathwaysData</a>. The Pathways site reads the same file, so a fix there updates both.',
    'This demo reads its own file, <code>demo/data.json</code> in <a href="https://github.com/STEM-EvCC/DegreePlanner/tree/main/demo" target="_blank" rel="noopener">STEM-EvCC/DegreePlanner</a>, so nothing here changes the live planner or the Pathways site. When a program is approved, its entries move into the shared file in STEM-EvCC/PathwaysData.',
    "data intro")
rep("<dt>Offerings</dt><dd>Fall, Winter and Spring come from the 2026-27 EvCC class schedule (campus and online sections, not cancelled or off-site ones). Summer still comes from the department course list (2021). Confirm against the class schedule each year.</dd>",
    "<dt>Offerings</dt><dd>Fall, Winter and Spring come from the 2026-27 EvCC class schedule (campus and online sections, not cancelled or off-site ones). Summer is shown only where the earlier data listed it. Confirm against the class schedule each year.</dd>",
    "offerings")
rep("const sw=D.meta.statewide&&D.meta.statewide[0];", "const sws=D.meta.statewide||[];", "statewide all")
rep('${sw?`<div class="card"><h4>Statewide agreements</h4><ul>${sw.general_notes.map(n=>`<li>${esc(n)}</li>`).join("")}</ul></div>`:""}',
    '${sws.map(sw=>`<div class="card"><h4>${esc(sw.name)}</h4><ul>${sw.general_notes.map(n=>`<li>${esc(n)}</li>`).join("")}</ul>${(sw.programs||[]).flatMap(p=>p.sources||[]).length?`<p class="rowt">${[...new Set((sw.programs||[]).flatMap(p=>p.sources||[]))].map(u=>`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(u.replace(/^https?:\\/\\//,"").slice(0,50))}</a>`).join("<br>")}</p>`:""}</div>`).join("")}',
    "statewide cards")
rep('<th style="text-align:left">Changed since 2021 advising sheet</th>', '<th style="text-align:left">Notes</th>', "notes col")
rep("${(p.changes_from_2021_sheet||[]).map(esc).join(\"<br>\")}", "${(p.notes||[]).map(esc).join(\"<br>\")}", "notes col body")

# ---- defaults and data address ----------------------------------------------------
rep('const b=S.byGoal[g]||(g==="work"?{majors:["it-support"],major:"it-support",schools:[],track:null}:{majors:["mechanical"],major:"mechanical",schools:["uw-seattle"],track:null});',
    'const b=S.byGoal[g]||(g==="work"?{majors:[DEF_CAREER()],major:DEF_CAREER(),schools:[],track:null}:{majors:[DEF_MAJOR],major:DEF_MAJOR,schools:[],track:null});',
    "setGoal defaults")
rep('const DATA_URL="https://stem-evcc.github.io/PathwaysData/data.json";',
    'const DATA_URL="data.json"; // demo/data.json, next to this page\nconst DEF_MAJOR="biology"; const DEF_CAREER=()=>(D.careers&&D.careers[0]&&D.careers[0].id)||"";',
    "data url")
rep('S.schools=["uw-seattle"]; S.majors=["mechanical"];', 'S.schools=[]; S.majors=[DEF_MAJOR]; S.major=DEF_MAJOR;', "boot defaults")
rep('if(S.goal==="work"&&!sel){S.majors=["it-support"];S.major="it-support";S.schools=[]}',
    'if(S.goal==="work"&&!sel){S.majors=[DEF_CAREER()];S.major=DEF_CAREER();S.schools=[]}', "boot work default")
rep('if(!S.majors.length)S.majors=[g==="work"?"it-support":"mechanical"];',
    'if(!S.majors.length)S.majors=[g==="work"?DEF_CAREER():DEF_MAJOR];', "setGoal fallback")
rep('if(!S.majors.length)S.majors=[S.goal==="work"?"it-support":"mechanical"];',
    'if(!S.majors.length)S.majors=[S.goal==="work"?DEF_CAREER():DEF_MAJOR];', "boot fallback")
rep("$(\"#footMeta\").innerHTML=`Prototype built from",
    "$(\"#footMeta\").innerHTML=`Demo built from", "footer")
rep('program:"civil-mech",major:"mechanical",school:"uw-seattle"', 'program:"",major:"biology",school:""', "initial state")
rep('math:"MATH& 151",chem:"CHEM& 161"', 'math:"MATH& 141",chem:"CHEM& 161"', "plan math default")

out = src
for old, new, why in R:
    n = out.count(old)
    if n != 1:
        raise SystemExit(f"build_demo: '{why}' matched {n} times, expected 1. Update demo/build_demo.py.")
    out = out.replace(old, new)
n = out.count(src_dark)
if n != 2:
    raise SystemExit(f"build_demo: dark lane colors matched {n} times, expected 2.")
out = out.replace(src_dark, src_dark + " --l-geo:#C79A6B; --l-hlth:#EE7FA6; --l-amt:#A88BE6; --l-avio:#5CC2B8;")

import json
out = out.replace("__HEALTH_PREFIXES__", json.dumps(HEALTH_PREFIXES))
out = out.replace("__AVIATION_PREFIXES__", json.dumps(AVIATION_PREFIXES))

(ROOT / "demo" / "index.html").write_text(out, encoding="utf-8")
print(f"demo/index.html written ({len(R)} replacements).")
