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
 if(say){clearTimeout(tm);tm=setTimeout(function(){live.textContent=L[0]+". "+L[1];if(window.cgTrack)window.cgTrack("evidencia",{nivel:k})},600)}}
lat.addEventListener("input",function(){read(true)});read(false);
/* brújula */
var rose=document.querySelector(".rose"),tabs=all("[role=tab]",rose),needle=document.querySelector(".needle"),ang=0;
function pick(i,focus){var want=i*90,d=((want-ang)%360+540)%360-180;ang+=d;needle.style.setProperty("--a",ang+"deg");
 tabs.forEach(function(t,j){var on=i===j;t.setAttribute("aria-selected",on);t.tabIndex=on?0:-1;$("p"+j).classList.toggle("on",on)});if(focus)tabs[i].focus()}
tabs.forEach(function(t,i){t.addEventListener("click",function(){pick(i)});t.addEventListener("keydown",function(e){var n={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(n){e.preventDefault();pick((i+n+4)%4,true)}else if(e.key==="Home"){e.preventDefault();pick(0,true)}else if(e.key==="End"){e.preventDefault();pick(3,true)}})});
pick(0);
/* correo con los retos marcados */
var send=$("send");
function mail(){var r=all(".retos input:checked").map(function(x){return "- "+x.value}),b=[D.b[0],""];if(r.length)b.push(D.b[1],r.join("\r\n"),"");b.push(D.b[2],"","",D.b[3]);
 send.href="mailto:"+D.mail+"?subject="+encodeURIComponent(D.subj)+"&body="+encodeURIComponent(b.join("\r\n"))}
all(".retos input").forEach(function(x){x.addEventListener("change",mail)});mail();
var cp=$("copy"),ct;
cp.addEventListener("click",function(){function ok(){cp.textContent=D.copied;$("cst").textContent=D.copied;clearTimeout(ct);ct=setTimeout(function(){cp.textContent=D.copy;$("cst").textContent=""},2500)}
 function sel(){var n=document.querySelector(".or").firstChild,r=document.createRange();r.selectNodeContents(n);var s=getSelection();s.removeAllRanges();s.addRange(r)}
 if(navigator.clipboard)navigator.clipboard.writeText(D.mail).then(ok,sel);else sel()});
})();
