# Genera el sitio de Ponte Guides (EN en la raíz, ES en /es/, PT en /pt/).
# Uso: python3 -I build.py <carpeta_salida> [--preview]
# --preview: la página raíz sale sin <!doctype>/<head> completo (para publicarla como Artifact).
import sys, json, html, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from practica import games, UI
import shutil
import catalogo_page as CP
PLAB = {"en": ("Free practice", "Try it free: two quick games", "Play now"), "es": ("Práctica gratis", "Pruébalo gratis: dos juegos rápidos", "Jugar ahora"), "pt": ("Prática grátis", "Teste grátis: dois jogos rápidos", "Jogar agora")}

BASE = "https://ponteguides.github.io/"   # cambiar cuando el sitio tenga su dirección final
OUT = sys.argv[1]
PREVIEW = "--preview" in sys.argv
UPDATED = "2026-12-04"

PAYHIP = "https://payhip.com/PonteGuides"
PINTEREST = "https://ar.pinterest.com/ponteguides/"
EMAIL = "ponteguides@gmail.com"
INSTAGRAM = "https://www.instagram.com/ponteguides/"
TAG = {"en": "Intercultural bridges", "es": "Puentes interculturales", "pt": "Pontes interculturais"}

# Productos a la venta. Mantener igual que CATALOGO.md.
P = [
 dict(id="guia-en", img="guia-en.jpg", price=14, pages=46, hot="https://go.hotmart.com/M108776698W", pay="https://payhip.com/b/MDI31", aud="en",
  t=dict(en="From Spanish to Brazilian Portuguese", es="From Spanish to Brazilian Portuguese (en inglés)", pt="From Spanish to Brazilian Portuguese (em inglês)"),
  d=dict(en="The shortcut guide for English speakers who already know some Spanish: conversion rules, sounds, 40 false friends, survival phrases and 90+ exercises with answers.",
         es="Guía en inglés para angloparlantes que ya saben español: reglas de conversión, sonidos, falsos amigos y más de 90 ejercicios con soluciones.",
         pt="Guia em inglês para falantes de inglês que já sabem espanhol: regras de conversão, sons, falsos amigos e mais de 90 exercícios com gabarito.")),
 dict(id="guia-es", img="guia-es.jpg", price=9, pages=44, hot="https://go.hotmart.com/W108776631D", pay="https://payhip.com/b/CHhz0", aud="es",
  t=dict(en="Del español al portugués de Brasil (in Spanish)", es="Del español al portugués de Brasil", pt="Del español al portugués de Brasil (em espanhol)"),
  d=dict(en="The same shortcut method, written in Spanish for native Spanish speakers learning Brazilian Portuguese.",
         es="Para hispanohablantes: lo que cambia del español al portugués, sin empezar de cero. Reglas, pronunciación, falsos amigos, frases útiles y ejercicios con soluciones.",
         pt="O mesmo método, escrito em espanhol para hispanofalantes que aprendem português do Brasil.")),
 dict(id="pack-ple", img="pack-ple.jpg", price=12, pages=51, hot="https://go.hotmart.com/Y108776674P", pay="https://payhip.com/b/7zRBP", aud="profe",
  t=dict(en="Portuguese for Spanish speakers A1–A2: 40 teacher worksheets", es="Portugués para hispanohablantes A1–A2: 40 fichas para profes", pt="Português para hispanofalantes A1–A2: 40 fichas para professores"),
  d=dict(en="Ready-to-print classroom worksheets for teachers of Portuguese whose students speak Spanish. Answer keys included.",
         es="Fichas listas para imprimir para profes de portugués con alumnos hispanohablantes: portuñol, falsos amigos, juegos y soluciones.",
         pt="Fichas prontas para imprimir para professores de português com alunos hispanofalantes. Com gabarito.")),
 dict(id="pack-ele", img="pack-ele.jpg", price=10, pages=51, hot="https://go.hotmart.com/L108776561T", pay=None, aud="profe",
  t=dict(en="Spanish for Brazilians A1–A2: 40 teacher worksheets", es="Español para brasileños A1–A2: 40 fichas para profes", pt="Espanhol para brasileiros A1–A2: 40 fichas prontas"),
  d=dict(en="Ready-to-print worksheets for teachers of Spanish in Brazil, written in Portuguese and Spanish. Answer keys included.",
         es="Fichas listas para imprimir para profes de español en Brasil, con consignas en portugués y soluciones.",
         pt="Fichas prontas para imprimir para professores de espanhol no Brasil: portunhol, falsos amigos, jogos e gabarito.")),
]
SOON = [("neg-pt-en.jpg","Business Portuguese 1"),("neg-pt-es.jpg","Português para negócios 1"),("neg-es-en.jpg","Business Spanish 1"),("neg-es-pt.jpg","Espanhol para negócios 1")]

L = {
 "en": dict(path="", lang="en", name="English",
  title="Ponte Guides: Brazilian Portuguese and Spanish workbooks for people who already speak the other",
  desc="Printable guides and workbooks that teach Brazilian Portuguese from Spanish and Spanish from Portuguese. Written by a teacher of both languages. Instant PDF download.",
  h1="You already know half of it.", lead="Workbooks that take you from Spanish to Brazilian Portuguese, or from Portuguese to Spanish, by showing only what changes.",
  cta="See the guides", who="Pick your way across", ways=[("I speak English and some Spanish","Start with the shortcut guide in English.","#guia-en"),("Hablo español","Empezá por la guía en español.","es/#guia-es"),("Falo português","Veja os cadernos de espanhol.","pt/"),("I teach languages","Ready-to-print worksheet packs.","#pack-ple")],
  shop="Guides for sale", pdf="PDF", pages="pages", buy="Buy on Hotmart", buy2="Payhip", soon="Coming next: the Business series", soonp="Four business workbooks, one for each language pair. Notes from the same teacher, real emails and meetings.",
  faqh="Questions", about="About Ponte Guides", abouttx="Ponte Guides makes study materials between Spanish and Brazilian Portuguese. The books are planned by a teacher of Portuguese and Spanish as foreign languages, with contrast work, answer keys and clear CEFR levels. No subscriptions: you buy a PDF once and keep it.",
  pay="Secure checkout by Hotmart and Payhip. Card and PayPal accepted; options vary by country.", upd="Updated",
  faq=[("How do I get the file?","Right after payment you get an email with your download link. On Hotmart it is also under “My purchases”. Check your spam folder if you can't find it."),
       ("Is it a printed book?","No, it is a PDF you can read on screen or print. Paperback editions will be sold on Amazon."),
       ("Which level do I need?","Each workbook shows its level on the cover (A1–A2, B1, B2). Starting from zero? Pick A1–A2."),
       ("Can I use it with my students?","Yes, you may print copies for your own classes. Sharing or reselling the file is not allowed."),
       ("Are answers included?","Yes, every activity has its answer key at the end."),
       ("What if something goes wrong?","Write to ponteguides@gmail.com or message us through the store where you bought it, and we will fix it. On Hotmart you can request a refund yourself within the guarantee period.")]),
 "es": dict(path="es/", lang="es", name="Español",
  title="Ponte Guides: guías y cuadernos de portugués de Brasil para hispanohablantes",
  desc="Guías y cuadernos en PDF para pasar del español al portugués de Brasil, y fichas para profes de portugués y de español. Hechos por una profesora de ambas lenguas.",
  h1="Ya sabes la mitad.", lead="Guías y cuadernos para pasar del español al portugués de Brasil mostrándote solo lo que cambia.",
  cta="Ver las guías", who="Elige tu camino", ways=[("Hablo español","Empieza por la guía en español.","#guia-es"),("Soy profe de portugués","40 fichas listas para imprimir.","#pack-ple"),("I speak English","Guide in English.","../#guia-en"),("Falo português","Cadernos de espanhol.","../pt/")],
  shop="Guías a la venta", pdf="PDF", pages="páginas", buy="Comprar en Hotmart", buy2="Payhip", soon="Lo próximo: serie Negocios", soonp="Cuatro cuadernos de negocios, uno por combinación de idiomas: e-mails, llamadas y reuniones reales.",
  faqh="Preguntas frecuentes", about="Sobre Ponte Guides", abouttx="Ponte Guides crea materiales de estudio entre el español y el portugués de Brasil. Los diseña una profesora de portugués y de español como lengua extranjera, con trabajo de contraste, soluciones y niveles del MCER claros. Sin suscripciones: compras el PDF una vez y es tuyo.",
  pay="Pago seguro con Hotmart y Payhip. Tarjeta y PayPal; las opciones varían según el país.", upd="Actualizado",
  faq=[("¿Cómo recibo el archivo?","Al pagar, la tienda te envía un correo con el enlace de descarga. En Hotmart también está en “Mis compras”. Si no lo ves, revisa el spam."),
       ("¿Es un libro físico?","No. Es un PDF para ver en pantalla o imprimir. Las ediciones en papel se venderán en Amazon."),
       ("¿Qué nivel necesito?","Cada cuaderno indica el nivel en la tapa (A1–A2, B1, B2). Si empiezas de cero, elige A1–A2."),
       ("¿Puedo usarlo con mis alumnos?","Sí, puedes imprimir copias para tus clases. No se permite compartir ni revender el archivo."),
       ("¿Tiene soluciones?","Sí, todas las actividades traen las soluciones al final."),
       ("¿Y si tengo un problema?","Escríbenos a ponteguides@gmail.com o por la tienda donde compraste, y lo resolvemos. En Hotmart puedes pedir el reembolso tú mismo dentro del plazo de garantía.")]),
 "pt": dict(path="pt/", lang="pt-BR", name="Português",
  title="Ponte Guides: espanhol para brasileiros e fichas para professores",
  desc="Cadernos e fichas em PDF de espanhol para brasileiros e de português para hispanofalantes. Feitos por uma professora das duas línguas.",
  h1="Você já sabe metade.", lead="Cadernos e fichas que levam do português ao espanhol mostrando só o que muda.",
  cta="Ver os materiais", who="Escolha seu caminho", ways=[("Sou professor de espanhol","40 fichas prontas para imprimir.","#pack-ele"),("Falo português","Contos, viagem, negócios e dia a dia em espanhol.","catalogo/"),("Hablo español","Guía en español.","../es/#guia-es"),("I speak English","Guide in English.","../#guia-en")],
  shop="Materiais à venda", pdf="PDF", pages="páginas", buy="Comprar na Hotmart", buy2="Payhip", soon="Em breve: série Negócios", soonp="Quatro cadernos de negócios, um para cada par de idiomas: e-mails, ligações e reuniões reais.",
  faqh="Perguntas frequentes", about="Sobre a Ponte Guides", abouttx="A Ponte Guides cria materiais entre o espanhol e o português do Brasil. Eles são planejados por uma professora de português e de espanhol como línguas estrangeiras, com contraste entre as línguas, gabarito e níveis do QECR. Sem assinatura: você compra o PDF uma vez e ele é seu.",
  pay="Pagamento seguro pela Hotmart e pela Payhip. Cartão, Pix e PayPal conforme o país.", upd="Atualizado",
  faq=[("Como recebo o arquivo?","Logo após o pagamento você recebe um e-mail com o link. Na Hotmart ele também fica em “Minhas compras”. Confira o spam."),
       ("É um livro impresso?","Não. É um PDF para ler na tela ou imprimir."),
       ("Qual nível eu preciso?","Cada caderno mostra o nível na capa (A1–A2, B1, B2). Começando do zero? Escolha A1–A2."),
       ("Posso usar com meus alunos?","Sim, você pode imprimir cópias para as suas aulas. Não é permitido compartilhar nem revender o arquivo."),
       ("Tem gabarito?","Sim, todas as atividades têm gabarito no final."),
       ("E se tiver algum problema?","Escreva para ponteguides@gmail.com ou fale com a gente pela loja onde comprou, e resolvemos. Na Hotmart você mesmo pode pedir reembolso dentro do prazo de garantia.")]),
}
ORDER = {"en": ["guia-en","pack-ple","guia-es","pack-ele"], "es": ["guia-es","pack-ple","guia-en","pack-ele"], "pt": ["pack-ele","pack-ple","guia-es","guia-en"]}
PAIRS = [("ciudad","cidade"),("noche","noite"),("hablar","falar"),("llamar","chamar"),("hay","tem"),("mucho","muito")]

e = html.escape

def bridge():
    # escena: dos orillas, un puente de arco con tablones-palabra
    planks = "".join(f'<g class="pl" style="--i:{i}"><rect x="{170+i*110}" y="196" width="100" height="40" rx="5"/><text x="{220+i*110}" y="213">{a}</text><text class="b" x="{220+i*110}" y="229">{b}</text></g>' for i,(a,b) in enumerate(PAIRS))
    hangers = "".join(f'<line x1="{x}" y1="{236-148*(1-((x-500)/360)**2):.0f}" x2="{x}" y2="196"/>' for x in range(180,830,40) if 236-148*(1-((x-500)/360)**2) < 190)
    return f'''<svg viewBox="0 0 1000 330" preserveAspectRatio="xMidYMax meet" role="img" aria-label="Bridge from Spanish to Portuguese">
<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a6a50"/><stop offset="1" stop-color="#163a2b"/></linearGradient></defs>
<rect y="250" width="1000" height="80" fill="url(#w)"/>
<g fill="#295f48" opacity=".9">{"".join(f'<rect x="{30+i*190}" y="{262+(i%3)*18}" width="{60+(i*37)%50}" height="3" rx="1.5"/>' for i in range(6))}</g>
<path d="M0 200 Q60 190 140 196 L170 236 L170 330 L0 330Z" fill="#163a2b"/><path d="M1000 200 Q940 190 860 196 L830 236 L830 330 L1000 330Z" fill="#163a2b"/>
<text class="bank" x="70" y="186">ES</text><text class="bank" x="930" y="186">PT</text>
<path class="arch" d="M140 236 Q500 -60 860 236" />
<g class="hg">{hangers}</g>
<rect x="140" y="236" width="720" height="10" fill="#e8b923"/>
<g class="planks">{planks}</g>
</svg>'''

def page(k):
    c = L[k]; up = "../" if c["path"] else ""
    byid = {p["id"]: p for p in P}
    alt = "".join(f'<link rel="alternate" hreflang="{L[x]["lang"]}" href="{BASE}{L[x]["path"]}">' for x in L) + f'<link rel="alternate" hreflang="x-default" href="{BASE}">'
    ld = [{"@context":"https://schema.org","@type":"Organization","name":"Ponte Guides","url":BASE,"logo":BASE+"img/logo.jpg","sameAs":[PAYHIP,PINTEREST,INSTAGRAM],"email":EMAIL,"slogan":TAG[k]}]
    for pid in ORDER[k]:
        p = byid[pid]
        ld.append({"@context":"https://schema.org","@type":"Product","name":p["t"][k],"description":p["d"][k],"image":BASE+"img/"+p["img"],"brand":{"@type":"Brand","name":"Ponte Guides"},
                   "offers":{"@type":"Offer","price":str(p["price"]),"priceCurrency":"USD","availability":"https://schema.org/InStock","url":p["hot"]}})
    ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in c["faq"]]})
    cards = ""
    for pid in ORDER[k]:
        p = byid[pid]
        b2 = f'<a class="btn ghost" href="{p["pay"]}">{c["buy2"]}</a>' if p["pay"] else ""
        cards += f'''<article class="card" id="{p["id"]}"><img src="{up}img/{p["img"]}" alt="{e(p["t"][k])}" width="480" height="640" loading="lazy">
<div class="cb"><h3>{e(p["t"][k])}</h3><p class="meta"><span>{c["pdf"]}</span><span>{p["pages"]} {c["pages"]}</span></p><p>{e(p["d"][k])}</p>
<div class="buy"><b class="pr">USD {p["price"]}</b><a class="btn" href="{p["hot"]}">{c["buy"]}</a>{b2}</div></div></article>'''
    ways = "".join(f'<a class="way" href="{h}"><b>{e(a)}</b><span>{e(b)}</span></a>' for a,b,h in c["ways"])
    soon = "".join(f'<figure><img src="{up}img/{i}" alt="{e(n)}" width="480" height="679" loading="lazy"><figcaption>{e(n)}</figcaption></figure>' for i,n in SOON)
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in c["faq"])
    langs = "".join(f'<a href="{up}{L[x]["path"]}"{" aria-current=page" if x==k else ""}>{L[x]["name"]}</a>' for x in L)
    head = f'''<title>{e(c["title"])}</title>
<meta name="description" content="{e(c["desc"])}"><link rel="canonical" href="{BASE}{c["path"]}">{alt}
<meta property="og:title" content="{e(c["title"])}"><meta property="og:description" content="{e(c["desc"])}"><meta property="og:image" content="{BASE}img/{byid[ORDER[k][0]]["img"]}"><meta property="og:type" content="website">
<meta name="claude:viewport-fit-sides" content="cover"><link rel="icon" href="{up}img/logo.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''
    body = f'''<header class="top band"><a class="brand" href="{up}{c["path"]}"><img src="{up}img/logo.jpg" alt="" width="36" height="36"><span translate="no" class="notranslate">Ponte Guides</span></a><nav aria-label="Language"><a class="plink" href="{up}{CP.PATH[k]}">{CP.T[k]["nav"]}</a><a class="plink" href="{up}{UI[k]["path"]}">{PLAB[k][0]}</a>{langs}</nav></header>
<section class="hero band"><div class="ht"><h1>{e(c["h1"])}</h1><p>{e(c["lead"])}</p><div class="hb"><a class="btn big" href="{up}{CP.PATH[k]}">{CP.SHOW[k][3]}</a><a class="btn big line" href="{up}{UI[k]["path"]}">{PLAB[k][0]}</a></div></div><div class="scene">{bridge()}</div></section>
{CP.series_band(k, up)}
<section class="band promo"><div><h2>{PLAB[k][1]}</h2><p>{e(UI[k]["lead"])}</p></div><a class="btn big" href="{up}{UI[k]["path"]}">{PLAB[k][2]}</a></section>
<section class="band ways"><h2>{c["who"]}</h2><div class="wg">{ways}</div></section>
<section class="band" id="shop"><h2>{c["shop"]}</h2><div class="grid">{cards}</div><p class="note">{e(c["pay"])}</p></section>
<section class="band faq"><div><h2>{c["faqh"]}</h2>{faq}</div><div><h2>{c["about"]}</h2><p>{e(c["abouttx"])}</p><p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{PAYHIP}">payhip.com/PonteGuides</a> · <a href="{INSTAGRAM}">Instagram @ponteguides</a> · <a href="{PINTEREST}">Pinterest</a></p></div></section>
<footer class="band"><span>© 2026 <span translate="no" class="notranslate">Ponte Guides</span> · {TAG[k]}</span><span><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{INSTAGRAM}">Instagram</a></span><span>{c["upd"]} {UPDATED}</span></footer>'''
    if PREVIEW and k == "en":
        return head + body
    return f'<!doctype html>\n<html lang="{c["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">{head}</head><body>{body}</body></html>'

for k, c in L.items():
    d = os.path.join(OUT, c["path"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(k))
def practice(k):
    c = L[k]; u = UI[k]; up = "../" * u["path"].count("/")
    langs = "".join(f'<a href="{up}{UI[x]["path"]}"{" aria-current=page" if x==k else ""}>{L[x]["name"]}</a>' for x in L)
    alt = "".join(f'<link rel="alternate" hreflang="{L[x]["lang"]}" href="{BASE}{UI[x]["path"]}">' for x in L)
    data = dict(ui={x: u[x] for x in ("right","wrong","next","again","score","of","best","done")}, games=games(k))
    tabs = "".join(f'<button type="button" class="tab" data-g="{i}" aria-pressed="{str(i==0).lower()}">{e(g["title"])}</button>' for i,g in enumerate(data["games"]))
    head = f'''<title>{e(u["title"])}</title><meta name="description" content="{e(u["desc"])}"><link rel="canonical" href="{BASE}{u["path"]}">{alt}
<meta property="og:title" content="{e(u["title"])}"><meta property="og:description" content="{e(u["desc"])}"><meta property="og:image" content="{BASE}img/logo.jpg">
<meta name="claude:viewport-fit-sides" content="cover"><link rel="icon" href="{up}img/logo.jpg">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet"><link rel="stylesheet" href="{up}style.css">'''
    body = f'''<header class="top band"><a class="brand" href="{up}{c["path"]}"><img src="{up}img/logo.jpg" alt="" width="36" height="36"><span translate="no" class="notranslate">Ponte Guides</span></a><nav aria-label="Language">{langs}</nav></header>
<main class="play band"><div class="pi"><h1>{e(u["h1"])}</h1><p>{e(u["lead"])}</p><div class="tabs" role="group">{tabs}</div></div>
<section class="game" aria-live="polite"><div class="gh"><div><h2 id="gt">—</h2><p id="gs" class="gsub"></p></div><p class="sc"><span id="sn">0</span>/<span id="st">10</span></p></div>
<div class="bar"><i id="pb"></i></div><p class="ask" id="ask"></p><div class="opts" id="opts"></div>
<div class="fb" id="fb" hidden><p id="fbt"></p><button type="button" class="btn" id="nx">{e(u["next"])}</button></div>
<div class="end" id="end" hidden><p class="big" id="et"></p><p id="eb"></p><button type="button" class="btn" id="ag">{e(u["again"])}</button>
<div class="cta"><p>{e(u["cta"])}</p><a class="btn" href="{up}{c["path"]}{u["ctah"].replace("../","")}">{e(u["ctab"])}</a></div></div></section></main>
<footer class="band"><a href="{up}{c["path"]}">{e(u["back"])}</a><span>© 2026 <span translate="no" class="notranslate">Ponte Guides</span> · {TAG[k]}</span><span><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{INSTAGRAM}">Instagram</a></span></footer>
<script type="application/json" id="pdata">{json.dumps(data, ensure_ascii=False).replace("</","<\\/")}</script><script src="{up}practica.js"></script>'''
    return f'<!doctype html>\n<html lang="{c["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">{head}</head><body>{body}</body></html>'

for k in L:
    d = os.path.join(OUT, UI[k]["path"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(practice(k))
open(os.path.join(OUT, "google866f2d7a24bced29.html"), "w").write("google-site-verification: google866f2d7a24bced29.html")  # Search Console
CTX = dict(BASE=BASE, TAG=TAG, EMAIL=EMAIL, INSTAGRAM=INSTAGRAM)
for k in L:
    d = os.path.join(OUT, CP.PATH[k]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(CP.catalog(k, L, CTX))
for f in ("style.css", "practica.js"): shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), f), OUT)
shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img-cat"), os.path.join(OUT, "img", "cat"), dirs_exist_ok=True)
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{c['path']}</loc><lastmod>{UPDATED}</lastmod></url>" for c in list(L.values()) + list(UI.values()) + [dict(path=x) for x in CP.PATH.values()]) + "</urlset>\n")
print("ok", OUT)
