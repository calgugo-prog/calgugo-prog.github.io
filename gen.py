# Genera la página que presenta las apps Compass (ES en / y EN en /en/).
# Para agregar una app nueva: añade un elemento a APPS con sus textos, colores, enlaces e imágenes.
import html, json, os
U = "https://calgugo-prog.github.io/"
E = html.escape

QUIZ={"es": {"fab": "Haz el test", "fabs": "¿Qué app usar primero?", "title": "¿Por dónde empiezo?", "sub": "4 preguntas, 30 segundos. Te decimos qué app usar primero y en qué orden seguir.", "of": "de", "back": "Atrás", "close": "Cerrar", "restart": "Volver a hacer el test", "open": "Abrir", "pathh": "Tu camino recomendado", "first": "Empieza por", "qs": [["¿Qué describe mejor tu situación hoy?", [["Necesito decidir hacia dónde ir o cómo competir", "sc"], ["No tengo claro qué necesitan mis clientes o usuarios", "rc"], ["Tengo datos, pero no sé qué me dicen", "dc"], ["Ya sabemos qué hacer, pero no logramos ejecutarlo", "ec"]]], ["¿Qué pregunta te urge responder?", [["¿Dónde jugamos y cómo ganamos?", "sc"], ["¿Por qué la gente hace lo que hace?", "rc"], ["¿Cuánto, cuántos y si un cambio funcionó?", "dc"], ["¿Qué va primero y cómo lo cumplimos?", "ec"]]], ["¿Con qué cuentas hoy?", [["Ideas, competidores y un mercado por entender", "sc"], ["Acceso a clientes, usuarios o equipos", "rc"], ["Una base de datos, encuestas o un CSV", "dc"], ["Una lista larga de proyectos y metas", "ec"]]], ["¿Qué te gustaría llevarte?", [["Un plan estratégico en una página", "sc"], ["Insights validados con personas", "rc"], ["Un análisis confiable y fácil de presentar", "dc"], ["Un portafolio priorizado con OKRs y seguimiento", "ec"]]]], "why": {"sc": "Primero hay que elegir el rumbo: con quién compites, qué tan grande es tu mercado y dónde vas a jugar.", "rc": "Antes de decidir, entiende a las personas: qué viven, qué necesitan y por qué.", "dc": "Tus datos ya tienen respuestas: elige el método correcto y evita conclusiones engañosas.", "ec": "Ya sabes qué hacer; ahora prioriza, conviértelo en OKRs y da seguimiento hasta medir el valor."}}, "en": {"fab": "Take the test", "fabs": "Which app first?", "title": "Where do I start?", "sub": "4 questions, 30 seconds. We'll tell you which app to use first and what order to follow.", "of": "of", "back": "Back", "close": "Close", "restart": "Take the test again", "open": "Open", "pathh": "Your recommended path", "first": "Start with", "qs": [["What best describes your situation today?", [["I need to decide where to go or how to compete", "sc"], ["I'm not sure what my customers or users need", "rc"], ["I have data, but I don't know what it says", "dc"], ["We know what to do, but we can't get it done", "ec"]]], ["Which question do you most need to answer?", [["Where do we play and how do we win?", "sc"], ["Why do people do what they do?", "rc"], ["How much, how many, and did a change work?", "dc"], ["What goes first and how do we deliver it?", "ec"]]], ["What do you have today?", [["Ideas, competitors and a market to understand", "sc"], ["Access to customers, users or teams", "rc"], ["A database, surveys or a CSV", "dc"], ["A long list of projects and goals", "ec"]]], ["What would you like to walk away with?", [["A one-page strategic plan", "sc"], ["Insights validated with people", "rc"], ["A reliable analysis that's easy to present", "dc"], ["A prioritized portfolio with OKRs and tracking", "ec"]]]], "why": {"sc": "First, choose the direction: who you compete with, how big your market is and where you'll play.", "rc": "Before deciding, understand people: what they experience, what they need and why.", "dc": "Your data already has answers: pick the right method and avoid misleading conclusions.", "ec": "You know what to do; now prioritize, turn it into OKRs and track it until value is measured."}}}
APPS = [
 {"id":"sc","name":"Strategy Compass","icon":"img/sc-icon.png","a":"#FF8A80","b":"#D7263D","bg":"#FFF0EE","bgd":"#24080D","ink":"#A4133C","inkd":"#FFB3B0",
  "web":U+"strategy-compass/","en":U+"strategy-compass/en/","claude":"https://claude.ai/artifact/LUCaNyLbgWD8o2b1bVVdLW","gh":"https://github.com/calgugo-prog/strategy-compass",
  "shots":{"es":["img/sc-home-es.webp","img/sc-plan-es.webp"],"en":["img/sc-home-en.webp","img/sc-plan-en.webp"]},
  "tag":{"es":"Tu brújula para decidir hacia dónde ir","en":"Your compass to decide where to go"},
  "desc":{"es":"Haz un benchmark competitivo en 3 pasos, mide tu mercado, lee el entorno y convierte todo en elecciones estratégicas y un plan en una página listo para presentar.",
          "en":"Build a competitive benchmark in 3 steps, measure your market, read the environment and turn it all into strategic choices and a one-page plan ready to present."},
  "stats":[("15",{"es":"tipos de benchmark","en":"benchmark types"}),("34",{"es":"tendencias","en":"trends"}),("26",{"es":"marcos estratégicos","en":"strategy frameworks"}),("18",{"es":"modelos de negocio","en":"business models"})],
  "str":{"es":["Benchmark de cualquier tipo, local, glocal o global, por tamaño y crecimiento","Participación de mercado, HHI, TAM/SAM/SOM, crecimiento, GE-McKinsey y BCG","Radar de tendencias, incertidumbres críticas y escenarios de futuro","PESTEL, 5 fuerzas y FODA con estrategias TOWS","Elecciones Playing to Win, modelo de negocio y economía unitaria","Plan estratégico descargable y propuesta experta en 5 horas"],
         "en":["Any type of benchmark, local, glocal or global, by size and growth","Market share, HHI, TAM/SAM/SOM, growth, GE-McKinsey and BCG","Trend radar, critical uncertainties and future scenarios","PESTEL, 5 forces and SWOT with TOWS strategies","Playing to Win choices, business model and unit economics","A downloadable strategic plan and an expert proposal within 5 hours"]},
  "for":{"es":["Líderes y directivos","Estrategia y negocio","Product managers","Emprendedores","Consultores"],"en":["Leaders and executives","Strategy and business","Product managers","Founders","Consultants"]},
  "q":{"es":"¿Hacia dónde vamos y cómo ganamos?","en":"Where are we going, and how do we win?"},"dir":{"es":"Norte","en":"North"}},
 {"id":"rc","name":"Research Compass","icon":"img/rc-icon.png","a":"#FFC629","b":"#7429D6","bg":"#FFF6D6","bgd":"#241C05","ink":"#5B1FB3","inkd":"#C9B5FF",
  "web":U+"research-compass/","en":U+"research-compass/en/","claude":"https://claude.ai/artifact/SqYhK6Fuv1dQ2QQZJDeoJt","gh":"https://github.com/calgugo-prog/research-compass",
  "shots":{"es":["img/rc-home-es.webp","img/rc-research-es.webp"],"en":["img/rc-home-en.webp","img/rc-research-en.webp"]},
  "tag":{"es":"Tu guía de UX research, de la idea al insight","en":"Your UX research guide, from idea to insight"},
  "desc":{"es":"Elige la etapa de tu producto, responde 3 preguntas y recibe métodos cualitativos y cuantitativos con su paso a paso. Para entender a las personas que usan tu producto y decidir con evidencia.",
          "en":"Pick your product's stage, answer 3 questions and get qualitative and quantitative methods with step-by-step guides. To understand the people who use your product and decide with evidence."},
  "stats":[("37",{"es":"métodos cuali y cuanti","en":"qual and quant methods"}),("9",{"es":"encuestas estándar","en":"standard surveys"}),("36",{"es":"teorías","en":"theories"}),("31",{"es":"herramientas","en":"tools"})],
  "str":{"es":["Recomienda métodos según la etapa del producto: antes, durante o después","Brief por rol, calculadora de muestra y costos, y reclutamiento con agenda","Sondeos rápidos y encuestas estándar: NPS, CSAT, CES, SUS y más","Analiza transcripciones y convierte hallazgos en insights","Audita pantallas con heurísticas de Nielsen y leyes de UX, compara ideas A/B y aprende jugando","Revisa preguntas sesgadas y califica la severidad de problemas","Ruta para líderes: cuenta tu reto y pide una propuesta en 24 horas"],
         "en":["Recommends methods by product stage: before, during or after","Brief by role, sample and cost calculators, and recruiting with a schedule","Quick polls and standard surveys: NPS, CSAT, CES, SUS and more","Analyzes transcripts and turns findings into insights","Audits screens with Nielsen heuristics and UX laws, compares A/B ideas and lets you learn by playing","Checks for leading questions and rates issue severity","A path for leaders: share your challenge and get a proposal in 24 hours"]},
  "for":{"es":["UX researchers","Diseño","Product managers","Líderes y emprendedores","Estudiantes"],"en":["UX researchers","Designers","Product managers","Leaders and founders","Students"]},
  "q":{"es":"¿Qué necesitan las personas y por qué?","en":"What do people need, and why?"},"dir":{"es":"Este","en":"East"}},
 {"id":"dc","name":"Data Compass","icon":"img/dc-icon.png","a":"#22D3EE","b":"#2F5BFF","bg":"#EAF0FF","bgd":"#0B1633","ink":"#1D3FD6","inkd":"#A9BEFF",
  "web":U+"data-compass/","en":U+"data-compass/en/","claude":"https://claude.ai/artifact/9E2j2PDQpx9BPHyGkFWDRh","gh":"https://github.com/calgugo-prog/data-compass",
  "shots":{"es":["img/dc-home-es.webp","img/dc-graf-es.webp"],"en":["img/dc-home-en.webp","img/dc-graf-en.webp"]},
  "tag":{"es":"Tu guía de análisis de datos, de la pregunta a la decisión","en":"Your data analysis guide, from question to decision"},
  "desc":{"es":"Elige qué quieres lograr y qué datos tienes, y recibe el método correcto con sus supuestos, su paso a paso y los sesgos a vigilar. Para analizar, pedir y presentar análisis de datos sin engañarte.",
          "en":"Choose what you want to achieve and what data you have, and get the right method with its assumptions, step by step and the biases to watch. To analyze, request and present data analysis without fooling yourself."},
  "stats":[("36",{"es":"métodos de análisis","en":"analysis methods"}),("44",{"es":"sesgos y trampas","en":"biases and traps"}),("8",{"es":"calculadoras","en":"calculators"}),("35",{"es":"teorías y marcos","en":"theories and frameworks"})],
  "str":{"es":["Recomienda el método según tu objetivo, tus datos y el tiempo que tienes","Ruta de 8 fases con listas de verificación y plantillas descargables","Calculadoras de muestra, pruebas A/B, correlación, NPS y más","Perfila tu CSV: faltantes, duplicados, atípicos y alertas, sin subirlo","Revisa tu conclusión contra 44 sesgos y aprende a presentar resultados","Ruta para líderes: arma tu solicitud y recibe una propuesta en 5 horas"],
         "en":["Recommends the method by your goal, your data and the time you have","An 8-phase route with checklists and downloadable templates","Calculators for sample size, A/B tests, correlation, NPS and more","Profiles your CSV: missing values, duplicates, outliers and alerts, without uploading it","Checks your conclusion against 44 biases and teaches you to present results","A path for leaders: build your request and get a proposal in 5 hours"]},
  "for":{"es":["Analistas de datos","Product managers","Marketing y negocio","Líderes y emprendedores","Estudiantes"],"en":["Data analysts","Product managers","Marketing and business","Leaders and founders","Students"]},
  "q":{"es":"¿Qué dicen los números y qué hacemos con ellos?","en":"What do the numbers say, and what do we do about it?"},"dir":{"es":"Oeste","en":"West"}},
 {"id":"ec","name":"Execution Compass","icon":"img/ec-icon.png","a":"#C5F04A","b":"#0E9F6E","bg":"#EEFBE8","bgd":"#07190F","ink":"#05734B","inkd":"#9CF2C4",
  "web":U+"execution-compass/","en":U+"execution-compass/en/","claude":"https://claude.ai/artifact/QZt9HJ4DMJGewgXB4Ntksi","gh":"https://github.com/calgugo-prog/execution-compass","adv":{"name":"Johana Mora Fonseca","img":"img/johana.jpg","li":"https://www.linkedin.com/in/johana-mora-fonseca-94702221/","role":{"es":"Asesora en estrategia, agilidad y ejecución · 15+ años en banca, fintech y startups","en":"Strategy, agility and execution advisor · 15+ years in banking, fintech and startups"},"cta":{"es":"Pide asesoría desde la app: te responde de inmediato.","en":"Request advice from the app: she replies right away."}},
  "shots":{"es":["img/ec-home-es.webp","img/ec-prio-es.webp"],"en":["img/ec-home-en.webp","img/ec-prio-en.webp"]},
  "tag":{"es":"Tu brújula para hacer realidad lo que se decidió","en":"Your compass to make what was decided happen"},
  "desc":{"es":"Prioriza tu portafolio con criterios claros, conviértelo en OKRs y sigue la ejecución trimestre a trimestre. Con la metodología de Johana Mora Fonseca: una sola agenda, OKRs que se miden y un Radar quincenal que destraba.",
          "en":"Prioritize your portfolio with clear criteria, turn it into OKRs and track execution quarter by quarter. With Johana Mora Fonseca's methodology: one agenda, OKRs that get measured and a biweekly Radar that unblocks."},
  "stats":[("7",{"es":"sesiones por trimestre","en":"sessions per quarter"}),("22",{"es":"marcos y métodos","en":"frameworks and methods"}),("10",{"es":"tendencias","en":"trends"}),("6",{"es":"métricas de performance de equipos","en":"team performance metrics"})],
  "str":{"es":["Modelo Operativo: flujos de valor, equipos, roles, cadencia y tablero de performance","Una sola agenda de portafolio con ficha de iniciativa y caso de negocio","Priorización máx–mín con pesos que tú ajustas y línea de corte por capacidad","OKRs en cascada con revisión de calidad en vivo y check-ins","Radar de Iniciativas quincenal con semáforo calculado y minuta","Calendario por trimestre y descargas en Word, Excel o PDF"],
         "en":["Operating Model: value streams, teams, roles, cadence and a performance dashboard","One portfolio agenda with initiative briefs and business cases","Min–max prioritization with weights you adjust and a capacity cut line","Cascading OKRs with live quality review and check-ins","Biweekly Initiative Radar with calculated traffic lights and minutes","Quarterly calendar and Word, Excel or PDF downloads"]},
  "for":{"es":["Líderes y directivos","Oficinas de estrategia y PMO","Product managers y POs","Finanzas y planeación","Agile coaches y consultores"],"en":["Leaders and executives","Strategy offices and PMOs","Product managers and POs","Finance and planning","Agile coaches and consultants"]},
  "q":{"es":"¿Cómo lo hacemos realidad?","en":"How do we make it happen?"},"dir":{"es":"Sur","en":"South"}},
]

T = {
 "es": dict(lang="es",title="Compass by Meridiano 24 · Herramientas para decidir con evidencia",
  desc="Apps gratuitas de Meridiano 24 para decidir con evidencia: Strategy Compass (estrategia y mercado), Research Compass (personas), Data Compass (datos) y Execution Compass (ejecución). En español e inglés, instalables y privadas.",
  nav=["La brújula","Apps","¿Cuál uso?","Sobre mí"],other="English",otherhref="en/",
  h1="Herramientas para decidir con evidencia",
  sub="Una familia de apps gratuitas que funciona como una brújula: elige el rumbo, entiende a las personas, lee los datos y llévalo a la práctica. Te dicen qué hacer, cómo hacerlo y en qué fijarte para no engañarte.",
  open="Abrir",english="Versión en inglés",claude="Con IA en Claude",gh="Código",forw="Ideal para",ask="Responde",
  apps="Las apps",which="¿Cuál uso?",whichsub="Las buenas decisiones usan las cuatro direcciones: el rumbo estratégico, lo que sienten las personas, lo que dicen los datos y cómo se ejecuta.",
  rows=[("Tengo muchos proyectos y no sé cuál va primero","ec"),("Quiero OKRs que sí se midan y bajen a los equipos","ec"),("Necesito un seguimiento que destrabe, no solo que reporte","ec"),("Quiero entender por qué la gente hace lo que hace","rc"),("Quiero saber cuánto, cuántos y si un cambio funcionó","dc"),("Voy a entrevistar o a hacer una prueba de usabilidad","rc"),("Tengo una base de datos o un CSV y no sé por dónde empezar","dc"),("Necesito una encuesta estándar como NPS, CSAT o SUS","rc"),("Necesito una prueba A/B, un pronóstico o una segmentación","dc"),("Quiero compararme con mi competencia","sc"),("Necesito saber mi participación o el tamaño de mi mercado","sc"),("Quiero un plan estratégico o probar mi modelo de negocio","sc"),("Quiero pedirle un estudio a alguien y que salga bien planteado","all"),("Tengo que presentar hallazgos a dirección","all")],
  both="Las dos",common="Lo que tienen en común",
  feats=[("Gratis","Sin cuenta, sin anuncios y sin letra chica."),("Privadas","Lo que escribes se queda en tu dispositivo."),("Instalables","En tu celular o computadora, y funcionan sin internet."),("Español e inglés","Cambia de idioma con un toque."),("Con un test que te guía","Cuatro preguntas te dicen por cuál empezar."),("Hechas por un investigador","Con métodos, fuentes y criterios de la práctica real.")],
  soon="¿Qué sigue?",compass="La brújula Compass",cards=[("c1","sc-icon.png","Participación de mercado","8.4 %","▲ +0.7 pp vs. año anterior"),("c2","rc-icon.png","Insight validado","5 de 6","personas tuvieron el mismo problema"),("c3","dc-icon.png","Prueba A/B","+12 %","conversión · significativa"),("c4","ec-icon.png","Radar de Iniciativas","3 de 4","iniciativas en verde")],compasssub="Cada app es un punto cardinal. Juntas te llevan de la pregunta a la acción.",southn="Execution",southq="¿Cómo lo hacemos realidad?",southd="Priorizar y ejecutar. En construcción: es una sorpresa.",here="Abrir",story="Toda decisión importante necesita cuatro cosas: saber hacia dónde vas, entender a las personas, leer los datos y llevarlo a la práctica. Por eso Compass es una brújula.",soontxt="La brújula está completa: Norte, Este, Oeste y Sur. Si hay una herramienta que te gustaría tener, cuéntamelo.",soonbtn="Proponer una app",
  about="Sobre mí",abouttxt="Soy científico social (Ciencia Política y Sociología) y Data & UX Research Lead. Llevo más de 8 años convirtiendo datos cuantitativos e insights cualitativos en decisiones de producto y de negocio en seguros, fintech, salud, retail y servicios B2B. Creo estas apps para que más equipos decidan con evidencia.",
  li="LinkedIn",port="Portafolio",foot="© 2026 Carlos Gutiérrez. Todos los derechos reservados.",
  shotalt="Captura de pantalla de"),
 "en": dict(lang="en",title="Compass by Meridiano 24 · Tools to decide with evidence",
  desc="Free apps by Meridiano 24 to decide with evidence: Strategy Compass (strategy and market), Research Compass (people), Data Compass (data) and Execution Compass (execution). In English and Spanish, installable and private.",
  nav=["The compass","Apps","Which one?","About me"],other="Español",otherhref="../",
  h1="Tools to decide with evidence",
  sub="A family of free apps that works like a compass: set the direction, understand people, read the data and put it into practice. They tell you what to do, how to do it and what to watch so you don't fool yourself.",
  open="Open",english="Versión en español",claude="With AI in Claude",gh="Code",forw="Ideal for",ask="Answers",
  apps="The apps",which="Which one should I use?",whichsub="Good decisions use all four directions: the strategic course, what people feel, what the data says and how it gets done.",
  rows=[("I have too many projects and don't know which goes first","ec"),("I want OKRs that actually get measured and reach the teams","ec"),("I need tracking that unblocks, not just reports","ec"),("I want to understand why people do what they do","rc"),("I want to know how much, how many and whether a change worked","dc"),("I'm going to run interviews or a usability test","rc"),("I have a database or a CSV and don't know where to start","dc"),("I need a standard survey like NPS, CSAT or SUS","rc"),("I need an A/B test, a forecast or a segmentation","dc"),("I want to compare myself with my competitors","sc"),("I need my market share or market size","sc"),("I want a strategic plan or to test my business model","sc"),("I want to ask someone for a study and frame it well","all"),("I have to present findings to leadership","all")],
  both="Both",common="What they have in common",
  feats=[("Free","No account, no ads and no fine print."),("Private","What you write stays on your device."),("Installable","On your phone or computer, and they work offline."),("English and Spanish","Switch language with one tap."),("With a test to guide you","Four questions tell you which one to start with."),("Made by a researcher","With methods, sources and criteria from real practice.")],
  soon="What's next?",compass="The Compass family",cards=[("c1","sc-icon.png","Market share","8.4%","▲ +0.7 pp vs. last year"),("c2","rc-icon.png","Validated insight","5 of 6","people had the same problem"),("c3","dc-icon.png","A/B test","+12%","conversion · significant"),("c4","ec-icon.png","Initiative Radar","3 of 4","initiatives on track")],compasssub="Each app is a cardinal point. Together they take you from question to action.",southn="Execution",southq="How do we make it happen?",southd="Prioritize and execute. Under construction: it's a surprise.",here="Open",story="Every important decision needs four things: knowing where you're going, understanding people, reading the data and putting it into practice. That's why Compass is a compass.",soontxt="The compass is complete: North, East, West and South. If there's a tool you'd like to have, tell me.",soonbtn="Suggest an app",
  about="About me",abouttxt="I'm a social scientist (Political Science and Sociology) and Data & UX Research Lead. For 8+ years I've turned quantitative data and qualitative insights into product and business decisions in insurance, fintech, health, retail and B2B services. I build these apps so more teams can decide with evidence.",
  li="LinkedIn",port="Portfolio",foot="© 2026 Carlos Gutiérrez. All rights reserved.",
  shotalt="Screenshot of"),
}

# ---- portugués (pt-BR): se traduce a partir del español con i18n/hub_pt.json ----
PTM=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'i18n/hub_pt.json'),encoding='utf-8'))
PT_APPS={"ec","sc","dc"}  # apps que ya tienen versión en portugués; las demás enlazan a su versión en inglés
def _tr(x):
    if isinstance(x,str): return PTM.get(x,x)
    if isinstance(x,list): return [_tr(y) for y in x]
    if isinstance(x,tuple): return tuple(_tr(y) for y in x)
    if isinstance(x,dict): return {k:_tr(v) for k,v in x.items()}
    return x
for a in APPS:
    for k,v in list(a.items()):
        if isinstance(v,dict) and "es" in v and "en" in v and k!="shots": v["pt"]=_tr(v["es"])
    a["stats"]=[(n,dict(d,pt=_tr(d["es"]))) for n,d in a["stats"]]
    if a.get("adv"):
        for k in ("role","cta"): a["adv"][k]["pt"]=_tr(a["adv"][k]["es"])
    a["pt"]=a["web"]+"pt/" if a["id"] in PT_APPS else a["en"]
    a["shots"]["pt"]=[x.replace("-es.webp","-pt.webp") for x in a["shots"]["es"]] if a["id"] in PT_APPS else a["shots"]["en"]
QUIZ["pt"]=_tr(QUIZ["es"])
T["pt"]=_tr(T["es"]);T["pt"]["lang"]="pt-BR"
def URL(a,l): return a["web"] if l=="es" else a["en"] if l=="en" else a["pt"]
def HOMEIMG(i,l): return f"img/{i}-home-{l if (l!='pt' or i in PT_APPS) else 'en'}.webp"
LN={"es":("Español",""),"en":("English","en/"),"pt":("Português","pt/")}
GLOBE='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
LI="https://www.linkedin.com/in/calgugo/";PORT="https://www.notion.so/42962184f80281bf9b10ff6417ad637f"
CHECK='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>'
ARROW='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
MARK='<svg viewBox="0 0 48 48" width="36" height="36" aria-hidden="true"><rect width="48" height="48" rx="12" fill="currentColor"/><circle cx="24" cy="24" r="13" fill="none" stroke="var(--bg)" stroke-width="3"/><path d="M24 15.5l3.4 8.5H20.6z" fill="var(--bg)"/><path d="M24 32.5l3.4-8.5H20.6z" fill="var(--bg)" opacity=".45"/><circle cx="24" cy="11" r="4.6" fill="#E5383B" stroke="currentColor" stroke-width="1.6"/><circle cx="37" cy="24" r="4.6" fill="#FFC629" stroke="currentColor" stroke-width="1.6"/><circle cx="11" cy="24" r="4.6" fill="#22D3EE" stroke="currentColor" stroke-width="1.6"/><circle cx="24" cy="37" r="4.6" fill="#C5F04A" stroke="currentColor" stroke-width="1.6"/></svg>'
FI=['<path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>','<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>','<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>','<path d="M4 5h8M8 3v2M5 9c1.5 3 4 5 7 6M11 5c-1 4-3 7-6 9M13 21l4-10 4 10M14.5 18h5"/>','<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>','<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>']
ic=lambda p:f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

CSS = r'''
/* test flotante */
.qfab{position:fixed;right:max(16px,2vw);bottom:max(18px,3vh);z-index:40;display:flex;align-items:center;gap:12px;padding:10px 20px 10px 10px;border-radius:999px;border:0;cursor:pointer;color:#fff;font:700 16px/1.15 "Inter Tight",Inter,sans-serif;text-align:left;background:linear-gradient(135deg,#1c1c24,#0b0b10);box-shadow:0 14px 36px rgb(0 0 0/.35),0 0 0 1px rgb(255 255 255/.12) inset;transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .2s;will-change:transform}
.qfab:hover{box-shadow:0 18px 44px rgb(0 0 0/.42),0 0 0 2px #C5F04A inset}.qfab:focus-visible{outline:3px solid #C5F04A;outline-offset:3px}
.qfab small{display:block;font:600 12px Inter,sans-serif;opacity:.7}
.qdial{width:48px;height:48px;flex:none;border-radius:50%;position:relative;background:conic-gradient(#E5383B 0 25%,#FFC629 0 50%,#C5F04A 0 75%,#22D3EE 0);padding:3px}
.qdial i{position:absolute;inset:3px;border-radius:50%;background:#0b0b10;display:grid;place-items:center}
.qdial svg{width:30px;height:30px;transition:transform .25s ease-out}
.qfab .qdot{position:absolute;top:-4px;right:-4px;width:14px;height:14px;border-radius:50%;background:#C5F04A;box-shadow:0 0 0 3px var(--bg)}
@media(prefers-reduced-motion:no-preference){.qfab .qdot{animation:qp 2.2s ease-in-out infinite}}@keyframes qp{50%{transform:scale(1.35);opacity:.6}}
@media(max-width:600px){.qfab{padding:8px 16px 8px 8px;font-size:14.5px}.qdial{width:42px;height:42px}.qdial svg{width:26px;height:26px}}
.qov{position:fixed;inset:0;z-index:80;background:rgb(5 5 8/.55);backdrop-filter:blur(6px);display:grid;place-items:center;padding:12px}
.qov[hidden]{display:none}
.qbox{width:min(620px,100%);max-height:92vh;overflow:auto;background:var(--bg);color:var(--ink);border-radius:28px;box-shadow:0 30px 80px rgb(0 0 0/.4)}
.qhd{position:relative;padding:22px 24px 18px;color:#fff;background:radial-gradient(120% 140% at 100% 0%,#2a2a36 0%,#0b0b10 70%)}
.qhd h2{font-size:clamp(24px,4vw,30px);color:#fff;margin:6px 0 4px}.qhd p{color:#c9c9d3;font-size:15px;margin:0}
.qx{position:absolute;top:14px;right:14px;width:44px;height:44px;border-radius:50%;border:0;background:rgb(255 255 255/.12);color:#fff;cursor:pointer;font-size:22px;line-height:1}
.qx:hover{background:rgb(255 255 255/.22)}
.qprog{display:flex;gap:6px;margin-top:14px}.qprog i{flex:1;height:5px;border-radius:3px;background:rgb(255 255 255/.18)}.qprog i.on{background:#C5F04A}
.qbd{padding:22px 24px 24px;display:grid;gap:12px}
.qq{font:700 20px/1.25 "Inter Tight",Inter,sans-serif;margin:0 0 4px}
.qo{display:flex;gap:12px;align-items:center;width:100%;min-height:58px;padding:12px 16px;border-radius:16px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);font:500 16px/1.3 Inter,sans-serif;text-align:left;cursor:pointer;transition:border-color .15s,transform .15s}
.qo:hover{border-color:var(--ink);transform:translateY(-1px)}.qo:focus-visible{outline:3px solid #22D3EE;outline-offset:2px}
.qo .k{width:30px;height:30px;flex:none;border-radius:9px;background:var(--surf);display:grid;place-items:center;font:700 14px Inter,sans-serif;color:var(--mute)}
.qnav{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:4px}.qlink{background:none;border:0;color:var(--mute);font:600 15px Inter,sans-serif;cursor:pointer;padding:10px 0;text-decoration:underline;text-underline-offset:3px;justify-self:start}
.qres{display:grid;gap:14px}.qwin{display:flex;gap:16px;align-items:center;padding:18px;border-radius:20px;background:var(--abg);border:1px solid var(--line)}
.qwin img{width:72px;height:72px;flex:none;border-radius:18px;box-shadow:0 8px 20px rgb(0 0 0/.18)}.qwin b{font:700 24px/1.1 "Inter Tight",Inter,sans-serif;display:block}.qwin span{color:var(--aink);font-weight:700;font-size:14px}
.qwhy{font-size:16px;color:var(--ink);margin:0}
.qpath{list-style:none;margin:0;padding:0;display:grid;gap:8px;counter-reset:q}.qpath li{display:flex;gap:12px;align-items:center;padding:10px 12px;border-radius:14px;background:var(--surf);font-size:15px}
.qpath li::before{counter-increment:q;content:counter(q);width:26px;height:26px;flex:none;border-radius:50%;background:var(--ink);color:var(--bg);display:grid;place-items:center;font:700 13px Inter,sans-serif}
.qpath img{width:32px;height:32px;flex:none;border-radius:9px}.qpath b{display:block}.qpath small{color:var(--mute)}
.qacts{display:flex;flex-wrap:wrap;gap:10px}

/* VOICE confident, warm, plain: a researcher showing his own tools
   IDEA a small studio shelf where each instrument keeps its own colors
   PICTURE the two apps as real phones, tilted over their color fields
   COLOUR white or near-black ground; each app brings its pair (sun+violet, cyan+cobalt)
   TYPE Inter Tight 700 display + Inter text; LAYOUT hero, one full band per app, compare table, shared virtues, about */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0a0a0c);--ink:light-dark(#0b0b10,#f4f4f6);--mute:light-dark(#5c5c66,#a4a4ae);--surf:light-dark(#f4f4f6,#16161a);--line:light-dark(#e6e6ea,#26262c);--card:light-dark(#ffffff,#111114)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:80px;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Inter,system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Inter Tight",Inter,system-ui,sans-serif;letter-spacing:-.025em;line-height:1.05;margin:0;text-wrap:balance}
h1{font-size:clamp(40px,6.4vw,72px)}h2{font-size:clamp(30px,4vw,46px)}h3{font-size:22px}
p{margin:0}a{color:inherit}
.w{max-width:1240px;margin:0 auto;padding:0 max(5vw,18px)}
.top{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.top .w{display:flex;align-items:center;gap:18px;min-height:68px}
.brand{display:flex;align-items:center;gap:10px;font:700 20px "Inter Tight",Inter,sans-serif;text-decoration:none;margin-right:auto;letter-spacing:-.02em}
.nav{display:flex;gap:4px}.nav a{text-decoration:none;font-weight:600;font-size:15px;padding:10px 14px;border-radius:999px;color:var(--mute)}.nav a:hover{background:var(--surf);color:var(--ink)}
.lang{font-weight:700;font-size:14px;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:9px 14px;min-height:44px;display:inline-flex;align-items:center;gap:8px}.lang svg{color:var(--mute)}.lang:hover{border-color:var(--ink)}.langs{display:inline-flex;align-items:center;gap:6px}.langs>svg{color:var(--mute);flex:none}.langs .lang{padding:9px 12px}@media(max-width:520px){.langs>svg{display:none}.langs .lang{padding:8px 10px;font-size:13px}}
@media(max-width:720px){.nav{display:none}}
.hero{padding:clamp(40px,7vw,96px) 0 clamp(30px,5vw,60px)}
.hero .w{display:grid;gap:40px;align-items:center}
@media(min-width:960px){.hero .w{grid-template-columns:minmax(0,1.05fr) minmax(0,1fr)}}
.kick{font-weight:600;color:var(--mute);font-size:15px;margin-bottom:16px;display:flex;gap:8px;align-items:center}
.kick i{width:10px;height:10px;border-radius:50%;display:inline-block}
.sub{font-size:clamp(18px,2vw,21px);color:var(--mute);max-width:56ch;margin-top:22px}
.ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:52px;padding:0 22px;border-radius:999px;font-weight:700;text-decoration:none;border:1.5px solid var(--line);background:var(--card);font-size:16px;white-space:nowrap}
.btn img{width:28px;height:28px;flex:none;aspect-ratio:1/1;border-radius:8px}
.btn:hover{border-color:var(--ink)}
.btn.p{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.stage{position:relative}
.cn{transition:transform .2s;transform-box:fill-box;transform-origin:center}a:hover .cn,a:focus-visible .cn{transform:scale(1.06)}
.blob{position:absolute;border-radius:50%;filter:saturate(1.1)}
.ph{position:absolute;width:min(250px,42%);border-radius:34px;border:8px solid #0b0b10;overflow:hidden;box-shadow:0 30px 60px rgb(0 0 0/.25),0 4px 10px rgb(0 0 0/.15);background:#fff}
.ph img{display:block;width:100%;height:auto}
.st1{left:6%;top:30px;transform:rotate(-5deg)}.st2{right:6%;top:80px;transform:rotate(5deg)}
@media(max-width:600px){.ph{width:46%}}
.band{padding:clamp(48px,7vw,96px) 0;background:var(--abg)}
.band .w{display:grid;gap:44px;align-items:center}
@media(min-width:960px){.band .w{grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr)}.band.r .w{grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}.band.r .w>.pics{order:-1}}
.ah{display:flex;align-items:center;gap:16px;margin-bottom:18px}.ah img{width:64px;height:64px;flex:none;aspect-ratio:1/1;object-fit:cover;border-radius:16px;box-shadow:0 8px 20px rgb(0 0 0/.18)}.ah>div{min-width:0}.ah h2{text-wrap:balance}
.ah span{display:block;color:var(--aink);font-weight:700;font-size:15px}
.band h2{font-size:clamp(32px,4.4vw,50px)}
.lead{font-size:19px;margin-top:16px;max-width:60ch}
.q{display:inline-block;margin-top:18px;font-weight:700;color:var(--aink);background:var(--card);border-radius:14px;padding:10px 14px;border:1px solid var(--line)}
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:28px}
@media(max-width:560px){.stats{grid-template-columns:repeat(2,minmax(0,1fr))}}
.stats div{background:var(--card);border-radius:18px;padding:14px 16px;border:1px solid var(--line)}
.stats b{display:block;font:700 34px/1 "Inter Tight",Inter,sans-serif;letter-spacing:-.03em;color:var(--aink)}
.stats span{font-size:14px;color:var(--mute)}
.str{list-style:none;padding:0;margin:26px 0 0;display:grid;gap:10px 22px}
@media(min-width:700px){.str{grid-template-columns:1fr 1fr}}
.str li{display:flex;gap:10px;align-items:flex-start;font-size:16px;line-height:1.45}
.str li svg{flex:none;color:#fff;background:var(--ab);border-radius:50%;padding:3px;width:22px;height:22px;margin-top:1px}
.for{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px;align-items:center}.for b{font-size:14px;margin-right:4px}
.for span{font-size:14px;font-weight:600;padding:6px 12px;border-radius:999px;background:var(--card);border:1px solid var(--line)}
.links{display:flex;flex-wrap:wrap;gap:10px;margin-top:30px}
.links .p{background:var(--ab);border-color:var(--ab);color:#fff}
.pics{position:relative;min-height:520px}
.pics .ph{width:min(240px,48%)}.pics .a1{left:2%;top:10px;transform:rotate(-4deg)}.pics .a2{right:2%;top:70px;transform:rotate(4deg)}
@media(max-width:600px){.pics{min-height:400px}}
.sec{padding:clamp(56px,7vw,100px) 0}
.sec .hd{max-width:720px;margin-bottom:30px}.sec .hd p{color:var(--mute);font-size:19px;margin-top:12px}
.tbl{width:100%;border-collapse:collapse;font-size:16px}
.tbl th,.tbl td{padding:14px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}
.tbl thead th{font-size:14px;color:var(--mute);font-weight:600}
.tbl td.c{text-align:center;width:130px}
.dot{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;color:#fff}
.dot.no{background:none;color:var(--mute)}
@media(max-width:600px){.tbl td.c{width:72px}.tbl{font-size:15px}.tbl th,.tbl td{padding:12px 6px}}
.feats{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr))}
.feat{background:var(--surf);border-radius:22px;padding:22px;display:grid;gap:8px;align-content:start}
.feat .fi{width:48px;height:48px;border-radius:14px;display:grid;place-items:center;background:var(--card);border:1px solid var(--line)}
.feat h3{font-size:20px}.feat p{color:var(--mute);font-size:16px}
.adv{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:20px 0 4px;padding:14px 16px;border-radius:20px;background:light-dark(#fff,#0f1a14);border:1px solid var(--line)}.adv img{width:64px;height:64px;flex:none;aspect-ratio:1/1;border-radius:50%;object-fit:cover;border:3px solid var(--ab)}.adv div{display:grid;gap:2px;flex:1;min-width:200px}.adv span{font-size:12px;font-weight:700;color:var(--aink)}.adv b{font-size:18px}.adv i{font-style:normal;font-size:14px;color:var(--mute)}
.soon{margin-top:22px;border:2px dashed var(--line);border-radius:24px;padding:26px;display:flex;flex-wrap:wrap;gap:18px;align-items:center}
.soon div{flex:1;min-width:240px}.soon h3{margin-bottom:6px}.soon p{color:var(--mute)}
.about{display:grid;gap:28px;align-items:center;background:#0b0b10;color:#f4f4f6;border-radius:32px;padding:clamp(26px,4vw,48px)}
@media(min-width:800px){.about{grid-template-columns:auto 1fr}}
.about img{width:140px;height:140px;border-radius:50%;object-fit:cover;border:4px solid #FFC629;outline:4px solid #22D3EE}
.about p{font-size:18px;opacity:.85;margin-top:12px;max-width:70ch}
.about .btn{background:transparent;color:#fff;border-color:rgb(255 255 255/.4)}.about .btn.p{background:#fff;color:#0b0b10;border-color:#fff}
footer{padding:40px 0 60px;color:var(--mute);font-size:14px}
footer .w{display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between}
.umopt{flex-basis:100%;display:flex;align-items:center;gap:8px;font-size:13px;cursor:pointer}.umopt input{width:16px;height:16px;accent-color:currentColor;margin:0}.umnote{font-weight:600}
.dirs{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}
.dir{display:grid;gap:6px;align-content:start;padding:22px;border-radius:24px;background:var(--abg);text-decoration:none;border:1px solid var(--line);transition:transform .15s}
.dir:hover{transform:translateY(-2px)}.dir img{width:56px;height:56px;flex:none;aspect-ratio:1/1;object-fit:cover;border-radius:15px;box-shadow:0 6px 16px rgb(0 0 0/.18);margin-bottom:6px}
.dir .dl{font-size:13px;font-weight:700;color:var(--ab);text-transform:uppercase;letter-spacing:.06em}.dir b{font:700 22px/1.1 "Inter Tight",Inter,sans-serif}.dir .dq{color:var(--mute);font-size:16px}
.soonc{background:transparent;border:2px dashed var(--line);--ab:var(--mute)}.soonc .qm{width:56px;height:56px;border-radius:15px;border:2.5px dashed var(--mute);display:grid;place-items:center;font:700 28px "Inter Tight",sans-serif;color:var(--mute);margin-bottom:6px}
.stage2{position:relative;aspect-ratio:1/1.02;width:100%;max-width:620px;margin:0 auto;border-radius:40px;background:#0b0b10;overflow:hidden;isolation:isolate;box-shadow:0 40px 80px -30px rgb(0 0 0/.45)}
.stage2 .grid{position:absolute;inset:0;background-image:linear-gradient(rgb(255 255 255/.06) 1px,transparent 1px),linear-gradient(90deg,rgb(255 255 255/.06) 1px,transparent 1px);background-size:44px 44px;mask-image:radial-gradient(70% 60% at 50% 45%,#000,transparent)}
.glow{position:absolute;border-radius:50%;filter:blur(60px);opacity:.75}
.g1{width:52%;height:46%;left:28%;top:18%;background:#E5383B}.g2{width:40%;height:38%;left:-6%;top:38%;background:#FFC629;opacity:.55}.g3{width:40%;height:38%;right:-6%;top:30%;background:#22D3EE;opacity:.55}
.fan{position:absolute;inset:0;perspective:1600px}
.ph2{position:absolute;width:38%;border-radius:30px;border:6px solid #000;overflow:hidden;box-shadow:0 30px 60px rgb(0 0 0/.6),0 0 0 1px rgb(255 255 255/.12);background:#fff}
.ph2 img{display:block;width:100%;height:auto}
.ph2{width:31%}.p2{left:23%;top:6%;z-index:3;transform:rotateZ(-2deg)}.p4{left:46%;top:9%;z-index:4;transform:rotateZ(3deg)}
.p1{left:1%;top:22%;z-index:2;transform:rotateY(24deg) rotateZ(-7deg) scale(.86)}
.p3{right:1%;top:22%;z-index:2;transform:rotateY(-24deg) rotateZ(7deg) scale(.86)}
.gc{position:absolute;z-index:5;display:flex;gap:10px;align-items:center;padding:10px 14px 10px 10px;border-radius:18px;background:rgb(20 20 26/.55);backdrop-filter:blur(16px) saturate(1.4);-webkit-backdrop-filter:blur(16px) saturate(1.4);border:1px solid rgb(255 255 255/.18);color:#fff;box-shadow:0 18px 40px rgb(0 0 0/.35);animation:fl 6s ease-in-out infinite}
.gc img{width:34px;height:34px;border-radius:10px;flex:none}.gc div{display:grid;line-height:1.15}
.gc span{font-size:12px;opacity:.75;font-weight:600}.gc b{font:700 24px/1.1 "Inter Tight",Inter,sans-serif;letter-spacing:-.02em}.gc i{font-style:normal;font-size:12px;opacity:.8}
.c1{left:50%;transform:translateX(-50%);bottom:5%;white-space:nowrap}.c4{left:3%;top:5%;animation-delay:-3s}.c2{left:3%;top:60%;animation-delay:-2s}.c3{right:3%;top:5%;animation-delay:-4s}
.c1{animation-name:flc}
@keyframes fl{0%,100%{translate:0 0}50%{translate:0 -8px}}@keyframes flc{0%,100%{translate:0 0}50%{translate:0 -6px}}
@media(max-width:600px){.c2,.c4{display:none}.stage2{border-radius:28px}.gc{padding:8px 10px 8px 8px;border-radius:14px}.gc img{width:26px;height:26px}.gc b{font-size:18px}.gc span,.gc i{font-size:10.5px}.ph2{border-width:4px;border-radius:20px}}
:focus-visible{outline:3px solid #2F5BFF;outline-offset:3px}
/* Compass by Meridiano 24 */
.brand{flex:none;gap:12px}.bl{display:flex;align-items:center;gap:8px}.bl a{text-decoration:none;display:inline-flex;align-items:center;min-height:44px;line-height:1}.bm{gap:8px;font-weight:600}.bm span{color:var(--mute)}.bm:hover span{color:var(--ink);text-decoration:underline;text-underline-offset:4px}
.m24s{flex:none;display:block;width:auto;height:30px;overflow:visible}.nav a,.langs .lang{white-space:nowrap;flex:none}.langs{flex:none}
@media(max-width:1130px){.nav a{padding:10px 9px}}@media(max-width:1070px){.nav{display:none}}
@media(max-width:430px){.top .w{gap:8px}.brand{gap:8px;font-size:18px}.bl,.bm{gap:6px}.m24s{height:26px}.langs{gap:4px}.langs .lang{padding:8px 9px}}
@media(max-width:400px){.top .w{gap:6px;padding:0 14px}.brand{font-size:16px;gap:7px}.brand>svg{width:30px;height:30px}.bl,.bm{gap:5px}.m24s{height:23px}.langs .lang{padding:8px 7px;font-size:12px}}
@media(max-width:350px){.brand>svg{display:none}}
.lock{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;margin:0 0 22px;font:700 clamp(24px,2.6vw,32px)/1 "Inter Tight",Inter,sans-serif;letter-spacing:-.02em}.lock a{display:inline-flex;align-items:center;gap:12px;min-height:44px;text-decoration:none;font-weight:600;border-bottom:2px solid transparent}.lock a:hover{border-color:#E5401E}
.m24l{display:block;width:auto;height:27px;overflow:visible}.lock .m24l{view-transition-name:m24}
.m24{background:#121212;color:#BDB8AD;padding:clamp(64px,8vw,120px) 0;background-image:linear-gradient(rgb(243 239 230/.055) 1px,transparent 1px),linear-gradient(90deg,rgb(243 239 230/.055) 1px,transparent 1px);background-size:80px 80px;background-position:center top}
.m24 .m24l{height:auto;width:min(420px,100%);color:#F3EFE6;margin-bottom:44px}.m24 h2{color:#F3EFE6;max-width:18ch}.m24 p{font-size:clamp(18px,1.6vw,21px);margin-top:18px;max-width:56ch}
.m24 .btn{background:transparent;color:#F3EFE6;border-color:#6E6A62;border-radius:0}.m24 .btn:hover{border-color:#F3EFE6}.m24 .btn.p{background:#E5401E;border-color:#E5401E;color:#121212}.m24 .btn.p:hover{background:#F3EFE6;border-color:#F3EFE6}
@view-transition{navigation:auto}@media(prefers-reduced-motion:reduce){@view-transition{navigation:none}}
'''

def compass_svg(l,b,t):
    A={a["id"]:a for a in APPS}
    cx,cy,R=260,268,200
    ticks="".join(f'<line x1="{cx+R*__import__("math").sin(k*3.14159/16):.1f}" y1="{cy-R*__import__("math").cos(k*3.14159/16):.1f}" x2="{cx+(R-(16 if k%8==0 else 9 if k%2==0 else 5))*__import__("math").sin(k*3.14159/16):.1f}" y2="{cy-(R-(16 if k%8==0 else 9 if k%2==0 else 5))*__import__("math").cos(k*3.14159/16):.1f}" stroke="currentColor" stroke-opacity="{.55 if k%8==0 else .25}" stroke-width="{3 if k%8==0 else 1.6}" stroke-linecap="round"/>' for k in range(32))
    def node(x,y,app=None,dirr="",q=""):
        if app:
            a=A[app]
            return f'<a href="#{app}" aria-label="{E(a["name"])}"><g class="cn"><circle cx="{x}" cy="{y}" r="58" fill="{a["b"]}" opacity=".16"/><image href="{b}{a["icon"]}" x="{x-44}" y="{y-44}" width="88" height="88" preserveAspectRatio="xMidYMid slice" style="clip-path:inset(0 round 22px)"/></g></a>'
        return f'<g><rect x="{x-44}" y="{y-44}" width="88" height="88" rx="22" fill="none" stroke="currentColor" stroke-opacity=".45" stroke-width="3" stroke-dasharray="9 8"/><text x="{x}" y="{y+14}" text-anchor="middle" font-size="42" font-weight="700" fill="currentColor" fill-opacity=".5" font-family="Inter Tight,Inter,sans-serif">?</text></g>'
    lab=lambda x,y,txt,anchor="middle",fs=20:f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="700" fill="currentColor" fill-opacity=".75" font-family="Inter,sans-serif">{E(txt)}</text>'
    return f'''<svg viewBox="10 2 500 566" width="100%" role="img" aria-label="{E(t["compass"])}" style="max-width:540px;display:block;margin:0 auto;color:var(--ink)">
<defs><radialGradient id="cf" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="light-dark(#ffffff,#1d1d22)"/><stop offset="1" stop-color="light-dark(#f1f1f4,#0f0f12)"/></radialGradient>
<linearGradient id="nd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF8A80"/><stop offset="1" stop-color="#C1121F"/></linearGradient></defs>
<ellipse cx="{cx}" cy="{cy+R+30}" rx="190" ry="12" fill="#000" opacity=".12"/>
<circle cx="{cx}" cy="{cy+8}" r="{R+18}" fill="light-dark(#d9d9df,#050507)"/>
<circle cx="{cx}" cy="{cy}" r="{R+18}" fill="light-dark(#0b0b10,#26262c)"/>
<circle cx="{cx}" cy="{cy}" r="{R+6}" fill="url(#cf)"/>
<g style="color:var(--ink)">{ticks}</g>
<circle cx="{cx}" cy="{cy}" r="120" fill="none" stroke="currentColor" stroke-opacity=".12" stroke-width="2" stroke-dasharray="3 8"/>
<path d="M{cx} {cy-112}L{cx+16} {cy}L{cx} {cy+8}L{cx-16} {cy}Z" fill="url(#nd)"/><path d="M{cx} {cy+112}L{cx+16} {cy}L{cx} {cy-8}L{cx-16} {cy}Z" fill="currentColor" fill-opacity=".25"/>
<circle cx="{cx}" cy="{cy}" r="13" fill="#FFC629" stroke="light-dark(#0b0b10,#f4f4f6)" stroke-width="3"/>
{node(cx,cy-138,"sc")}{node(cx+130,cy,"rc")}{node(cx-130,cy,"dc")}{node(cx,cy+138,"ec")}
{lab(cx,cy-R-30,A["sc"]["dir"][l]+" · Strategy")}{lab(cx+130,cy+76,A["rc"]["dir"][l]+" · Research","middle",15.5)}{lab(cx-130,cy+76,A["dc"]["dir"][l]+" · Data","middle",15.5)}{lab(cx,cy+R+58,A["ec"]["dir"][l]+" · Execution")}
</svg>'''

QJS=r'''{
const D=JSON.parse(document.getElementById("qdata").textContent),Q=D.q,ORD=["sc","rc","dc","ec"];let st=0,ans=[];const $=s=>document.getElementById(s),ov=$("qov"),bd=$("qbd"),pr=$("qprog"),fab=$("qfab");
const esc=v=>String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function prog(){pr.innerHTML=Q.qs.map((_,k)=>`<i class="${k<=st?"on":""}"></i>`).join("")}
function draw(){prog();if(st<Q.qs.length){const [t,o]=Q.qs[st];bd.innerHTML=`<span style="font-size:13px;font-weight:700;color:var(--mute)">${st+1} ${esc(Q.of)} ${Q.qs.length}</span><p class="qq">${esc(t)}</p>${o.map((z,k)=>`<button class="qo" type="button" data-a="${k}"><span class="k">${"ABCD"[k]}</span><span>${esc(z[0])}</span></button>`).join("")}${st?`<div class="qnav"><button class="qlink" type="button" data-q="back">← ${esc(Q.back)}</button></div>`:""}`;const f=bd.querySelector(".qo");if(f)f.focus({preventScroll:true});return}
 const sc={sc:0,rc:0,dc:0,ec:0};ans.forEach((a,k)=>{sc[Q.qs[k][1][a][1]]+=k===0?1.5:1});const path=ORD.slice().sort((a,b)=>sc[b]-sc[a]||ORD.indexOf(a)-ORD.indexOf(b)),w=D.apps[path[0]];T("quiz_resultado",{rec:path[0]});
 bd.innerHTML=`<div class="qres"><div class="qwin" style="--abg:light-dark(${w.bg},${w.bgd});--aink:light-dark(${w.ink},${w.inkd})"><img src="${w.i}" alt="" width="72" height="72"><div><span>${esc(Q.first)}</span><b>${esc(w.n)}</b><span style="font-weight:600">${esc(w.q)}</span></div></div><p class="qwhy">${esc(Q.why[path[0]])}</p><div class="qacts"><a class="btn p" href="${w.u}">${esc(Q.open)} ${esc(w.n)} →</a></div><h3 style="margin:6px 0 0;font-size:17px">${esc(Q.pathh)}</h3><ol class="qpath">${path.map(k=>{const a=D.apps[k];return `<li><img src="${a.i}" alt="" width="32" height="32"><span><b>${esc(a.n)}</b><small>${esc(a.dir)} · ${esc(a.q)}</small></span></li>`}).join("")}</ol><button class="qlink" type="button" data-q="restart">${esc(Q.restart)}</button></div>`;
 const a=bd.querySelector(".btn");if(a)a.focus({preventScroll:true})}
let opener=null;
const T=(e,p)=>{try{if(window.cgTrack)window.cgTrack(e,p)}catch(_){}};
function open(){T("quiz_abierto");opener=document.activeElement;st=0;ans=[];ov.hidden=false;document.body.style.overflow="hidden";draw()}
function close(){ov.hidden=true;document.body.style.overflow="";if(opener)opener.focus()}
fab.addEventListener("click",open);
ov.addEventListener("click",e=>{if(e.target===ov)return close();const o=e.target.closest("[data-a]");if(o){ans[st]=+o.dataset.a;st++;draw();return}const q=e.target.closest("[data-q]");if(!q)return;const v=q.dataset.q;if(v==="close")close();if(v==="back"){st=Math.max(0,st-1);ans.length=st;draw()}if(v==="restart"){st=0;ans=[];draw()}});
document.addEventListener("keydown",e=>{if(ov.hidden)return;if(e.key==="Escape")close();if(e.key==="Tab"){const f=[...ov.querySelectorAll("button,a")].filter(x=>x.offsetParent);if(!f.length)return;const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
if(!matchMedia("(prefers-reduced-motion: reduce)").matches){let ly=scrollY,v=0,raf=0;const ndl=fab.querySelector("svg");
 const tick=()=>{const y=scrollY,d=y-ly;ly=y;v=v*.82+d*.18;const lift=Math.max(-14,Math.min(14,-v*.6)),tilt=Math.max(-6,Math.min(6,v*.25));fab.style.transform=`translateY(${lift}px) rotate(${tilt}deg)`;ndl.style.transform=`rotate(${(y*.35)%360}deg)`;if(Math.abs(v)>.2)raf=requestAnimationFrame(tick);else{raf=0;fab.style.transform=""}};
 addEventListener("scroll",()=>{if(!raf)raf=requestAnimationFrame(tick)},{passive:true})}
}'''
def quiz(l,b):
    q=QUIZ[l];apps={a["id"]:{"n":a["name"],"i":b+a["icon"],"u":URL(a,l),"q":a["q"][l],"dir":a["dir"][l],"bg":a["bg"],"bgd":a["bgd"],"ink":a["ink"],"inkd":a["inkd"]} for a in APPS}
    data=json.dumps({"q":q,"apps":apps},ensure_ascii=False).replace("<","\\u003c")
    needle='<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M15 3l4 12h-8z" fill="#E5383B"/><path d="M15 27l-4-12h8z" fill="#C5F04A"/><circle cx="15" cy="15" r="2.4" fill="#fff"/></svg>'

    return f'''<button class="qfab" id="qfab" type="button" aria-haspopup="dialog"><span class="qdial"><i>{needle}</i></span><span>{E(q["fab"])}<small>{E(q["fabs"])}</small></span><span class="qdot" aria-hidden="true"></span></button>
<div class="qov" id="qov" hidden><div class="qbox" role="dialog" aria-modal="true" aria-labelledby="qtt"><div class="qhd"><button class="qx" type="button" data-q="close" aria-label="{E(q["close"])}">×</button><span style="font-size:13px;font-weight:700;color:#C5F04A">Compass</span><h2 id="qtt">{E(q["title"])}</h2><p>{E(q["sub"])}</p><div class="qprog" id="qprog"></div></div><div class="qbd" id="qbd" aria-live="polite"></div></div></div>
<script type="application/json" id="qdata">'''+data+'''</script><script src="'''+b+'''quiz.js" defer></script><script src="'''+b+'''um.js" defer></script>'''

# ---- Meridiano 24: la consultoría que firma la familia Compass ----
_lg=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"meridiano24/i/logo-papel.svg")).read()
M24LOGO=_lg.replace("#F3EFE6","currentColor").replace("<svg ",'<svg class="m24l" role="img" aria-label="Meridiano 24" ',1)
M24MONO=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"meridiano24/i/mono-papel.svg")).read().replace("#F3EFE6","currentColor").replace("<svg ",'<svg class="m24s" aria-hidden="true" ',1)
M24T={"es":("Detrás de Compass está Meridiano 24","Somos la consultoría que une investigación, estrategia y ejecución. Compass es nuestro método convertido en herramienta: úsala por tu cuenta, o trabajemos juntos cuando la decisión pese más.","Conocer Meridiano 24","Cuéntanos tu reto"),
"en":("Behind Compass is Meridiano 24","We are the consultancy that brings research, strategy and execution together. Compass is our method turned into a tool: use it on your own, or work with us when the decision weighs more.","Meet Meridiano 24","Tell us your challenge"),
"pt":("Por trás do Compass está a Meridiano 24","Somos a consultoria que une pesquisa, estratégia e execução. O Compass é nosso método transformado em ferramenta: use por conta própria, ou trabalhe conosco quando a decisão pesar mais.","Conhecer a Meridiano 24","Conte seu desafio")}

def page(l):
    t=T[l];b="" if l=="es" else "../";M24=b+"meridiano24/"+LN[l][1];m=M24T[l];LP="" if l=="es" else l+"/";ADVL={"es":"Tu asesora","en":"Your advisor","pt":"Sua assessora"}[l];L3=lambda a,b,c:{"es":a,"en":b,"pt":c}[l]
    def A(app,k):return app[k][l]
    bands=""
    for i,a in enumerate(APPS):
        s1,s2=[b+x for x in a["shots"][l]]
        bands+=f'''<section class="band{' r' if i%2 else ''}" id="{a["id"]}" style="--abg:light-dark({a["bg"]},{a["bgd"]});--ab:{a["b"]};--aink:light-dark({a["ink"]},{a["inkd"]})">
<div class="w"><div>
<div class="ah"><img src="{b}{a["icon"]}" alt="" width="64" height="64"><div><span>{E(A(a,"tag"))}</span><h2>{E(a["name"])}</h2></div></div>
<p class="lead">{E(A(a,"desc"))}</p>
<p class="q">{E(t["ask"])}: {E(A(a,"q"))}</p>
<div class="stats">{"".join(f'<div><b>{n}</b><span>{E(x[l])}</span></div>' for n,x in a["stats"])}</div>
<ul class="str">{"".join(f'<li>{CHECK}<span>{E(s)}</span></li>' for s in A(a,"str"))}</ul>
<div class="for"><b>{E(t["forw"])}:</b>{"".join(f'<span>{E(x)}</span>' for x in A(a,"for"))}</div>
{(lambda d:f'<div class="adv"><img src="{b}{d["img"]}" alt="{E(d["name"])}" width="64" height="64"><div><span>{ADVL}</span><b>{E(d["name"])}</b><i>{E(d["role"][l])}</i><i>{E(d["cta"][l])}</i></div><a class="btn" href="{d["li"]}" target="_blank" rel="noopener noreferrer">LinkedIn</a></div>')(a["adv"]) if a.get("adv") else ""}
<div class="links"><a class="btn p" href="{URL(a,l)}">{E(t["open"])} {E(a["name"])} {ARROW}</a><a class="btn" href="{a["web"] if l=="en" else a["en"]}" hreflang="{'es' if l=='en' else 'en'}">{E(t["english"])}</a><a class="btn" href="{a["gh"]}">{E(t["gh"])}</a></div>
</div>
<div class="pics" aria-hidden="true"><div class="blob" style="width:70%;aspect-ratio:1;left:15%;top:60px;background:radial-gradient(circle at 30% 30%,{a["a"]},{a["b"]});opacity:.9"></div><div class="ph a1"><img src="{s1}" alt="" width="585" height="1266"></div><div class="ph a2"><img src="{s2}" alt="" width="585" height="1266"></div></div>
</div></section>'''
    col={a["id"]:a["b"] for a in APPS}
    rows="".join(f'<tr><td>{E(q)}</td>'+"".join(f'<td class="c">{"<span class=dot style=background:"+col[a["id"]]+">"+CHECK+"</span>" if w in (a["id"],"both","all") else "<span class=\"dot no\" aria-hidden=true>–</span><span style=position:absolute;left:-9999px>No</span>"}</td>' for a in APPS)+'</tr>' for q,w in t["rows"])
    head="".join(f'<th class="c"><a href="#{a["id"]}" style="text-decoration:none;display:inline-flex;flex-direction:column;align-items:center;gap:6px"><img src="{b}{a["icon"]}" alt="" width="36" height="36" style="border-radius:10px">{E(a["name"])}</a></th>' for a in APPS)
    feats="".join(f'<div class="feat"><span class="fi">{ic(FI[i])}</span><h3>{E(n)}</h3><p>{E(d)}</p></div>' for i,(n,d) in enumerate(t["feats"]))
    ld={"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"SoftwareApplication","position":i+1,"name":a["name"],"url":URL(a,l),"applicationCategory":"EducationalApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"author":{"@type":"Person","name":"Carlos Gutiérrez","url":LI},"publisher":{"@type":"Organization","name":"Meridiano 24","url":U+"meridiano24/"}} for i,a in enumerate(APPS)]}
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title>
<meta name="description" content="{E(t["desc"])}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://cloud.umami.is; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self' https://cloud.umami.is https://gateway.umami.is https://api-gateway.umami.dev; base-uri 'self'; form-action 'none'; object-src 'none'">
<link rel="canonical" href="{U}{LP}">
<link rel="alternate" hreflang="es" href="{U}"><link rel="alternate" hreflang="en" href="{U}en/"><link rel="alternate" hreflang="pt-BR" href="{U}pt/"><link rel="alternate" hreflang="x-default" href="{U}">
<link rel="icon" href="{b}favicon.svg" type="image/svg+xml">
<meta name="author" content="Carlos Gutiérrez">
<meta property="og:type" content="website"><meta property="og:site_name" content="Compass by Meridiano 24">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}">
<meta property="og:url" content="{U}{LP}"><meta property="og:image" content="{U}og-{l}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{U}og-{l}.png">
<meta name="theme-color" content="#0b0b10">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("<","\\u003c")}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="w"><div class="brand">{MARK}<div class="bl"><a href="#top">Compass</a><a class="bm" href="{M24}" aria-label="by Meridiano 24"><span>by</span>{M24MONO}</a></div></div>
<nav class="nav" aria-label="{L3('Secciones','Sections','Seções')}"><a href="#brujula">{E(t["nav"][0])}</a><a href="#apps">{E(t["nav"][1])}</a><a href="#cual">{E(t["nav"][2])}</a><a href="#meridiano">Meridiano 24</a><a href="#sobre">{E(t["nav"][3])}</a></nav>
<div class="langs" role="group" aria-label="{L3('Idioma','Language','Idioma')}">{GLOBE}{"".join(f'<a class="lang" href="{b}{LN[k][1] or "./"}" hreflang="{"pt-BR" if k=="pt" else k}" lang="{"pt-BR" if k=="pt" else k}">{LN[k][0]}</a>' for k in ("es","en","pt") if k!=l)}</div></div></header>
<main id="top">
<section class="hero"><div class="w"><div>
<p class="kick"><i style="background:#E5383B"></i><i style="background:#FFC629"></i><i style="background:#22D3EE"></i><i style="background:#C5F04A"></i></p>
<p class="lock"><b>Compass</b> <a href="{M24}">by {M24LOGO}</a></p>
<h1>{E(t["h1"])}</h1><p class="sub">{E(t["sub"])}</p>
<div class="ctas">{"".join(f'<a class="btn" href="#{a["id"]}"><img src="{b}{a["icon"]}" alt="" width="28" height="28">{E(a["name"])}</a>' for a in APPS)}</div></div>
<div class="stage2" aria-hidden="true"><div class="grid"></div><div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div>
<div class="fan"><div class="ph2 p1"><img src="{b}{HOMEIMG("rc",l)}" alt="" width="585" height="1266"></div><div class="ph2 p3"><img src="{b}{HOMEIMG("dc",l)}" alt="" width="585" height="1266"></div><div class="ph2 p2"><img src="{b}{HOMEIMG("sc",l)}" alt="" width="585" height="1266"></div><div class="ph2 p4"><img src="{b}{HOMEIMG("ec",l)}" alt="" width="585" height="1266"></div></div>
{"".join(f'<div class="gc {c}"><img src="{b}img/{ic}" alt="" width="34" height="34"><div><span>{E(k)}</span><b>{v}</b><i>{E(d)}</i></div></div>' for c,ic,k,v,d in t["cards"])}
</div>
</div></section>

<section class="sec" id="brujula" style="padding-top:clamp(20px,3vw,40px)"><div class="w"><div class="hd"><h2>{E(t["compass"])}</h2><p>{E(t["story"])}</p></div>
<div class="dirs">{"".join(f'<a class="dir" href="#{a["id"]}" style="--ab:{a["b"]};--abg:light-dark({a["bg"]},{a["bgd"]})"><img src="{b}{a["icon"]}" alt="" width="56" height="56"><span class="dl">{E(a["dir"][l])}</span><b>{E(a["name"])}</b><span class="dq">{E(a["q"][l])}</span></a>' for a in sorted(APPS,key=lambda z:["sc","rc","dc","ec"].index(z["id"])))}</div></div></section>
<div id="apps"></div>
{bands}
<section class="sec" id="cual"><div class="w"><div class="hd"><h2>{E(t["which"])}</h2><p>{E(t["whichsub"])}</p></div>
<div style="overflow-x:auto;position:relative"><table class="tbl"><thead><tr><th><span style="position:absolute;left:-9999px">{L3('Necesidad','Need','Necessidade')}</span></th>{head}</tr></thead><tbody>{rows}</tbody></table></div></div></section>
<section class="sec" style="background:var(--surf);padding-top:clamp(48px,6vw,80px)"><div class="w"><div class="hd"><h2>{E(t["common"])}</h2></div><div class="feats">{feats.replace('class="feat"','class="feat" style="background:var(--card)"')}</div>
<div class="soon"><div><h3>{E(t["soon"])}</h3><p>{E(t["soontxt"])}</p></div><div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn p" href="{LI}">{E(t["soonbtn"])} {ARROW}</a><a class="btn" href="mailto:meridianom24@gmail.com?subject=Compass">meridianom24@gmail.com</a></div></div></div></section>
<section class="m24" id="meridiano"><div class="w"><div>{M24LOGO}<h2>{E(m[0])}</h2><p>{E(m[1])}</p><div class="links"><a class="btn p" href="{M24}">{E(m[2])}</a><a class="btn" href="{M24}#contacto">{E(m[3])}</a><a class="btn" href="mailto:meridianom24@gmail.com">meridianom24@gmail.com</a><a class="btn" href="https://www.linkedin.com/company/meridiano-24/" target="_blank" rel="noopener noreferrer"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.6 8.9h3.3v10.6H4.6zM6.25 3.6a1.95 1.95 0 1 1 0 3.9 1.95 1.95 0 0 1 0-3.9zM9.9 8.9h3.2v1.45h.05c.44-.84 1.53-1.73 3.15-1.73 3.37 0 4 2.2 4 5.1v5.78H17v-5.12c0-1.22-.02-2.8-1.7-2.8-1.7 0-1.97 1.33-1.97 2.7v5.22H9.9z"/></svg>LinkedIn</a></div></div></div></section>
<section class="sec" id="sobre"><div class="w"><div class="about"><img src="{b}img/carlos.jpg" alt="Carlos Gutiérrez" width="140" height="140"><div><h2>{E(t["about"])}</h2><p>{E(t["abouttxt"])}</p><div class="links"><a class="btn p" href="{LI}">{E(t["li"])}</a><a class="btn" href="{PORT}">{E(t["port"])}</a></div></div></div></div></section>
</main>
<footer><div class="w"><span><a href="{M24}">Compass by Meridiano 24</a> · {E(t["foot"])}</span><span>{" · ".join(f'<a href="{URL(a,l)}">{E(a["name"])}</a>' for a in APPS)}</span><span><a href="mailto:meridianom24@gmail.com">meridianom24@gmail.com</a></span><label class="umopt"><input type="checkbox" data-anopt="1" checked> {E({"es":"Medición anónima de visitas, sin cookies","en":"Anonymous visit measurement, no cookies","pt":"Medição anônima de visitas, sem cookies"}[l])} <span id="umnote" class="umnote" aria-live="polite"></span></label></div></footer>
{quiz(l,b)}
</body></html>'''

os.makedirs("en",exist_ok=True);os.makedirs("pt",exist_ok=True)
open("quiz.js","w").write(QJS);open("index.html","w").write(page("es"));open("en/index.html","w").write(page("en"));open("pt/index.html","w").write(page("pt"))
open("favicon.svg","w").write(MARK.replace('width="36" height="36" ','xmlns="http://www.w3.org/2000/svg" ').replace("var(--bg)","#fff").replace('fill="currentColor"','fill="#0b0b10"'))
print("ok")
