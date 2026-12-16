#!/usr/bin/env python3
"""Genera el sitio de Meridiano 24 en español, inglés y portugués.
Uso: cd meridiano24 && python3 gen.py"""
import html, json, os, re
ROOT=os.path.dirname(os.path.abspath(__file__))
HUB="https://calgugo-prog.github.io/"; U=HUB+"meridiano24/"
MAIL="meridianom24@gmail.com"
LI_C="https://www.linkedin.com/in/calgugo/"; LI_J="https://www.linkedin.com/in/johana-mora-fonseca-94702221/"
NOTION={"es":"https://www.notion.so/42962184f80281bf9b10ff6417ad637f","en":"https://www.notion.so/42b62184f80281049b0ac5a9b6b75d4c"}
FIG="https://www.figma.com/proto/OxvO9KZdvAHDfKCo3Zfja2/UXR-PORTFOLIO-CGen?"
FIGMA={"es":FIG+"node-id=188-452&scaling=contain&content-scaling=fixed&starting-point-node-id=188%3A452&page-id=0%3A1","en":FIG+"node-id=176-3&scaling=contain&content-scaling=fixed&starting-point-node-id=176%3A3&page-id=176%3A2"}
SRC=["https://www.cbinsights.com/research/report/startup-failure-reasons-top/","https://hbr.org/2014/10/the-value-of-keeping-the-right-customers","https://www.mckinsey.com/capabilities/mckinsey-design/our-insights/the-business-value-of-design"]
E=html.escape
svg=lambda n,a="":re.sub(r"<svg ","<svg "+a+" ",open(f"{ROOT}/i/{n}").read(),count=1)
LANGS={"es":("Español",""),"en":("English","en/"),"pt":("Português","pt/")}
PT_APPS={"strategy","execution","data"}
def app(k,l):
    p={"es":"","en":"en/","pt":"pt/" if k in PT_APPS else "en/"}[l]
    return f"{HUB}{k}-compass/{p}"

T={
"es":dict(lang="es",title="Meridiano 24 · Consultoría en estrategia, investigación y ejecución",
 desc="Ayudamos a las organizaciones a decidir con evidencia y ejecutar con foco. Fundada por Johana Mora Fonseca y Carlos Gutiérrez, creadores de Compass.",
 skip="Ir al contenido",nav=[("somos","Meridiano 24"),("metodo","Cómo trabajamos"),("direcciones","Servicios y Compass"),("nosotros","Nosotros")],talk="Cuéntanos tu reto",menu="Secciones",langl="Idioma",
 h1a="Decisiones",h1b="con",h1c="norte.",sub="Investigamos lo que viven tus clientes, tus equipos y tus datos. Lo convertimos en prioridades y te acompañamos hasta medir el valor.",
 cta2="¿Decides con evidencia?",foot1="Consultoría en estrategia, investigación y ejecución, donde esté tu organización.",
 qh="¿Cuánto de lo que sabes de tus clientes es evidencia, y cuánto es supuesto?",qp="Mueve el punto hasta donde crees que está tu organización.",qa="Todo es supuesto",qb="Todo es evidencia",qlab="Qué parte es evidencia",qnote="Esto es una percepción. ¿Quieres medirla?",qdiag="Haz el Diagnóstico Meridiano: 10 minutos, gratis",xk="Diagnóstico Meridiano · 10 min",xh="Dijiste {p}%. ¿Lo confirman tus prácticas?",xp="24 preguntas y te llevas tu Índice Meridiano, un radar de las cuatro direcciones y 3 prioridades. Gratis y sin cuenta.",xgo="Medir mi evidencia",dnav="Diagnóstico",dstart="¿No sabes por dónde empezar? Haz el Diagnóstico Meridiano y envíanoslo: llegamos a la conversación con contexto.",qstart="Empieza con",
 lv=[("Navegan de memoria","Casi todo descansa en la experiencia de unas cuantas personas. Elige la decisión más cara del trimestre y, antes de tomarla, habla con quienes la van a vivir.","research"),
     ("Hay señales sueltas","Tienen encuestas y reportes, pero pocos cambian una decisión. Antes de pedir otro estudio, reúne lo que ya saben y marca los huecos.","data"),
     ("El rumbo se ve","Conocen a sus clientes. El riesgo ahora es querer hacerlo todo: pongan criterios claros y decidan también qué no harán.","strategy"),
     ("Deciden con evidencia","Lo difícil ya está. Falta sostenerlo: objetivos que se midan, seguimiento que desbloquee y aprendizajes que se queden en casa.","execution")],
 ch="Decidir a ciegas tiene precio",cp="No faltan ideas. Falta preguntar antes de invertir.",
 cost=[("43%","de las startups que cerraron tenía un producto que no encajaba con su mercado.","CB Insights, 431 cierres desde 2023"),
       ("5 a 25×","más puede costar conseguir un cliente nuevo que conservar a uno actual.","Harvard Business Review, 2014"),
       ("+32 pp","más crecieron en ingresos, en cinco años, las empresas líderes en diseño frente a su industria.","McKinsey, 300 empresas, 2018")],src="Fuente:",
 mh="Cómo trabajamos",mp="De la pregunta al resultado, sin soltar el hilo.",keep="Te quedas con",
 steps=[("Comprender","Investigamos qué viven de verdad tus clientes y equipos, y qué dicen tus datos.","Un diagnóstico con evidencia y una línea base para comparar."),
        ("Decidir","Ordenamos qué va primero, con qué métricas y con qué caso de negocio detrás.","Una agenda única de prioridades, con objetivos y resultados clave (OKR)."),
        ("Ejecutar","Alineamos equipos, damos seguimiento y ajustamos hasta que el valor se pueda medir.","Modelo operativo funcionando, capacidad medida y governance.")],
 dh="Cuatro direcciones para una buena decisión",dp="Cada servicio responde una pregunta. Y cada pregunta tiene su app en Compass, la familia de herramientas que creamos.",dlab="Elige una dirección",tool="La herramienta",openapp="Abrir",
 dirs=[("N","Norte","Estrategia","strategy","¿Hacia dónde vamos y cómo ganamos?",["Planeación estratégica y OKR","Gobernanza y priorización de portafolios","Benchmarking y tamaño de mercado"]),
       ("E","Este","Personas","research","¿Qué necesitan las personas y por qué?",["Investigación cualitativa a profundidad","Encuestas y segmentación a escala","Diagnóstico de experiencia de clientes y colaboradores"]),
       ("S","Sur","Ejecución","execution","¿Cómo lo hacemos realidad?",["Modelos operativos y formas de trabajo ágiles","Medición de capacidad y desempeño","Gestión del cambio e IA aplicada al trabajo"]),
       ("O","Oeste","Datos","data","¿Qué dicen los números y qué hacemos con ellos?",["Análisis de embudos y cohortes","Experimentos y pruebas A/B","Modelos de impacto y tableros ejecutivos"])],
 coh="Nuestro método, convertido en herramienta",cop="Compass son cuatro apps gratuitas con 121 métodos y marcos de trabajo. A nosotros nos dan velocidad y rigor para analizar. A tu equipo le dejan con qué seguir cuando terminamos.",
 cof=["Sin cuenta y sin costo","Lo que escribes se queda en tu dispositivo","Funcionan en celular y computadora, también sin conexión"],cobtn="Conocer Compass",phalt="Pantallas de las cuatro apps Compass en el celular",
 nh="Somos Meridiano 24",np="La consultoría que une la investigación con personas y datos, la planeación estratégica y la ejecución. Nos quedamos hasta medir el valor y dejamos la capacidad en tu equipo.",nn="Un meridiano es una línea de referencia: le dice a quien navega dónde está y hacia dónde ir. Un grado es una coordenada exacta. Nuestro símbolo junta las dos cosas.",
 sym=[("El aro","Tu organización completa, con sus cuatro direcciones."),("La línea","El meridiano: la referencia que la cruza de norte a sur, de la estrategia a la ejecución."),("El punto","La decisión. Sube hacia el norte conforme hay más evidencia.")],
 ah="Quiénes estamos detrás",
 jr="Co-Founder & COO. Estrategia, gobernanza y ejecución",jb="Conecta la visión del liderazgo con la operación.",
 cr="Co-Founder & CEO. Investigación, datos e impacto",cb="Convierte evidencia en decisiones de negocio. Creó las apps Compass.",
 port="Portafolio en Notion",fig="Presentación en Figma",exp="Más de 23 años de experiencia combinada en banca, seguros, fintech, salud y retail.",
 th="Cuéntanos tu reto",tp="Marca lo que te suena conocido y lo llevamos al correo por ti.",
 retos=["Entender por qué perdemos clientes","Decidir qué construir y qué no","Priorizar el portafolio con criterios claros","Convertir la estrategia en OKR que se midan","Mejorar la conversión de canales digitales","Medir el impacto de nuestras iniciativas","Evolucionar la forma de trabajar","Medir capacidad y desempeño de equipos","Integrar IA a la investigación y la gestión"],
 subj="Hablemos: Meridiano 24",send="Escribir correo",copy="Copiar mensaje",copied="Mensaje copiado",b0="Hola, Johana y Carlos:",b1="Estos retos nos suenan conocidos:",b2="Un poco de contexto sobre nuestra organización:",b3="Nos gustaría conversar.",orli="También por LinkedIn:",
 rights="Todos los derechos reservados.",an="Medición anónima de visitas, sin cookies",made="Creadores de"),
"en":dict(lang="en",title="Meridiano 24 · Strategy, research and execution consulting",
 desc="We help organizations decide with evidence and execute with focus. Founded by Johana Mora Fonseca and Carlos Gutiérrez, creators of Compass.",
 skip="Skip to content",nav=[("somos","Meridiano 24"),("metodo","How we work"),("direcciones","Services and Compass"),("nosotros","About us")],talk="Tell us your challenge",menu="Sections",langl="Language",
 h1a="Decisions",h1b="with a",h1c="true north.",sub="We research what your customers, your teams and your data are going through. We turn it into priorities and stay with you until the value is measured.",
 cta2="Do you decide with evidence?",foot1="Strategy, research and execution consulting, wherever your organization is.",
 qh="How much of what you know about your customers is evidence, and how much is assumption?",qp="Move the dot to where you think your organization stands.",qa="All assumption",qb="All evidence",qlab="Share that is evidence",qnote="This is a perception. Want to measure it?",qdiag="Take the Meridiano Diagnostic: 10 minutes, free",xk="Meridiano Diagnostic · 10 min",xh="You said {p}%. Do your practices back it up?",xp="24 questions and you get your Meridiano Index, a four-direction radar and 3 priorities. Free, no account.",xgo="Measure my evidence",dnav="Diagnostic",dstart="Not sure where to start? Take the Meridiano Diagnostic and send it to us: we'll come to the conversation with context.",qstart="Start with",
 lv=[("Navigating from memory","Almost everything rests on the experience of a few people. Pick the most expensive decision of the quarter and, before making it, talk to those who will live with it.","research"),
     ("Scattered signals","You have surveys and reports, but few of them change a decision. Before ordering another study, gather what you already know and mark the gaps.","data"),
     ("The course is visible","You know your customers. The risk now is wanting to do everything: set clear criteria and decide what you won't do, too.","strategy"),
     ("Deciding with evidence","The hard part is done. Now sustain it: goals that get measured, follow-up that unblocks and lessons that stay in-house.","execution")],
 ch="Deciding blind has a price",cp="Ideas aren't what's missing. Asking before investing is.",
 cost=[("43%","of startups that shut down had a product that didn't fit its market.","CB Insights, 431 shutdowns since 2023"),
       ("5 to 25×","more is what winning a new customer can cost, compared with keeping a current one.","Harvard Business Review, 2014"),
       ("+32 pp","more revenue growth over five years for design leaders than for their industry peers.","McKinsey, 300 companies, 2018")],src="Source:",
 mh="How we work",mp="From question to result, without dropping the thread.",keep="You keep",
 steps=[("Understand","We research what your customers and teams really go through, and what your data says.","An evidence-based diagnosis and a baseline to compare against."),
        ("Decide","We sort out what goes first, with which metrics and what business case behind it.","A single agenda of priorities, with objectives and key results (OKRs)."),
        ("Execute","We align teams, follow up and adjust until the value can be measured.","A working operating model, measured capacity and governance.")],
 dh="Four directions for a good decision",dp="Each service answers a question. And each question has its own app in Compass, the family of tools we created.",dlab="Choose a direction",tool="The tool",openapp="Open",
 dirs=[("N","North","Strategy","strategy","Where are we going and how do we win?",["Strategic planning and OKRs","Portfolio governance and prioritization","Benchmarking and market sizing"]),
       ("E","East","People","research","What do people need and why?",["In-depth qualitative research","Surveys and segmentation at scale","Customer and employee experience diagnosis"]),
       ("S","South","Execution","execution","How do we make it happen?",["Operating models and agile ways of working","Capacity and performance measurement","Change management and applied AI"]),
       ("W","West","Data","data","What do the numbers say and what do we do about it?",["Funnel and cohort analysis","Experiments and A/B testing","Impact models and executive dashboards"])],
 coh="Our method, turned into a tool",cop="Compass is four free apps with 121 methods and frameworks. They give us speed and rigor to analyze. They give your team a way to carry on when we're done.",
 cof=["No account and no cost","What you write stays on your device","They work on phone and computer, offline too"],cobtn="Explore Compass",phalt="Screens of the four Compass apps on a phone",
 nh="We are Meridiano 24",np="The consultancy that brings together research with people and data, strategic planning and execution. We stay until the value is measured and leave the capability in your team.",nn="A meridian is a reference line: it tells navigators where they are and where to go. A degree is an exact coordinate. Our symbol brings both together.",
 sym=[("The ring","Your whole organization, with its four directions."),("The line","The meridian: the reference that crosses it from north to south, from strategy to execution."),("The dot","The decision. It climbs north as the evidence grows.")],
 ah="Who is behind it",
 jr="Co-Founder & COO. Strategy, governance and execution",jb="Connects leadership's vision with operations.",
 cr="Co-Founder & CEO. Research, data and impact",cb="Turns evidence into business decisions. Created the Compass apps.",
 port="Portfolio on Notion",fig="Presentation on Figma",exp="23+ years of combined experience in banking, insurance, fintech, health and retail.",
 th="Tell us your challenge",tp="Tick what sounds familiar and we'll put it in the email for you.",
 retos=["Understanding why we lose customers","Deciding what to build and what not to","Prioritizing the portfolio with clear criteria","Turning strategy into OKRs that get measured","Improving conversion in digital channels","Measuring the impact of our initiatives","Evolving the way we work","Measuring team capacity and performance","Bringing AI into research and management"],
 subj="Let's talk: Meridiano 24",send="Write an email",copy="Copy message",copied="Message copied",b0="Hi Johana and Carlos,",b1="These challenges sound familiar:",b2="A bit of context about our organization:",b3="We'd like to talk.",orli="Also on LinkedIn:",
 rights="All rights reserved.",an="Anonymous visit measurement, no cookies",made="Creators of"),
"pt":dict(lang="pt-BR",title="Meridiano 24 · Consultoria em estratégia, pesquisa e execução",
 desc="Ajudamos organizações a decidir com evidência e executar com foco. Fundada por Johana Mora Fonseca e Carlos Gutiérrez, criadores do Compass.",
 skip="Ir para o conteúdo",nav=[("somos","Meridiano 24"),("metodo","Como trabalhamos"),("direcciones","Serviços e Compass"),("nosotros","Sobre nós")],talk="Conte seu desafio",menu="Seções",langl="Idioma",
 h1a="Decisões",h1b="com",h1c="norte.",sub="Pesquisamos o que vivem seus clientes, suas equipes e seus dados. Transformamos isso em prioridades e acompanhamos você até medir o valor.",
 cta2="Você decide com evidência?",foot1="Consultoria em estratégia, pesquisa e execução, onde quer que sua organização esteja.",
 qh="Quanto do que você sabe sobre seus clientes é evidência, e quanto é suposição?",qp="Mova o ponto até onde você acha que sua organização está.",qa="Tudo é suposição",qb="Tudo é evidência",qlab="Que parte é evidência",qnote="Isto é uma percepção. Quer medi-la?",qdiag="Faça o Diagnóstico Meridiano: 10 minutos, grátis",xk="Diagnóstico Meridiano · 10 min",xh="Você disse {p}%. Suas práticas confirmam?",xp="24 perguntas e você leva seu Índice Meridiano, um radar das quatro direções e 3 prioridades. Grátis e sem conta.",xgo="Medir minha evidência",dnav="Diagnóstico",dstart="Não sabe por onde começar? Faça o Diagnóstico Meridiano e envie para nós: chegamos à conversa com contexto.",qstart="Comece com",
 lv=[("Navegam de memória","Quase tudo depende da experiência de poucas pessoas. Escolha a decisão mais cara do trimestre e, antes de tomá-la, converse com quem vai vivê-la.","research"),
     ("Há sinais soltos","Vocês têm pesquisas e relatórios, mas poucos mudam uma decisão. Antes de pedir outro estudo, reúna o que já sabem e marque as lacunas.","data"),
     ("O rumo aparece","Vocês conhecem seus clientes. O risco agora é querer fazer tudo: definam critérios claros e decidam também o que não farão.","strategy"),
     ("Decidem com evidência","O difícil já foi feito. Falta sustentar: objetivos que se medem, acompanhamento que desbloqueia e aprendizados que ficam em casa.","execution")],
 ch="Decidir às cegas tem preço",cp="Não faltam ideias. Falta perguntar antes de investir.",
 cost=[("43%","das startups que fecharam tinham um produto que não se encaixava no mercado.","CB Insights, 431 encerramentos desde 2023"),
       ("5 a 25×","mais pode custar conquistar um cliente novo do que manter um atual.","Harvard Business Review, 2014"),
       ("+32 pp","a mais de crescimento de receita em cinco anos tiveram as empresas líderes em design frente ao seu setor.","McKinsey, 300 empresas, 2018")],src="Fonte:",
 mh="Como trabalhamos",mp="Da pergunta ao resultado, sem perder o fio.",keep="Você fica com",
 steps=[("Compreender","Pesquisamos o que seus clientes e equipes vivem de verdade, e o que seus dados dizem.","Um diagnóstico com evidência e uma linha de base para comparar."),
        ("Decidir","Organizamos o que vem primeiro, com quais métricas e com qual caso de negócio.","Uma agenda única de prioridades, com objetivos e resultados-chave (OKRs)."),
        ("Executar","Alinhamos equipes, acompanhamos e ajustamos até que o valor possa ser medido.","Modelo operacional funcionando, capacidade medida e governança.")],
 dh="Quatro direções para uma boa decisão",dp="Cada serviço responde a uma pergunta. E cada pergunta tem seu app no Compass, a família de ferramentas que criamos.",dlab="Escolha uma direção",tool="A ferramenta",openapp="Abrir",
 dirs=[("N","Norte","Estratégia","strategy","Para onde vamos e como ganhamos?",["Planejamento estratégico e OKRs","Governança e priorização de portfólios","Benchmarking e tamanho de mercado"]),
       ("L","Leste","Pessoas","research","Do que as pessoas precisam e por quê?",["Pesquisa qualitativa em profundidade","Questionários e segmentação em escala","Diagnóstico da experiência de clientes e colaboradores"]),
       ("S","Sul","Execução","execution","Como tornamos isso realidade?",["Modelos operacionais e formas ágeis de trabalho","Medição de capacidade e desempenho","Gestão da mudança e IA aplicada ao trabalho"]),
       ("O","Oeste","Dados","data","O que dizem os números e o que fazemos com eles?",["Análise de funis e coortes","Experimentos e testes A/B","Modelos de impacto e painéis executivos"])],
 coh="Nosso método, transformado em ferramenta",cop="O Compass são quatro apps gratuitos com 121 métodos e frameworks. Para nós, trazem velocidade e rigor na análise. Para sua equipe, deixam um jeito de continuar quando terminamos.",
 cof=["Sem conta e sem custo","O que você escreve fica no seu dispositivo","Funcionam no celular e no computador, também offline"],cobtn="Conhecer o Compass",phalt="Telas dos quatro apps Compass no celular",
 nh="Somos a Meridiano 24",np="A consultoria que une a pesquisa com pessoas e dados, o planejamento estratégico e a execução. Ficamos até medir o valor e deixamos a capacidade na sua equipe.",nn="Um meridiano é uma linha de referência: diz a quem navega onde está e para onde ir. Um grau é uma coordenada exata. Nosso símbolo junta as duas coisas.",
 sym=[("O aro","Sua organização completa, com suas quatro direções."),("A linha","O meridiano: a referência que a cruza de norte a sul, da estratégia à execução."),("O ponto","A decisão. Sobe para o norte conforme há mais evidência.")],
 ah="Quem está por trás",
 jr="Co-Founder & COO. Estratégia, governança e execução",jb="Conecta a visão da liderança com a operação.",
 cr="Co-Founder & CEO. Pesquisa, dados e impacto",cb="Transforma evidência em decisões de negócio. Criou os apps Compass.",
 port="Portfólio no Notion",fig="Apresentação no Figma",exp="Mais de 23 anos de experiência combinada em bancos, seguros, fintech, saúde e varejo.",
 th="Conte seu desafio",tp="Marque o que soa familiar e levamos para o e-mail por você.",
 retos=["Entender por que perdemos clientes","Decidir o que construir e o que não","Priorizar o portfólio com critérios claros","Transformar a estratégia em OKRs que se medem","Melhorar a conversão dos canais digitais","Medir o impacto das nossas iniciativas","Evoluir a forma de trabalhar","Medir capacidade e desempenho das equipes","Integrar IA à pesquisa e à gestão"],
 subj="Vamos conversar: Meridiano 24",send="Escrever e-mail",copy="Copiar mensagem",copied="Mensagem copiada",b0="Olá, Johana e Carlos:",b1="Estes desafios soam familiares:",b2="Um pouco de contexto sobre nossa organização:",b3="Gostaríamos de conversar.",orli="Também pelo LinkedIn:",
 rights="Todos os direitos reservados.",an="Medição anônima de visitas, sem cookies",made="Criadores do"),
}
LI_M="https://www.linkedin.com/company/meridiano-24/"
LIT={"es":("Sigamos la conversación en LinkedIn","Ahí compartimos preguntas, datos con fuente y métodos para decidir mejor.","Seguir a Meridiano 24","Meridiano 24 en LinkedIn"),
"en":("Let's keep talking on LinkedIn","That's where we share questions, sourced data and methods for better decisions.","Follow Meridiano 24","Meridiano 24 on LinkedIn"),
"pt":("Vamos continuar a conversa no LinkedIn","Lá compartilhamos perguntas, dados com fonte e métodos para decidir melhor.","Seguir a Meridiano 24","Meridiano 24 no LinkedIn")}
LIG='<svg class="lig" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.6 8.9h3.3v10.6H4.6zM6.25 3.6a1.95 1.95 0 1 1 0 3.9 1.95 1.95 0 0 1 0-3.9zM9.9 8.9h3.2v1.45h.05c.44-.84 1.53-1.73 3.15-1.73 3.37 0 4 2.2 4 5.1v5.78H17v-5.12c0-1.22-.02-2.8-1.7-2.8-1.7 0-1.97 1.33-1.97 2.7v5.22H9.9z"/></svg>'
ICON={"strategy":"sc","research":"rc","data":"dc","execution":"ec"}
NAME={k:k.capitalize()+" Compass" for k in ICON}
import hashlib
def V(f):
    "Versión por contenido: el navegador baja el archivo nuevo en cuanto cambia."
    return hashlib.sha1(open(f"{ROOT}/{f}","rb").read()).hexdigest()[:8]
def sym(cls="",dot="",extra=""):
    "El grado: aro, línea y punto. Mismas proporciones que el manual."
    return f'<svg class="{cls}" viewBox="-61 -61 122 122" aria-hidden="true">{extra}<circle r="45.25" fill="none" stroke="currentColor" stroke-width="9.5"/><path d="M0-61V61" stroke="currentColor" stroke-width="7"/><circle class="pt" r="13.5" cy="-21" fill="currentColor" {dot}/></svg>'

def xhead(h):
    "Primera frase en su línea; el número del control queda en un span que actualiza m24.js."
    a,_,b=h.partition(". ")
    x,_,y=a.partition("{p}")
    return f'<span class="dch1">{E(x)}<span id="dcn">50</span>{E(y)}.</span> {E(b)}'
def page(l):
    t=T[l]; li=LIT[l]; b="" if l=="es" else "../"; hub=b+"../"+LANGS[l][1]; ev="en" if l=="pt" else l; url=U+LANGS[l][1]
    ext='target="_blank" rel="noopener noreferrer"'
    nav="".join(f'<a href="#{i}">{E(n)}</a>' for i,n in t["nav"])+f'<a href="{b}diagnostico/{LANGS[l][1]}">{E(t["dnav"])}</a>'
    langs="".join(f'<a href="{(b+LANGS[k][1]) or "./"}" hreflang="{T[k]["lang"]}" lang="{T[k]["lang"]}" aria-label="{LANGS[k][0]}"{" aria-current=true" if k==l else ""}>{k.upper()}</a>' for k in LANGS)
    cost="".join(f'<li><b>{E(n)}</b><div><p>{E(x)}</p><a href="{SRC[i]}" {ext}>{E(t["src"])} {E(s)}</a></div></li>' for i,(n,x,s) in enumerate(t["cost"]))
    steps="".join(f'<li><h3>{E(n)}</h3><p>{E(x)}</p><p class="keep"><span>{E(t["keep"])}</span>{E(k)}</p></li>' for n,x,k in t["steps"])
    tabs="".join(f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if i==0 else "false"}" {"" if i==0 else "tabindex=-1"} class="d{i}"><b>{c}</b><span>{E(s)}</span></button>' for i,(c,_,s,*_r) in enumerate(t["dirs"]))
    panels="".join(f'''<div role="tabpanel" id="p{i}" aria-labelledby="t{i}" tabindex="0" class="panel"><h3>{E(s)}</h3><ul>{"".join(f"<li>{E(z)}</li>" for z in li)}</ul>
<a class="tool" href="{app(k,l)}"><img src="{b}../img/{ICON[k]}-icon.png" alt="" width="56" height="56"><span><small>{E(t["tool"])}</small><b>{NAME[k]}</b><i>{E(q)}</i></span></a></div>''' for i,(c,d,s,k,q,li) in enumerate(t["dirs"]))
    symb="".join(f'<li class="s{i}"><h3>{E(n)}</h3><p>{E(x)}</p></li>' for i,(n,x) in enumerate(t["sym"]))
    retos="".join(f'<label><input type="checkbox" value="{E(r)}"><span>{E(r)}</span></label>' for r in t["retos"])
    data=json.dumps({"lv":[[a,x,NAME[k],app(k,l),ICON[k]] for a,x,k in t["lv"]],"start":t["qstart"],"mail":MAIL,"subj":t["subj"],"b":[t["b0"],t["b1"],t["b2"],t["b3"]],"copied":t["copied"],"xh":t["xh"],"copy":t["copy"],"base":b},ensure_ascii=False).replace("<","\\u003c")
    ld=json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","name":"Meridiano 24","slogan":"Decisiones con norte","url":url,"logo":U+"i/logo-carbon.svg","image":U+f"og-{l}.png","description":t["desc"],"areaServed":"Worldwide","email":MAIL,"sameAs":[LI_M],"founder":[{"@type":"Person","name":"Johana Mora Fonseca","jobTitle":"Co-Founder & COO","sameAs":LI_J},{"@type":"Person","name":"Carlos Gutiérrez","jobTitle":"Co-Founder & CEO","sameAs":[LI_C,NOTION["es"]]}],"owns":{"@type":"Product","name":"Compass","url":HUB}},ensure_ascii=False).replace("<","\\u003c")
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title>
<meta name="description" content="{E(t["desc"])}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://cloud.umami.is; style-src 'self'; font-src 'self'; img-src 'self' data:; connect-src 'self' https://cloud.umami.is https://gateway.umami.is https://api-gateway.umami.dev; base-uri 'self'; form-action 'none'; object-src 'none'">
<link rel="canonical" href="{url}">
{"".join(f'<link rel="alternate" hreflang="{T[k]["lang"]}" href="{U}{LANGS[k][1]}">' for k in LANGS)}<link rel="alternate" hreflang="x-default" href="{U}">
<link rel="icon" href="{b}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{b}i/icono-180.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Meridiano 24"><meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}og-{l}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121212">
<link rel="preload" href="{b}f/id500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}m24.css?v={V("m24.css")}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#contenido">{E(t["skip"])}</a>
<div class="meridiano" aria-hidden="true"><i></i></div>
<header class="top"><div class="w"><a class="brand" href="#inicio" aria-label="Meridiano 24">{svg("logo-papel.svg",'class="full" aria-hidden="true"')}{svg("compacto-papel.svg",'class="mini" aria-hidden="true"')}</a>
<nav aria-label="{E(t["menu"])}">{nav}</nav><div class="langs" role="group" aria-label="{E(t["langl"])}">{langs}</div><a class="li" href="{LI_M}" {ext} aria-label="{E(li[3])}">{LIG}</a><a class="btn s" href="#contacto">{E(t["talk"])}</a></div></header>
<main id="contenido" tabindex="-1">
<section class="hero dark" id="inicio"><div class="w"><div class="say"><h1>{E(t["h1a"])}<br>{E(t["h1b"])} <em>{E(t["h1c"])}</em></h1><p class="lead">{E(t["sub"])}</p><div class="acts"><a class="btn" href="#contacto">{E(t["talk"])}</a><a class="btn o" href="#evidencia">{E(t["cta2"])}</a></div></div>
{svg("hero.svg",'class="mark" role="img" aria-label="24°"')}<p class="desc">{E(t["foot1"])}</p></div></section>

<section class="why" id="somos"><div class="w"><div class="big">{sym("anat")}</div><div><h2>{E(t["nh"])}</h2><p class="lead">{E(t["np"])}</p><p class="nn">{E(t["nn"])}</p><ul>{symb}</ul></div></div></section>

<section class="ask mist" id="evidencia"><div class="w"><div><h2>{E(t["qh"])}</h2><p class="lead" id="qp">{E(t["qp"])}</p>
<div class="rng"><input type="range" id="lat" min="0" max="100" step="1" value="50" aria-label="{E(t["qlab"])}" aria-describedby="qp"><div class="ends"><span>{E(t["qa"])}</span><span>{E(t["qb"])}</span></div></div></div>
<div class="read"><div class="inst">{sym("inst-s",'id="pt"')}<output for="lat" id="pct">50%</output></div><div id="res"><h3></h3><p></p><a class="tool" href="#"><img alt="" width="56" height="56" src="{b}../img/sc-icon.png"><span><small>{E(t["qstart"])}</small><b></b></span></a></div><p class="sr" id="live" aria-live="polite"></p><a class="dcta" id="todiag" href="{b}diagnostico/{LANGS[l][1]}"><span class="dck">{sym("dcs").replace("<svg ",'<svg width="18" height="18" ',1)}{E(t["xk"])}</span><b class="dch">{xhead(t["xh"])}</b><span class="dcp">{E(t["xp"])}</span><span class="dcgo">{E(t["xgo"])}<i aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg></i></span></a></div></div></section>

<section class="cost"><div class="w"><div class="hd"><h2>{E(t["ch"])}</h2><p class="lead">{E(t["cp"])}</p></div><ul>{cost}</ul></div></section>

<section class="how mist" id="metodo"><div class="w"><div class="hd"><h2>{E(t["mh"])}</h2><p class="lead">{E(t["mp"])}</p></div><ol>{steps}</ol></div></section>

<section class="dirs dark" id="direcciones"><div class="w"><div class="hd"><h2>{E(t["dh"])}</h2><p class="lead">{E(t["dp"])}</p></div>
<div class="comp" id="comp"><div class="rose" role="tablist" aria-label="{E(t["dlab"])}">{sym("needle")}{tabs}</div><div class="panels">{panels}</div></div></div></section>

<section class="by dark" id="compass"><div class="w"><div><p class="lock">Compass <span>by Meridiano 24</span></p><h2>{E(t["coh"])}</h2><p class="lead">{E(t["cop"])}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in t["cof"])}</ul><a class="btn" href="{hub}">{E(t["cobtn"])}</a></div><img src="{b}i/phones.webp" width="1080" height="660" alt="{E(t["phalt"])}" loading="lazy"></div></section>

<section class="us" id="nosotros"><div class="w"><h2>{E(t["ah"])}</h2><p class="lead">{E(t["exp"])}</p><div class="duo">
<article><img src="{b}i/johana.webp" width="600" height="922" alt="Johana Mora Fonseca" loading="lazy"><div><h3>Johana Mora Fonseca</h3><p class="r">{E(t["jr"])}</p><p>{E(t["jb"])}</p><p class="ln"><a href="{LI_J}" {ext}>LinkedIn</a></p></div></article>
<article><img src="{b}i/carlos.webp" width="600" height="922" alt="Carlos Gutiérrez" loading="lazy"><div><h3>Carlos Gutiérrez</h3><p class="r">{E(t["cr"])}</p><p>{E(t["cb"])}</p><p class="ln"><a href="{LI_C}" {ext}>LinkedIn</a><a href="{NOTION[ev]}" {ext}>{E(t["port"])}</a><a href="{FIGMA[ev]}" {ext}>{E(t["fig"])}</a></p></div></article></div>
</div></section>

<section class="lin" id="linkedin"><div class="w"><div><h2>{E(li[0])}</h2><p class="lead">{E(li[1])}</p><a class="btn k" href="{LI_M}" {ext}>{LIG}{E(li[2])}</a></div>
<a class="fan" href="{LI_M}" {ext} tabindex="-1" aria-hidden="true"><img src="{b}i/li-1.webp" width="600" height="750" alt="" loading="lazy"><img src="{b}i/li-2.webp" width="600" height="750" alt="" loading="lazy"><img src="{b}i/li-3.webp" width="600" height="750" alt="" loading="lazy"></a></div></section>

<section class="talk dark" id="contacto"><div class="w"><div class="hd"><h2>{E(t["th"])}</h2><p class="lead">{E(t["tp"])}</p></div><div class="retos">{retos}</div>
<div class="acts"><a class="btn" id="send" href="mailto:{MAIL}">{E(t["send"])}</a><button class="btn o" id="copy" type="button">{E(t["copy"])}</button><span class="sr" id="cst" aria-live="polite"></span></div>
<p class="dstart"><a href="{b}diagnostico/{LANGS[l][1]}">{E(t["dstart"])}</a></p><p class="or"><a href="mailto:{MAIL}">{MAIL}</a><br>{E(t["orli"])} <a href="{LI_M}" {ext}>Meridiano 24</a>, <a href="{LI_J}" {ext}>Johana Mora Fonseca</a>, <a href="{LI_C}" {ext}>Carlos Gutiérrez</a></p></div></section>
</main>
<footer class="dark"><div class="w">{svg("logo-papel.svg",'class="fl" aria-hidden="true"')}<p>{E(t["made"])} <a href="{hub}">Compass by Meridiano 24</a></p><p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a class="fli" href="{LI_M}" {ext}>{LIG}LinkedIn</a></p><p>© 2026 Meridiano 24. {E(t["rights"])}</p><label class="an"><input type="checkbox" data-anopt="1" checked> {E(t["an"])} <span id="umnote" aria-live="polite"></span></label></div></footer>
<script type="application/json" id="d">{data}</script><script src="{b}m24.js?v={V("m24.js")}" defer></script><script src="{b}um.js" defer></script>
</body></html>'''
if __name__=="__main__":
    for l,(_,p) in LANGS.items():
        os.makedirs(f"{ROOT}/{p}",exist_ok=True); open(f"{ROOT}/{p}index.html","w",encoding="utf-8").write(page(l))
    um=open(f"{ROOT}/../um.js",encoding="utf-8").read().replace('APP="hub",TITLE="Compass · Carlos Gutiérrez"','APP="meridiano24",TITLE="Meridiano 24"')
    assert 'APP="meridiano24"' in um; open(f"{ROOT}/um.js","w",encoding="utf-8").write(um)
    print("ok")
