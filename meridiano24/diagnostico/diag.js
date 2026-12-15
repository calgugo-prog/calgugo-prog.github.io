/* Diagnóstico Meridiano · Meridiano 24
   Sin servidor: el avance y el historial viven en localStorage; el resultado viaja en el enlace (?r=). */
(function(){
"use strict";
var C=JSON.parse(document.getElementById("d").textContent),U=C.ui,Q=C.Q,NQ=Q.length,ND=C.dirs.length;
var $=function(s,r){return (r||document).querySelector(s)},all=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var esc=function(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})};
var fmt=function(s,o){return String(s).replace(/\{(\w+)\}/g,function(_,k){return o[k]!=null?o[k]:""})};
var CALM=matchMedia("(prefers-reduced-motion:reduce)").matches;
var track=function(n,d){try{if(window.cgTrack)window.cgTrack(n,d||{})}catch(e){}};
var KD="m24d-draft",KH="m24d-hist";
function load(k,f){try{var v=JSON.parse(localStorage.getItem(k));return v==null?f:v}catch(e){return f}}
function save(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function fresh(){return {perc:50,org:"",sec:-1,size:-1,role:-1,goals:[],dec:"",a:Q.map(function(){return null}),ev:C.dirs.map(function(){return null}),t:0}}
var S=load(KD,null);if(!S||!S.a||S.a.length!==NQ)S=fresh();
function keep(){save(KD,S)}
// Si llega desde el control de evidencia de la página de Meridiano 24, conserva ese valor como punto de partida.
(function(){var p=new URLSearchParams(location.search).get("p");if(p!=null&&!S.t&&/^\d{1,3}$/.test(p))S.perc=Math.min(100,+p)})();

/* ---------- pasos ---------- */
var STEPS=["percepcion","contexto"];
C.dirs.forEach(function(d,di){Q.forEach(function(q,i){if(q.d===di)STEPS.push("q-"+(i+1))});STEPS.push("ev-"+(di+1))});
function stepOf(h){return STEPS.indexOf(h)}
function firstOpen(){if(S.sec<0||S.size<0||S.role<0||!S.goals.length)return "contexto";
 for(var i=0;i<STEPS.length;i++){var s=STEPS[i],m;if((m=/^q-(\d+)$/.exec(s))&&S.a[m[1]-1]==null)return s;if((m=/^ev-(\d+)$/.exec(s))&&S.ev[m[1]-1]==null)return s}return "resultado"}

/* ---------- cálculo ---------- */
function score(a,ev,perc){
 var dirs=C.dirs.map(function(_,di){var v=[],dk=0;Q.forEach(function(q,i){if(q.d!==di)return;if(a[i]===4)dk++;else if(a[i]!=null)v.push(a[i])});
  return {v:v.length?Math.round(v.reduce(function(x,y){return x+y},0)/v.length/3*100):null,dk:dk}});
 var ok=dirs.filter(function(d){return d.v!=null}),idx=ok.length?Math.round(ok.reduce(function(x,d){return x+d.v},0)/ok.length):0;
 var evq=[];Q.forEach(function(q,i){if(q.ev)evq.push(a[i]===4||a[i]==null?0:a[i])});
 var p1=ev.reduce(function(x,y){return x+(y||0)},0)/ev.length/3,p2=evq.reduce(function(x,y){return x+y},0)/evq.length/3;
 return {dirs:dirs,idx:idx,lvl:lvl(idx),evm:Math.round((p1*.5+p2*.5)*100),perc:perc}}
function lvl(v){return v<25?0:v<50?1:v<75?2:3}
function priorities(a,goals){
 var G={};goals.forEach(function(g){G[C.goals[g][0]]=1});var L={};
 Q.forEach(function(q,i){var x=a[i];if(x==null)return;var l=L[q.p]||(L[q.p]={k:q.p,s:0,n:0,dk:0,items:[]});
  var w=q.g.some(function(g){return G[g]})?1.6:1;if(x===4){l.dk++;l.items.push(i);return}l.s+=(3-x)*w;l.n++;if(x<3)l.items.push(i)});
 return Object.keys(L).map(function(k){var l=L[k];l.score=(l.n?l.s/l.n:0)+.6*l.dk;return l}).filter(function(l){return l.score>0.01})
  .sort(function(x,y){return y.score-x.score}).slice(0,3)}

/* ---------- enlace del resultado ---------- */
var B36=function(n,w){n=Math.max(0,Math.round(n)).toString(36);while(n.length<w)n="0"+n;return n};
function enc(st){var g=0;st.goals.forEach(function(i){g|=1<<i});
 return "1"+st.a.map(function(x){return x==null?4:x}).join("")+st.ev.map(function(x){return x||0}).join("")+st.sec+st.size+st.role+B36(g,2)+B36(st.perc,2)+"."+B36(Math.floor((st.t||Date.now())/864e5),3)}
function dec(code){var m=/^1([0-4]{24})([0-3]{4})(\d)(\d)(\d)([0-9a-z]{2})([0-9a-z]{2})\.([0-9a-z]{3})$/.exec(code||"");if(!m||m[1].length!==NQ)return null;
 var g=parseInt(m[6],36),goals=[];for(var i=0;i<C.goals.length;i++)if(g&1<<i)goals.push(i);
 var o={a:m[1].split("").map(Number),ev:m[2].split("").map(Number),sec:+m[3],size:+m[4],role:+m[5],goals:goals,perc:Math.min(100,parseInt(m[7],36)),t:parseInt(m[8],36)*864e5+432e5};
 if(o.sec>=C.sectors.length||o.size>=C.sizes.length||o.role>=C.roles.length)return null;return o}
function baseURL(){return location.origin+location.pathname}
function link(st,code){var u=baseURL()+"?r="+(code||enc(st));if(st.org)u+="&o="+encodeURIComponent(st.org.slice(0,60));return u+"#resultado"}
function codeFromURL(u){try{var x=new URL(u.trim(),location.href);return {r:x.searchParams.get("r"),o:x.searchParams.get("o")||""}}catch(e){return null}}

/* ---------- vistas ---------- */
var V=$("#view"),live=$("#live"),bar=$("#bar");
function setProg(p){if(!bar)return;bar.hidden=p<0;if(p>=0){bar.style.setProperty("--p",p.toFixed(3));bar.setAttribute("aria-valuenow",Math.round(p*100))}}
function go(h){if(location.hash.slice(1)===h)route();else location.hash=h}
function paint(html,focus){V.innerHTML=html;V.classList.remove("in");void V.offsetWidth;V.classList.add("in");
 var f=focus?$(focus,V):$("h1,h2",V);if(f){f.setAttribute("tabindex","-1");f.focus({preventScroll:true})}window.scrollTo(0,0)}
function backBtn(h){return h?'<a class="back" href="#'+h+'"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'+esc(U.back)+'</a>':""}

function intro(){setProg(-1);document.body.dataset.v="intro";
 var H=load(KH,[]),last=H[H.length-1],team=new URLSearchParams(location.search).get("equipo");
 var gets=U.gets.map(function(g,i){return '<li><span class="n">'+(i+1<10?"0":"")+(i+1)+'</span><h3>'+esc(g[0])+'</h3><p>'+esc(g[1])+'</p></li>'}).join("");
 var draft=S.t&&firstOpen()!=="resultado"&&S.a.some(function(x){return x!=null});
 paint('<section class="hero dark"><div class="w"><p class="kick">'+esc(U.kicker)+'</p><h1>'+esc(U.h1a)+'<br>'+esc(U.h1b)+' <em>'+esc(U.h1c)+'</em></h1>'+
  '<p class="lead">'+esc(U.sub)+'</p>'+(team?'<div class="team-in"><b>'+esc(U.team_in)+(team!=="1"?' · '+esc(team.slice(0,60)):"")+'</b><p>'+esc(U.team_in_p)+'</p></div>':"")+
  '<div class="acts"><a class="btn" href="#'+(draft?firstOpen():"percepcion")+'" id="go">'+esc(draft?U.cont:U.start)+'</a>'+(draft?'<button class="btn o" type="button" id="reset">'+esc(U.restart)+'</button>':"")+'</div>'+
  '<ul class="facts"><li>'+esc(U.min)+'</li><li>'+esc(U.qn)+'</li><li>'+esc(U.free)+'</li><li>'+esc(U.local)+'</li></ul>'+
  (last?'<div class="lastd"><span>'+esc(U.last)+' · '+esc(day(last.t))+'</span><b>'+last.i+'</b><a href="?r='+esc(last.c)+'#resultado">'+esc(U.lastsee)+'</a></div>':"")+
  '</div>'+compassSVG("hero-sym")+'</section>'+
  '<section class="gets"><div class="w"><h2>'+esc(U.get)+'</h2><ol>'+gets+'</ol></div></section>'+
  '<section class="howto mist"><div class="w"><h2>'+esc(U.how)+'</h2><ol>'+U.hows.map(function(h){return "<li>"+esc(h)+"</li>"}).join("")+'</ol><a class="btn" href="#'+(draft?firstOpen():"percepcion")+'">'+esc(draft?U.cont:U.start)+'</a></div></section>',"h1");
 var r=$("#reset");if(r)r.onclick=function(){S=fresh();keep();go("percepcion")}}

function percep(){setProg(0);document.body.dataset.v="step";if(!S.t){S.t=Date.now();keep();track("diag_inicio")}
 paint('<section class="step"><div class="w narrow">'+backBtn("inicio")+'<p class="kick">'+esc(U.p_k)+'</p><h2 id="qh">'+esc(U.p_h)+'</h2><p class="lead">'+esc(U.p_p)+'</p>'+
  '<div class="perc"><div class="pv" aria-hidden="true">'+compassSVG("psym")+'<b id="pv">'+S.perc+'%</b></div>'+
  '<input type="range" id="pr" min="0" max="100" step="1" value="'+S.perc+'" aria-label="'+esc(U.p_lab)+'" aria-valuetext="'+S.perc+'%"><div class="ends"><span>'+esc(U.p_a)+'</span><span>'+esc(U.p_b)+'</span></div></div>'+
  '<div class="nav"><a class="btn" href="#contexto">'+esc(U.next)+'</a></div></div></section>');
 var r=$("#pr"),pv=$("#pv"),pt=$(".psym .pt");function upd(){S.perc=+r.value;pv.textContent=S.perc+"%";r.setAttribute("aria-valuetext",S.perc+"%");if(pt)pt.setAttribute("cy",(21-S.perc*.42).toFixed(1));keep()}
 r.addEventListener("input",upd);upd()}

function context(){setProg(.04);document.body.dataset.v="step";
 var chips=function(name,list,sel,multi){return '<div class="chips" role="'+(multi?"group":"radiogroup")+'" aria-labelledby="l-'+name+'">'+list.map(function(x,i){var lab=Array.isArray(x)?x[1]:x,on=multi?sel.indexOf(i)>=0:sel===i;
  return '<label class="chip"><input type="'+(multi?"checkbox":"radio")+'" name="'+name+'" value="'+i+'"'+(on?" checked":"")+'><span>'+esc(lab)+'</span></label>'}).join("")+'</div>'};
 paint('<section class="step"><div class="w narrow">'+backBtn("percepcion")+'<p class="kick">'+esc(U.c_k)+'</p><h2>'+esc(U.c_h)+'</h2><p class="lead">'+esc(U.c_p)+'</p><form id="ctx" novalidate>'+
  '<div class="fld"><label for="org">'+esc(U.c_org)+'</label><input id="org" maxlength="60" autocomplete="organization" value="'+esc(S.org)+'"><small>'+esc(U.c_orgh)+'</small></div>'+
  '<fieldset><legend id="l-sec">'+esc(U.c_sec)+'</legend>'+chips("sec",C.sectors,S.sec)+'</fieldset>'+
  '<fieldset><legend id="l-size">'+esc(U.c_size)+'</legend>'+chips("size",C.sizes,S.size)+'</fieldset>'+
  '<fieldset><legend id="l-role">'+esc(U.c_role)+'</legend>'+chips("role",C.roles,S.role)+'</fieldset>'+
  '<fieldset><legend id="l-goals">'+esc(U.c_goals)+' <small>'+esc(U.c_goalsh)+'</small></legend>'+chips("goals",C.goals,S.goals,1)+'</fieldset>'+
  '<div class="fld"><label for="dec">'+esc(U.c_dec)+'</label><textarea id="dec" rows="2" maxlength="280">'+esc(S.dec)+'</textarea><small>'+esc(U.c_dech)+'</small></div>'+
  '<p class="err" id="cerr" role="alert"></p><div class="nav"><button class="btn" type="submit">'+esc(U.next)+'</button></div></form></div></section>');
 var f=$("#ctx");
 f.addEventListener("change",function(e){var t=e.target;if(t.name==="goals"){var ch=all('input[name=goals]:checked',f);if(ch.length>3){t.checked=false;return}S.goals=ch.map(function(x){return +x.value})}
  else if(t.name)S[t.name]=+t.value;keep()});
 $("#org").addEventListener("input",function(e){S.org=e.target.value;keep()});$("#dec").addEventListener("input",function(e){S.dec=e.target.value;keep()});
 f.addEventListener("submit",function(e){e.preventDefault();if(S.sec<0||S.size<0||S.role<0||!S.goals.length){$("#cerr").textContent=U.c_need;return}
  track("diag_contexto",{sector:C.sectors[S.sec][0]});go(STEPS[2])})}

function question(i){var q=Q[i],d=C.dirs[q.d],pos=stepOf("q-"+(i+1)),inDir=Q.filter(function(x){return x.d===q.d}),k=inDir.indexOf(q)+1;
 setProg(pos/STEPS.length);document.body.dataset.v="step";document.body.dataset.dir=q.d;
 var prev=STEPS[pos-1],cur=S.a[i];
 paint('<section class="step q"><div class="w narrow">'+backBtn(prev)+'<p class="kick"><span class="dk">'+esc(d.k)+'</span> '+esc(d.n)+' · '+k+'/'+inDir.length+'<span class="sr"> · '+esc(fmt(U.q_of,{n:i+1,t:NQ}))+'</span></p>'+
  '<h2 id="qh">'+esc(q.q)+'</h2><div class="opts" role="radiogroup" aria-labelledby="qh">'+q.o.map(function(o,j){
   return '<label class="opt"><input type="radio" name="q" value="'+j+'"'+(cur===j?" checked":"")+'><span class="k" aria-hidden="true">'+(j+1)+'</span><span class="t">'+esc(o)+'</span></label>'}).join("")+
  '</div><label class="opt dkn"><input type="radio" name="q" value="4"'+(cur===4?" checked":"")+'><span class="k" aria-hidden="true">0</span><span class="t">'+esc(U.dk)+'</span></label><p class="hint">'+esc(U.keys)+'</p></div></section>',"#qh");
 var lock=0;
 function pick(v){if(lock)return;S.a[i]=v;keep();all("input",V).forEach(function(x){x.checked=+x.value===v});lock=1;
  live.textContent=v===4?U.dk:(v+1)+". "+q.o[v];setTimeout(function(){go(STEPS[pos+1])},CALM?60:280)}
 all("input",V).forEach(function(x){x.addEventListener("change",function(){pick(+x.value)});x.addEventListener("click",function(){if(x.checked&&S.a[i]===+x.value)pick(+x.value)})});
 keyFn=function(e){if(e.altKey||e.ctrlKey||e.metaKey||/INPUT|TEXTAREA/.test(document.activeElement.tagName)&&document.activeElement.type!=="radio")return;var n=+e.key;if(e.key>="1"&&e.key<="4")pick(n-1);else if(e.key==="0")pick(4)}}

function evid(di){var pos=stepOf("ev-"+(di+1)),d=C.dirs[di];setProg(pos/STEPS.length);document.body.dataset.v="step";document.body.dataset.dir=di;
 paint('<section class="step q ev"><div class="w narrow">'+backBtn(STEPS[pos-1])+'<p class="kick"><span class="dk">'+esc(d.k)+'</span> '+esc(U.ev_k)+'</p><h2 id="qh">'+esc(fmt(U.ev_h,{d:d.of}))+'</h2>'+
  '<div class="opts" role="radiogroup" aria-labelledby="qh">'+U.ev.map(function(o,j){return '<label class="opt"><input type="radio" name="e" value="'+j+'"'+(S.ev[di]===j?" checked":"")+'><span class="k" aria-hidden="true">'+(j+1)+'</span><span class="t">'+esc(o)+'</span></label>'}).join("")+'</div></div></section>',"#qh");
 var lock=0;function pick(v){if(lock)return;S.ev[di]=v;keep();lock=1;all("input",V).forEach(function(x){x.checked=+x.value===v});
  track("diag_direccion",{d:d.k});var nx=STEPS[pos+1];setTimeout(function(){if(nx)go(nx);else finish()},CALM?60:280)}
 all("input",V).forEach(function(x){x.addEventListener("change",function(){pick(+x.value)})});
 keyFn=function(e){if(e.key>="1"&&e.key<="4")pick(+e.key-1)}}

function finish(){var nx=firstOpen();if(nx!=="resultado"){go(nx);return}
 var code=enc(S),H=load(KH,[]),sc=score(S.a,S.ev,S.perc);
 if(!H.length||H[H.length-1].c!==code){H.push({c:code,t:Date.now(),i:sc.idx,o:S.org});save(KH,H.slice(-12))}
 track("diag_resultado",{nivel:sc.lvl,sector:C.sectors[S.sec][0]});
 history.replaceState(null,"",link(S,code));route()}

/* ---------- resultado ---------- */
function day(t){try{return new Date(t).toLocaleDateString(document.documentElement.lang,{day:"numeric",month:"long",year:"numeric"})}catch(e){return ""}}
function compassSVG(cls,dotY){return '<svg class="'+cls+'" viewBox="-61 -61 122 122" aria-hidden="true"><circle r="45.25" fill="none" stroke="currentColor" stroke-width="9.5"/><path d="M0-61V61" stroke="currentColor" stroke-width="7"/><circle class="pt" r="13.5" cy="'+(dotY==null?-21:dotY)+'" fill="currentColor"/></svg>'}
// Radar con la orientación de la brújula. Orden de C.dirs: 0 N Estrategia (arriba), 1 E Personas (derecha), 2 O Datos (izquierda), 3 S Ejecución (abajo).
var ANG=[-Math.PI/2,0,Math.PI,Math.PI/2];
function pt(v,k,R){var r=R*(v==null?0:v)/100;return [r*Math.cos(ANG[k]),r*Math.sin(ANG[k])]}
function radar(series,opt){opt=opt||{};var R=168,W=620,pad=W/2;
 var rings=[25,50,75,100].map(function(v){var p=[0,1,3,2].map(function(k){return pt(v,k,R).map(function(n){return n.toFixed(1)}).join(",")}).join(" ");return '<polygon points="'+p+'" class="ring'+(v===100?" out":"")+'"/>'}).join("");
 var axes=[0,1,2,3].map(function(k){var e=pt(100,k,R+16);return '<line x1="0" y1="0" x2="'+e[0].toFixed(1)+'" y2="'+e[1].toFixed(1)+'" class="ax"/>'}).join("");
 var lab=[0,1,2,3].map(function(k){var e=pt(100,k,R+40),d=C.dirs[k],anc=k===1?"start":k===2?"end":"middle",dy=k===0?-6:k===3?22:5;
  var dx=k===1?-8:k===2?8:0;return '<text x="'+(e[0]+dx).toFixed(1)+'" y="'+(e[1]+dy).toFixed(1)+'" text-anchor="'+anc+'" class="lab"><tspan class="lk">'+esc(d.k)+'</tspan> '+esc(d.n)+'</text>'}).join("");
 var shapes=series.map(function(s){var p=[0,1,3,2].map(function(k){return pt(s.v[k],k,R).map(function(n){return n.toFixed(1)}).join(",")}).join(" ");
  var dots=s.dots?[0,1,2,3].map(function(k){var q=pt(s.v[k],k,R);return '<circle cx="'+q[0].toFixed(1)+'" cy="'+q[1].toFixed(1)+'" r="5" class="dot"/>'}).join(""):"";
  return '<g class="'+s.cls+'"><polygon points="'+p+'"/>'+dots+'</g>'}).join("");
 return '<svg class="radar" viewBox="'+(-pad)+' '+(-pad)+' '+W+' '+W+'" role="img" aria-label="'+esc(opt.label||"")+'">'+rings+axes+shapes+lab+'</svg>'}

function result(){document.body.dataset.v="result";delete document.body.dataset.dir;setProg(-1);
 var qs=new URLSearchParams(location.search),code=qs.get("r"),R=code?dec(code):null,org=qs.get("o")||"";
 if(code&&!R){paint('<section class="step"><div class="w narrow"><h2>'+esc(U.err_link)+'</h2><div class="nav"><a class="btn" href="'+esc(baseURL())+'#inicio">'+esc(U.start)+'</a></div></div></section>');return}
 if(!R){if(firstOpen()!=="resultado"){go("inicio");return}R={a:S.a,ev:S.ev,sec:S.sec,size:S.size,role:S.role,goals:S.goals,perc:S.perc,t:S.t};org=S.org;code=enc(S)}
 var mine=code===enc(S)||load(KH,[]).some(function(h){return h.c===code});
 var sc=score(R.a,R.ev,R.perc),L=C.levels[sc.lvl],pr=priorities(R.a,R.goals),sec=C.sectors[R.sec],H=load(KH,[]);
 var hi=-1;H.forEach(function(h,i){if(h.c===code)hi=i});var prev=hi>0?H[hi-1]:(hi<0&&mine&&H.length?H[H.length-1]:null);var pv=prev?dec(prev.c):null,psc=pv?score(pv.a,pv.ev,pv.perc):null;
 var dv=sc.dirs.map(function(d){return d.v});
 var gap=sc.perc-sc.evm,gapTxt=Math.abs(gap)<10?fmt(U.r_ev_gap_ok,{g:Math.abs(gap)}):gap>0?fmt(U.r_ev_gap_hi,{g:gap}):U.r_ev_gap_lo;
 var dirCards=C.dirs.map(function(d,di){var it=[];Q.forEach(function(q,i){if(q.d===di&&R.a[i]<4)it.push(i)});
  var srt=it.slice().sort(function(x,y){return R.a[y]-R.a[x]}),best=srt[0],worst=srt[srt.length-1],v=sc.dirs[di].v;
  return '<li class="dc"><div class="dh"><span class="dk">'+esc(d.k)+'</span><h3>'+esc(d.n)+'</h3><b class="dv">'+(v==null?"—":v)+'</b></div><div class="meter" aria-hidden="true"><i style="--w:'+(v||0)+'%"></i></div>'+
   '<p class="lv">'+esc(v==null?"":C.levels[lvl(v)][0])+(psc&&psc.dirs[di].v!=null&&v!=null?' <span class="delta '+(v-psc.dirs[di].v>=0?"up":"dn")+'">'+(v-psc.dirs[di].v>=0?"+":"")+(v-psc.dirs[di].v)+'</span>':"")+'</p>'+
   (best!=null&&R.a[best]>R.a[worst]?'<dl><dt>'+esc(U.r_dir_strong)+'</dt><dd>'+esc(Q[best].s)+'</dd><dt>'+esc(U.r_dir_weak)+'</dt><dd>'+esc(Q[worst].s)+'</dd></dl>':best!=null?'<dl><dt>'+esc(U.r_dir_weak)+'</dt><dd>'+esc(Q[worst].s)+'</dd></dl>':"")+'</li>'}).join("");
 var blind=[];R.a.forEach(function(x,i){if(x===4)blind.push(Q[i].s)});
 var pri=pr.map(function(l,n){var P=C.P[l.k],A=C.apps[P.app];
  var why=l.items.slice(0,3).map(function(i){return '<li><span>'+esc(Q[i].s)+'</span>'+(R.a[i]===4?'<i>'+esc(U.dk_p)+'</i>':'«'+esc(Q[i].o[R.a[i]])+'»')+'</li>'}).join("");
  return '<li class="pri"><div class="pn">'+(n+1)+'</div><div class="pb"><h3>'+esc(P.t)+'</h3><p class="pw">'+esc(P.w)+'</p>'+
   '<div class="pg"><div><h4>'+esc(U.r_why)+'</h4><ul class="why">'+why+'</ul></div><div><h4>'+esc(U.r_plan)+'</h4><ol class="plan">'+P.a.map(function(x){return "<li>"+esc(x)+"</li>"}).join("")+'</ol></div></div>'+
   '<div class="pf"><a class="tool" href="'+esc(C.appUrl[P.app])+'" target="_blank" rel="noopener"><img src="'+esc(C.base)+'../img/'+A[1]+'-icon.png" alt="" width="44" height="44"><span><small>'+esc(U.r_tool)+'</small><b>'+esc(A[0])+'</b><i>'+esc(P.m)+'</i></span></a>'+
   '<p class="sv"><small>'+esc(U.r_help)+'</small><b>'+esc(P.sv)+'</b></p></div></div></li>'}).join("");
 var hist=H.slice().reverse().slice(0,6).map(function(h){return '<li'+(h.c===code?' class="on"':"")+'><span>'+esc(day(h.t))+'</span><b>'+h.i+'</b><a href="?r='+esc(h.c)+(h.o?"&o="+encodeURIComponent(h.o):"")+'#resultado">'+esc(U.lastsee)+'</a></li>'}).join("");
 var series=[];if(psc)series.push({v:psc.dirs.map(function(d){return d.v}),cls:"prev"});series.push({v:dv,cls:"now",dots:1});
 var ctxLine=[sec[1],C.sizes[R.size],C.roles[R.role]].join(" · ");
 document.title=U.kicker+" · "+(org?org+" · ":"")+sc.idx+"/100";
 var lg=$(".brand svg");paint('<article class="report"><div class="pbrand" aria-hidden="true">'+(lg?lg.outerHTML:"")+'<span>'+esc(U.kicker)+' · '+esc(baseURL().replace(/^https?:\/\//,""))+'</span></div>'+
  '<header class="rh dark"><div class="w"><div class="rhl"><p class="kick">'+esc(U.r_k)+(org?" · "+esc(org):"")+'</p><h1><span class="sr">'+esc(U.r_idx)+': </span><b class="big" id="big">'+sc.idx+'</b><span class="of">'+esc(U.r_of)+'</span></h1>'+
   '<p class="lvn"><span>'+esc(U.r_idx)+' · '+esc(U.lvl_h)+' '+(sc.lvl+1)+'/4</span>'+esc(L[0])+'</p><p class="lead">'+esc(L[1])+'</p><p class="meta">'+esc(fmt(U.r_date,{d:day(R.t)}))+' · '+esc(ctxLine)+'</p></div>'+
   '<ol class="scale" aria-hidden="true">'+C.levels.map(function(l,i){return '<li'+(i===sc.lvl?' class="on"':"")+'><i></i><span>'+esc(l[0])+'</span></li>'}).join("")+'</ol></div></header>'+
  '<section class="evs"><div class="w"><h2>'+esc(U.r_ev_h)+'</h2><div class="evg"><div class="evline" aria-hidden="true"><div class="rail"></div>'+
   '<div class="mk you" style="--y:'+(100-sc.perc)+'%"><b>'+sc.perc+'</b></div><div class="mk ans" style="--y:'+(100-sc.evm)+'%"><b>'+sc.evm+'</b></div></div>'+
   '<div><dl class="evn"><div class="y"><dt>'+esc(U.r_ev_you)+'</dt><dd>'+sc.perc+'%</dd></div><div class="a"><dt>'+esc(U.r_ev_ans)+'</dt><dd>'+sc.evm+'%</dd></div></dl><p class="lead">'+esc(gapTxt)+'</p></div></div></div></section>'+
  '<section class="rad mist"><div class="w"><h2>'+esc(U.r_radar)+'</h2><div class="radg">'+radar(series,{label:C.dirs.map(function(d,i){return d.n+" "+(dv[i]==null?"—":dv[i])}).join(", ")})+
   '<div>'+(psc?'<p class="legend"><span class="now">'+esc(U.r_now)+'</span><span class="prev">'+esc(U.r_prev)+' · '+esc(day(pv.t))+'</span></p>':"")+'<ul class="dcs">'+dirCards+'</ul></div></div>'+
   (blind.length?'<div class="blind"><h3>'+esc(U.r_blind)+' · '+blind.length+'</h3><p>'+esc(U.r_blind_p)+'</p><ul>'+blind.map(function(b){return "<li>"+esc(b)+"</li>"}).join("")+'</ul></div>':"")+'</div></section>'+
  '<section class="pris"><div class="w"><h2>'+esc(U.r_pri_h)+'</h2><p class="lead">'+esc(U.r_pri_p)+'</p><ol>'+pri+'</ol></div></section>'+
  '<section class="secm mist"><div class="w"><div><h2>'+esc(fmt(U.r_sector_h,{s:sec[1].toLowerCase()}))+'</h2><p class="lead">'+esc(U.r_sector_p)+'</p></div><ul>'+(C.SM[sec[0]]||[]).map(function(m){return "<li>"+esc(m)+"</li>"}).join("")+'</ul></div></section>'+
  '<section class="cta dark" id="contacto"><div class="w"><h2>'+esc(U.r_cta_h)+'</h2><p class="lead">'+esc(U.r_cta_p)+'</p><div class="acts">'+
   '<a class="btn" id="mail" href="#">'+esc(U.r_mail)+'</a><button class="btn o" type="button" id="pdf">'+esc(U.r_print)+'</button><button class="btn o" type="button" id="cpy">'+esc(U.r_copy)+'</button><button class="btn o" type="button" id="shr">'+esc(U.r_share)+'</button></div>'+
   '<p class="or"><a href="mailto:'+esc(C.mail)+'">'+esc(C.mail)+'</a></p><p class="sr" aria-live="polite" id="cst"></p></div></section>'+
  (mine?'<section class="base"><div class="w"><div><h2>'+esc(U.r_base_h)+'</h2><p class="lead">'+esc(U.r_base_p)+'</p><p class="bd">'+(psc?esc(fmt(U.r_base_delta,{v:(sc.idx-psc.idx>=0?"+":"")+(sc.idx-psc.idx),d:day(pv.t)})):esc(U.r_base_first))+'</p>'+
   '<div class="acts"><a class="btn o" href="#percepcion" id="again">'+esc(U.lastagain)+'</a></div></div><div><h3>'+esc(U.r_hist)+'</h3><ul class="hist">'+(hist||"<li>"+esc(U.r_base_none)+"</li>")+'</ul><button class="lnk" type="button" id="delh">'+esc(U.r_del)+'</button></div></div></section>':"")+
  '<section class="team mist"><div class="w"><div><h2>'+esc(U.r_team_h)+'</h2><p class="lead">'+esc(U.r_team_p)+'</p><div class="acts"><button class="btn" type="button" id="inv">'+esc(U.r_team_inv)+'</button></div></div>'+
   '<div class="tp"><label for="tl">'+esc(U.r_team_paste)+'</label><textarea id="tl" rows="5" spellcheck="false"></textarea><button class="btn o" type="button" id="tgo">'+esc(U.r_team_go)+'</button><p class="err" id="terr" role="alert"></p></div><div id="tres" class="tres" aria-live="polite"></div></div></section>'+
  '<section class="meth"><div class="w"><h2>'+esc(U.r_method_h)+'</h2><ol>'+U.r_method.map(function(m){return "<li>"+esc(m)+"</li>"}).join("")+'</ol><p class="priv">'+esc(U.r_priv)+'</p></div></section>'+
  '</article>',"h1");
 if(!CALM)countUp($("#big"),sc.idx);
 // acciones
 var url=link({org:org},code),summary=mailBody(sc,pr,R,org,url),cst=$("#cst");
 $("#mail").href="mailto:"+C.mail+"?subject="+encodeURIComponent(fmt(U.r_mail_subj,{o:org||sec[1]}))+"&body="+encodeURIComponent(summary.replace(/\n/g,"\r\n"));
 $("#mail").addEventListener("click",function(){track("diag_lead",{nivel:sc.lvl})});
 $("#pdf").onclick=function(){track("diag_pdf");window.print()};
 $("#cpy").onclick=function(e){copy(summary,e.target,U.r_copied)};
 $("#shr").onclick=function(e){copy(url,e.target,U.r_shared);track("diag_compartir")};
 $("#inv").onclick=function(e){copy(baseURL()+"?equipo="+encodeURIComponent(org||"1")+"#inicio",e.target,U.r_team_invd);track("diag_equipo_invita")};
 var dh=$("#delh");if(dh)dh.onclick=function(){save(KH,[]);cst.textContent=U.r_deld;dh.closest(".base").querySelector(".hist").innerHTML="<li>"+esc(U.r_deld)+"</li>"};
 var ag=$("#again");if(ag)ag.onclick=function(e){e.preventDefault();var keepCtx={org:S.org,sec:S.sec,size:S.size,role:S.role,goals:S.goals,dec:S.dec};S=fresh();Object.assign(S,keepCtx);keep();history.replaceState(null,"",baseURL()+"#percepcion");route()};
 $("#tgo").onclick=function(){teamCompare(code)};
 function copy(t,btn,ok){var done=function(){var o=btn.textContent;btn.textContent=ok;cst.textContent=ok;setTimeout(function(){btn.textContent=o},2200)};
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,function(){old(t);done()});else{old(t);done()}}
 function old(t){var x=document.createElement("textarea");x.value=t;x.className="sr";document.body.appendChild(x);x.select();try{document.execCommand("copy")}catch(e){}x.remove()}
}
function countUp(el,n){var t0=0;(function f(t){t0=t0||t;var k=Math.min(1,(t-t0)/1100);k=1-Math.pow(1-k,3);el.textContent=Math.round(n*k);if(k<1)requestAnimationFrame(f)})(performance.now())}
function mailBody(sc,pr,R,org,url){var b=[U.r_mail_hi,"",U.r_mail_intro,"",U.r_idx+": "+sc.idx+"/100 · "+C.levels[sc.lvl][0]];
 C.dirs.forEach(function(d,i){b.push("- "+d.n+": "+(sc.dirs[i].v==null?"—":sc.dirs[i].v))});
 b.push("",U.r_ev_h+": "+U.r_ev_you.toLowerCase()+" "+sc.perc+"% · "+U.r_ev_ans.toLowerCase()+" "+sc.evm+"%","",U.r_pri_h+":");
 pr.forEach(function(l,i){b.push((i+1)+". "+C.P[l.k].t)});
 b.push("",U.r_mail_link,url,"",U.r_mail_ctx,(org?org+" · ":"")+[C.sectors[R.sec][1],C.sizes[R.size],C.roles[R.role]].join(" · "),R.goals.map(function(g){return C.goals[g][1]}).join(", "));
 if(S.dec&&(!org||org===S.org))b.push(S.dec);b.push("","",U.r_mail_bye);return b.join("\n")}

function teamCompare(selfCode){var lines=$("#tl").value.split(/\s+/).filter(Boolean),bad=0,set=[selfCode];
 lines.forEach(function(l){var c=codeFromURL(l),r=c&&c.r&&dec(c.r);if(r){if(set.indexOf(c.r)<0)set.push(c.r)}else bad++});
 $("#terr").textContent=bad?fmt(U.r_team_bad,{n:bad}):"";if(set.length<2)return;
 var R=set.map(dec),S2=R.map(function(r){return score(r.a,r.ev,r.perc)});
 var rows=C.dirs.map(function(d,di){var v=S2.map(function(s){return s.dirs[di].v}).filter(function(x){return x!=null});if(!v.length)return "";
  var mn=Math.min.apply(0,v),mx=Math.max.apply(0,v),av=Math.round(v.reduce(function(a,b){return a+b},0)/v.length),split=mx-mn>=25;
  return '<tr><th scope="row"><span class="dk">'+esc(d.k)+'</span> '+esc(d.n)+'</th><td>'+av+'</td><td><div class="rg" aria-label="'+mn+'–'+mx+'"><i style="--a:'+mn+'%;--b:'+mx+'%"></i>'+v.map(function(x){return '<b style="--x:'+x+'%"></b>'}).join("")+'</div><small>'+mn+'–'+mx+'</small></td><td><span class="tag '+(split?"split":"ok")+'">'+esc(split?U.r_team_split:U.r_team_ok)+'</span></td></tr>'}).join("");
 var dis=Q.map(function(q,i){var v=R.map(function(r){return r.a[i]}).filter(function(x){return x<4});return {i:i,r:v.length>1?Math.max.apply(0,v)-Math.min.apply(0,v):0}}).filter(function(x){return x.r>=2}).sort(function(a,b){return b.r-a.r}).slice(0,5);
 var series=S2.map(function(s){return {v:s.dirs.map(function(d){return d.v}),cls:"tm"}});
 var avg=C.dirs.map(function(_,di){var v=S2.map(function(s){return s.dirs[di].v}).filter(function(x){return x!=null});return v.length?Math.round(v.reduce(function(a,b){return a+b},0)/v.length):null});
 series.push({v:avg,cls:"now",dots:1});
 $("#tres").innerHTML='<h3>'+esc(fmt(U.r_team_res,{n:set.length}))+'</h3><div class="radg">'+radar(series,{label:U.r_team_res})+'<div><div class="scr"><table class="tt"><thead><tr><th></th><th>'+esc(U.r_team_avg)+'</th><th>'+esc(U.r_team_range)+'</th><th></th></tr></thead><tbody>'+rows+'</tbody></table></div><p class="note">'+esc(U.r_team_note)+'</p>'+
  (dis.length?'<h4>'+esc(U.r_team_q)+'</h4><ul class="dis">'+dis.map(function(x){return '<li><span>'+esc(Q[x.i].s)+'</span><i>'+R.map(function(r){return r.a[x.i]<4?r.a[x.i]+1:"?"}).join(" · ")+'</i></li>'}).join("")+'</ul>':"")+'</div></div>';
 track("diag_equipo",{n:set.length})}

/* ---------- enrutador ---------- */
var keyFn=null;
document.addEventListener("keydown",function(e){if(keyFn&&!e.repeat)keyFn(e)});
function route(){keyFn=null;var h=location.hash.slice(1)||"inicio",m;
 if(h==="inicio")intro();else if(h==="percepcion")percep();else if(h==="contexto")context();
 else if((m=/^q-(\d+)$/.exec(h))&&+m[1]>=1&&+m[1]<=NQ){if(S.sec<0||S.size<0||S.role<0||!S.goals.length){go("contexto");return}question(+m[1]-1)}
 else if((m=/^ev-(\d)$/.exec(h))&&+m[1]>=1&&+m[1]<=ND)evid(+m[1]-1);
 else if(h==="resultado")result();else go("inicio")}
addEventListener("hashchange",route);
if(new URLSearchParams(location.search).get("r")&&!location.hash)location.hash="resultado";else route();
})();
