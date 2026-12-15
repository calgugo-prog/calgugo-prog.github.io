(function(){
"use strict";
var D=JSON.parse(document.getElementById("d").textContent),$=function(i){return document.getElementById(i)},all=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
document.documentElement.classList.add("js");
/* el punto recorre el meridiano */
var bar=document.querySelector(".meridiano"),dot=bar.firstElementChild,raf=0;
function walk(){raf=0;var m=document.documentElement.scrollHeight-innerHeight,p=m>0?Math.min(1,Math.max(0,scrollY/m)):0;dot.style.setProperty("--y",(p*(bar.clientHeight-13)).toFixed(1)+"px")}
function ask(){if(!raf)raf=requestAnimationFrame(walk)}
addEventListener("scroll",ask,{passive:true});addEventListener("resize",ask);walk();
/* evidencia o supuesto: más evidencia, más al norte */
var lat=$("lat"),pt=$("pt"),pct=$("pct"),res=$("res"),live=$("live"),cur=-1,tm;
function read(say){var v=+lat.value,k=Math.min(3,Math.floor(v/25)),L=D.lv[k];
 pct.textContent=v+"%";lat.setAttribute("aria-valuetext",v+"%");pt.style.transform="translateY("+((50-v)*.5+21).toFixed(1)+"px)";
 if(k!==cur){cur=k;res.querySelector("h3").textContent=L[0];res.querySelector("p").textContent=L[1];var a=res.querySelector("a");a.href=L[3];a.querySelector("b").textContent=L[2];a.querySelector("img").src=D.base+"../img/"+L[4]+"-icon.png"}
 var td=$("todiag");if(td){td.href=td.href.split("?")[0]+"?p="+v;$("dcn").textContent=v}
 if(say){clearTimeout(tm);tm=setTimeout(function(){live.textContent=L[0]+". "+L[1];if(window.cgTrack)window.cgTrack("evidencia",{nivel:k})},600)}}
lat.addEventListener("input",function(){read(true)});read(false);
/* brújula */
var rose=document.querySelector(".rose"),tabs=all("[role=tab]",rose),needle=document.querySelector(".needle"),ang=0;
function pick(i,focus){var want=i*90,d=((want-ang)%360+540)%360-180;ang+=d;needle.style.setProperty("--a",ang+"deg");
 tabs.forEach(function(t,j){var on=i===j;t.setAttribute("aria-selected",on);t.tabIndex=on?0:-1;$("p"+j).classList.toggle("on",on)});if(focus)tabs[i].focus()}
tabs.forEach(function(t,i){t.addEventListener("click",function(){pick(i)});t.addEventListener("keydown",function(e){var n={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(n){e.preventDefault();pick((i+n+4)%4,true)}else if(e.key==="Home"){e.preventDefault();pick(0,true)}else if(e.key==="End"){e.preventDefault();pick(3,true)}})});
pick(0);
/* mensaje con los retos marcados */
function msg(){var r=all(".retos input:checked").map(function(x){return "- "+x.value}),b=[D.b[0],""];if(r.length)b.push(D.b[1],r.join("\n"),"");b.push(D.b[2],"","",D.b[3]);return b.join("\n")}
var cp=$("copy"),ct;
function ok(){cp.textContent=D.copied;$("cst").textContent=D.copied;clearTimeout(ct);ct=setTimeout(function(){cp.textContent=D.copy;$("cst").textContent=""},2500)}
function viejo(){var t=document.createElement("textarea");t.value=msg();t.className="sr";document.body.appendChild(t);t.select();try{if(document.execCommand("copy"))ok()}catch(e){}t.remove();cp.focus()}
function copia(){if(navigator.clipboard)navigator.clipboard.writeText(msg()).then(ok,viejo);else viejo()}
cp.addEventListener("click",copia);
var send=$("send");function carta(){send.href="mailto:"+D.mail+"?subject="+encodeURIComponent(D.subj)+"&body="+encodeURIComponent(msg().replace(/\n/g,"\r\n"))}
all(".retos input").forEach(function(x){x.addEventListener("change",carta)});carta();
/* una animación discreta por sección: corre al entrar y se vuelve a preparar al salir por completo */
var calma=matchMedia("(prefers-reduced-motion:reduce)").matches,secs=all("main>section").slice(1),tocado=false,rq=0;
["pointerdown","keydown","input"].forEach(function(e){lat.addEventListener(e,function(x){if(x.isTrusted){tocado=true;cancelAnimationFrame(rq)}})});
function demo(){if(tocado)return;var t0=0,p=[[0,50],[900,16],[2100,82],[3000,50]];(function f(t){if(tocado)return;t0=t0||t;var d=t-t0,i=1;if(d>=3000){lat.value=50;read(false);return}
 while(d>p[i][0])i++;var a=p[i-1],b=p[i],k=(d-a[0])/(b[0]-a[0]);k=k*k*(3-2*k);lat.value=Math.round(a[1]+(b[1]-a[1])*k);read(false);rq=requestAnimationFrame(f)})(performance.now())}
function cuenta(b,q){var full=b.dataset.n||(b.dataset.n=b.textContent),m=full.match(/\d+(?!.*\d)/),n=+m[0],t0=0;b.style.minWidth=b.offsetWidth+"px";b.style.display="inline-block";
 (function f(t){t0=t0||t;var k=Math.min(1,Math.max(0,(t-t0-q)/1100));k=1-Math.pow(1-k,3);b.textContent=full.slice(0,m.index)+Math.round(n*k)+full.slice(m.index+m[0].length);if(k<1)requestAnimationFrame(f);else b.textContent=full})(performance.now())}
function entra(s){s.classList.add("in");if(s.id==="evidencia")setTimeout(demo,350);if(s.classList.contains("cost")&&!s.dataset.v){s.dataset.v=1;all("li b",s).forEach(function(b,i){cuenta(b,i*180)})}}
if(calma||!("IntersectionObserver" in window))secs.forEach(function(s){s.classList.add("in")});
else{var mira=new IntersectionObserver(function(l){l.forEach(function(e){var s=e.target,alto=e.intersectionRect.height;if(!s.classList.contains("in")&&(e.intersectionRatio>.34||alto>innerHeight*.42))entra(s);else if(!e.isIntersecting)s.classList.remove("in")})},{threshold:[0,.1,.2,.35,.5,.7]});secs.forEach(function(s){mira.observe(s)})}
})();
