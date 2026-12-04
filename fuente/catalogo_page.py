# Página "Todas las guías" (EN /catalog/, ES /es/catalogo/, PT /pt/catalogo/). Datos: catalogo.json (sync_catalogo.py).
import json, os, html
e = html.escape
DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalogo.json")))

PATH = {"en": "catalog/", "es": "es/catalogo/", "pt": "pt/catalogo/"}
T = {
 "en": dict(nav="All guides", title="All Ponte Guides workbooks: Portuguese and Spanish, for adults, teens and kids",
   desc="Every Ponte Guides title in one place: Brazilian Portuguese and Spanish workbooks, graded short stories, travel, business, Celpe-Bras and kids' activity books.",
   h1="All our guides", lead="{n} titles in four language combinations. The ones marked “Coming soon” are finished and will be in the store shortly.",
   all="All", buy="Hotmart", buy2="Payhip", soon="Coming soon", pages="pages", app="app", club="20 worksheets a month · USD 5/month",
   home="Back to home", tease="All our guides", teasep="Adults, teens and kids: stories, travel, business, everyday Portuguese and Spanish, Celpe-Bras.", teaseb="See all {n} guides",
   combos={"pt-para-es":"Portuguese for Spanish speakers","pt-para-en":"Portuguese for English speakers","es-para-en":"Spanish for English speakers","es-para-pt":"Spanish for Portuguese speakers"},
   series={"guias":"Shortcut guides, app and teacher packs","interactivo":"Interactive practice","profes":"For teachers","dia-a-dia":"Everyday language","turismo":"For travelers","negocios":"Business","celpe-bras":"Celpe-Bras exam","cuentos-adultos":"Short stories for adults","cuentos-teens":"Short stories for teens","cuentos-chicos":"Stories with Tuca, for kids aged 5–10","leyendas":"Brazilian legends, for kids aged 6–11 (color)","clasicos":"Classic fairy tales, for kids aged 6–11 (color)","chicos":"Ponte Kids activity books, ages 4–8","aula":"Classroom posters (primary school)","club":"Club Ponte · monthly, for teachers"}),
 "es": dict(nav="Todas las guías", title="Todas las guías de Ponte Guides: portugués y español para adultos, adolescentes y chicos",
   desc="Todos los títulos de Ponte Guides: cuadernos de portugués de Brasil y de español, cuentos graduados, viajes, negocios, Celpe-Bras y cuadernos de actividades para chicos.",
   h1="Todas nuestras guías", lead="{n} títulos en cuatro combinaciones de idiomas. Los que dicen “Próximamente” ya están terminados y llegan pronto a la tienda.",
   all="Todas", buy="Hotmart", buy2="Payhip", soon="Próximamente", pages="páginas", app="app", club="20 fichas por mes · USD 5/mes",
   home="Volver al inicio", tease="Todas nuestras guías", teasep="Para adultos, adolescentes y chicos: cuentos, viajes, negocios, día a día, Celpe-Bras.", teaseb="Ver las {n} guías",
   combos={"pt-para-es":"Portugués para hispanohablantes","pt-para-en":"Portugués para angloparlantes","es-para-en":"Español para angloparlantes","es-para-pt":"Español para brasileños"},
   series={"guias":"Guías, app y fichas para profes","interactivo":"Práctica interactiva","profes":"Para profes","dia-a-dia":"Día a día","turismo":"Para viajar","negocios":"Negocios","celpe-bras":"Examen Celpe-Bras","cuentos-adultos":"Cuentos para adultos","cuentos-teens":"Cuentos para adolescentes","cuentos-chicos":"Cuentos de Tuca, para chicos de 5 a 10 años","leyendas":"Leyendas de Brasil, para chicos de 6 a 11 años (a color)","clasicos":"Cuentos clásicos, para chicos de 6 a 11 años (a color)","chicos":"Ponte Kids: actividades para chicos de 4 a 8 años","aula":"Carteles para el aula (primaria)","club":"Club Ponte · mensual para profes"}),
 "pt": dict(nav="Todos os materiais", title="Todos os materiais da Ponte Guides: espanhol e português para adultos, adolescentes e crianças",
   desc="Todos os títulos da Ponte Guides: cadernos de espanhol e de português do Brasil, contos graduados, viagem, negócios, Celpe-Bras e atividades para crianças.",
   h1="Todos os nossos materiais", lead="{n} títulos em quatro combinações de idiomas. Os marcados “Em breve” já estão prontos e chegam logo à loja.",
   all="Todos", buy="Hotmart", buy2="Payhip", soon="Em breve", pages="páginas", app="app", club="20 fichas por mês · USD 5/mês",
   home="Voltar ao início", tease="Todos os nossos materiais", teasep="Para adultos, adolescentes e crianças: contos, viagem, negócios, dia a dia, Celpe-Bras.", teaseb="Ver os {n} materiais",
   combos={"pt-para-es":"Português para hispanofalantes","pt-para-en":"Português para falantes de inglês","es-para-en":"Espanhol para falantes de inglês","es-para-pt":"Espanhol para brasileiros"},
   series={"guias":"Guias, app e fichas para professores","interactivo":"Prática interativa","profes":"Para professores","dia-a-dia":"Dia a dia","turismo":"Para viajar","negocios":"Negócios","celpe-bras":"Exame Celpe-Bras","cuentos-adultos":"Contos para adultos","cuentos-teens":"Contos para adolescentes","cuentos-chicos":"Contos da Tuca, para crianças de 5 a 10 anos","leyendas":"Lendas do Brasil, para crianças de 6 a 11 anos (colorido)","clasicos":"Contos clássicos, para crianças de 6 a 11 anos (colorido)","chicos":"Ponte Kids: atividades para crianças de 4 a 8 anos","aula":"Cartazes para a sala de aula (fundamental)","club":"Clube Ponte · mensal para professores"}),
}
SERIES = ["guias","cuentos-adultos","cuentos-teens","cuentos-chicos","leyendas","clasicos","chicos","dia-a-dia","turismo","negocios","celpe-bras","aula","club"]
# combo que va primero según el idioma de la página
FIRST = {"en": ["pt-para-en","es-para-en","pt-para-es","es-para-pt"], "es": ["pt-para-es","pt-para-en","es-para-en","es-para-pt"], "pt": ["es-para-pt","pt-para-es","es-para-en","pt-para-en"]}
LVORD = {"A0":0,"A1":1,"A1–A2":1,"A2–B1":2,"B1":2,"B1–B2":3,"B2":3,"B1+":3,"A1–B2":4,"":5}

def card(p, k, up):
    t = T[k]
    on = p["hot"] or p["pay"]
    btns = "".join(f'<a class="btn sm{"" if i == 0 else " ghost"}" href="{u}">{lab}</a>' for i, (u, lab) in enumerate([(p["hot"], t["buy"]), (p["pay"], t["buy2"])]) if u)
    foot = f'<b class="pr">USD {p["price"]}</b>{btns}' if on else f'<span class="tag">{t["soon"]}</span>'
    meta = " · ".join(x for x in [p["lv"], f'{p["pages"]} {t["pages"]}' if p["pages"] else t["app"] if p["serie"] != "club" else t["club"]] if x)
    return (f'<article class="pc" data-c="{p["combo"]}"><img src="{up}img/cat/{p["img"]}" alt="{e(p["t"])}" width="360" height="509" loading="lazy">'
            f'<h3>{e(p["t"])}</h3><p class="pm">{e(t["combos"][p["combo"]])}<br>{e(meta)}</p><div class="pf">{foot}</div></article>')

def catalog(k, L, ctx):
    t = T[k]; c = L[k]; up = "../" * PATH[k].count("/")
    n = len(DATA)
    alt = "".join(f'<link rel="alternate" hreflang="{L[x]["lang"]}" href="{ctx["BASE"]}{PATH[x]}">' for x in L)
    langs = "".join(f'<a href="{up}{PATH[x]}"{" aria-current=page" if x == k else ""}>{L[x]["name"]}</a>' for x in L)
    chips = f'<button type="button" class="chip" data-f="" aria-pressed="true">{t["all"]}</button>' + "".join(
        f'<button type="button" class="chip" data-f="{cb}" aria-pressed="false">{e(t["combos"][cb])}</button>' for cb in FIRST[k])
    secs = ""
    for s in SERIES:
        items = [p for p in DATA if p["serie"] == s or (s == "guias" and p["serie"] in ("interactivo", "profes"))]
        if not items: continue
        items.sort(key=lambda p: (not (p["hot"] or p["pay"]), LVORD.get(p["lv"], 5), FIRST[k].index(p["combo"]), p["n"]))
        secs += f'<section class="ser" id="{s}"><h2>{e(t["series"][s])}</h2><div class="pg">{"".join(card(p, k, up) for p in items)}</div></section>'
    head = f'''<title>{e(t["title"])}</title><meta name="description" content="{e(t["desc"])}"><link rel="canonical" href="{ctx["BASE"]}{PATH[k]}">{alt}
<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}"><meta property="og:image" content="{ctx["BASE"]}img/cat/p56.jpg">
<meta name="claude:viewport-fit-sides" content="cover"><link rel="icon" href="{up}img/logo.jpg">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet"><link rel="stylesheet" href="{up}style.css">'''
    body = f'''<header class="top band"><a class="brand" href="{up}{c["path"]}"><img src="{up}img/logo.jpg" alt="" width="36" height="36"><span translate="no" class="notranslate">Ponte Guides</span></a><nav aria-label="Language">{langs}</nav></header>
<main class="band cat"><h1>{e(t["h1"])}</h1><p class="lead">{e(t["lead"].format(n=n))}</p><div class="chips" role="group">{chips}</div>{secs}
<p class="note">{e(c["pay"])}</p></main>
<footer class="band"><a href="{up}{c["path"]}">{e(t["home"])}</a><span>© 2026 <span translate="no" class="notranslate">Ponte Guides</span> · {ctx["TAG"][k]}</span><span><a href="mailto:{ctx["EMAIL"]}">{ctx["EMAIL"]}</a> · <a href="{ctx["INSTAGRAM"]}">Instagram</a></span></footer>
<script>(function(){{var b=document.querySelectorAll('.chip');b.forEach(function(x){{x.addEventListener('click',function(){{var f=x.dataset.f;b.forEach(function(y){{y.setAttribute('aria-pressed',String(y===x))}});document.querySelectorAll('.pc').forEach(function(p){{p.hidden=!!f&&p.dataset.c!==f}});document.querySelectorAll('.ser').forEach(function(s){{s.hidden=!s.querySelector('.pc:not([hidden])')}})}})}})}})();</script>'''
    return f'<!doctype html>\n<html lang="{c["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">{head}</head><body>{body}</body></html>'

def teaser(k, up):
    """Banda para la portada: tira de tapas variadas + botón al catálogo."""
    t = T[k]; n = len(DATA)
    pick = {"en": [57, 65, 52, 61, 19, 41], "es": [56, 64, 54, 60, 20, 40], "pt": [59, 67, 55, 63, 22, 18]}[k]
    byn = {p["n"]: p for p in DATA}
    figs = "".join(f'<img src="{up}img/cat/{byn[i]["img"]}" alt="{e(byn[i]["t"])}" width="360" height="509" loading="lazy">' for i in pick if i in byn)
    return (f'<section class="band soon" id="soon"><div class="st"><h2>{e(t["tease"])}</h2><p>{e(t["teasep"])}</p>'
            f'<a class="btn big" href="{up}{PATH[k]}">{e(t["teaseb"].format(n=n))}</a></div><div class="sg six">{figs}</div></section>')

SHOW = {"en": ("Our guides", "{n} titles for adults, teens and kids", "{n} titles", "See all guides"),
        "es": ("Nuestras guías", "{n} títulos para adultos, adolescentes y chicos", "{n} títulos", "Ver todas las guías"),
        "pt": ("Nossos materiais", "{n} títulos para adultos, adolescentes e crianças", "{n} títulos", "Ver todos os materiais")}
def series_band(k, up):
    """Banda de portada: una tarjeta por serie (tapa + nombre + cantidad) que lleva al catálogo."""
    t = T[k]; h, sub, cnt, btn = SHOW[k]
    def mine(s): return [p for p in DATA if p["serie"] == s or (s == "guias" and p["serie"] in ("interactivo", "profes"))]
    tiles = ""
    for s in SERIES:
        items = mine(s)
        if not items: continue
        items.sort(key=lambda p: (not (p["hot"] or p["pay"]), FIRST[k].index(p["combo"]), p["n"]))
        tiles += (f'<a class="st1" href="{up}{PATH[k]}#{s}"><img src="{up}img/cat/{items[0]["img"]}" alt="" width="360" height="509" loading="lazy">'
                  f'<b>{e(t["series"][s])}</b><span>{cnt.format(n=len(items))}</span></a>')
    return (f'<section class="band ours" id="guias"><div class="oh"><div><h2>{e(h)}</h2><p>{e(sub.format(n=len(DATA)))}</p></div>'
            f'<a class="btn" href="{up}{PATH[k]}">{e(btn)}</a></div><div class="stg">{tiles}</div></section>')
