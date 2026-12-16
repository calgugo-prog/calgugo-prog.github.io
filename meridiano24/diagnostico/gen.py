#!/usr/bin/env python3
"""Genera el Diagnóstico Meridiano en español, inglés y portugués.
Uso: cd meridiano24/diagnostico && python3 gen.py"""
import html, json, os, re, importlib, hashlib
ROOT=os.path.dirname(os.path.abspath(__file__)); M24=os.path.dirname(ROOT)
HUB="https://calgugo-prog.github.io/"; U=HUB+"meridiano24/diagnostico/"
MAIL="meridianom24@gmail.com"
E=html.escape
LANGS={"es":("Español",""),"en":("English","en/"),"pt":("Português","pt/")}
PT_APPS={"strategy","execution","data"}
def app(k,l): return f"{HUB}{k}-compass/"+{"es":"","en":"en/","pt":"pt/" if k in PT_APPS else "en/"}[l]
svg=lambda n,a="":re.sub(r"<svg ","<svg "+a+" ",open(f"{M24}/i/{n}").read(),count=1)
def V(f): return hashlib.sha1(open(f"{ROOT}/{f}","rb").read()).hexdigest()[:8]
def content(l):
    try: return importlib.import_module("c_"+l).C
    except ModuleNotFoundError: return None
def page(l,C):
    u=C["ui"]; b="" if l=="es" else "../"; url=U+LANGS[l][1]; site=b+"../"+LANGS[l][1]
    avail=[k for k in LANGS if content(k)]
    langs="".join(f'<a href="{(b+LANGS[k][1]) or "./"}" hreflang="{k}" lang="{k}" aria-label="{LANGS[k][0]}"{" aria-current=true" if k==l else ""}>{k.upper()}</a>' for k in avail)
    data=dict(C); data["base"]=b+"../"; data["mail"]=MAIL; data["appUrl"]={k:app(k,l) for k in C["apps"]}
    js=json.dumps(data,ensure_ascii=False).replace("<","\\u003c")
    ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":"Diagnóstico Meridiano","url":url,"applicationCategory":"BusinessApplication","operatingSystem":"Web","inLanguage":C["lang"],"description":C["desc"],"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":{"@type":"Organization","name":"Meridiano 24","url":HUB+"meridiano24/"}},ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{C["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(C["title"])}</title>
<meta name="description" content="{E(C["desc"])}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://cloud.umami.is; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; connect-src 'self' https://cloud.umami.is https://gateway.umami.is https://api-gateway.umami.dev; base-uri 'self'; form-action 'none'; object-src 'none'">
<link rel="canonical" href="{url}">
{"".join(f'<link rel="alternate" hreflang="{k}" href="{U}{LANGS[k][1]}">' for k in avail)}<link rel="alternate" hreflang="x-default" href="{U}">
<link rel="icon" href="{b}../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{b}../i/icono-180.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Meridiano 24"><meta property="og:title" content="{E(C["title"])}"><meta property="og:description" content="{E(C["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}og-{l}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#121212">
<link rel="preload" href="{b}../f/id500.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{b}../f/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}diag.css?v={V("diag.css")}">
<script type="application/ld+json">{ld}</script>
</head>
<body data-v="intro">
<a class="skip" href="#view">{E(u["skip"])}</a>
<header class="top"><div class="w"><a class="brand" href="{site}" aria-label="{E(u["home"])}">{svg("logo-papel.svg",'aria-hidden="true"')}<span>{E(u["kicker"])}</span></a>
<div class="langs" role="group" aria-label="Idioma · Language">{langs}</div><a class="btn" href="{site}#contacto">{E(u["r_cta_h"].split(",")[0])}</a></div></header>
<div class="prog" id="bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-label="{E(u["kicker"])}" hidden><b></b><i></i></div>
<main id="view" tabindex="-1"></main>
<p class="sr" aria-live="polite" id="live"></p>
<footer class="foot"><div class="w">{svg("logo-papel.svg",'aria-hidden="true"')}<p>{E(u["r_by"])} <a href="{site}">Meridiano 24</a> · <a href="{HUB}{LANGS[l][1]}">{E(u["r_comp"])}</a></p><p><a href="mailto:{MAIL}">{MAIL}</a></p></div></footer>
<script type="application/json" id="d">{js}</script><script src="{b}diag.js?v={V("diag.js")}" defer></script><script src="{b}um.js" defer></script>
</body>
</html>
'''
for l in LANGS:
    C=content(l)
    if not C: continue
    d=ROOT+"/"+LANGS[l][1]; os.makedirs(d,exist_ok=True)
    open(d+"index.html","w",encoding="utf-8").write(page(l,C))
um=open(f"{M24}/um.js",encoding="utf-8").read().replace('APP="meridiano24",TITLE="Meridiano 24"','APP="diagnostico",TITLE="Diagnóstico Meridiano"')
assert 'APP="diagnostico"' in um
open(ROOT+"/um.js","w",encoding="utf-8").write(um)
print("ok",[l for l in LANGS if content(l)])
