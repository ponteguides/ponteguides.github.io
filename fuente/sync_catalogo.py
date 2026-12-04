# Lee /mnt/project-files/CATALOGO.md y las portadas, y genera fuente/catalogo.json + img/cat/*.jpg
# Uso: python3 -I fuente/sync_catalogo.py   (desde /mnt/project-files/sitio-ponte-guides)
# Correr cada vez que se publique o termine un producto; después build.py.
import re, json, os, glob
from PIL import Image
ROOT = "/mnt/project-files"
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "img-cat")          # build.py lo copia a <out>/img/cat/
os.makedirs(IMG, exist_ok=True)

SKIP = {31, 75, 76}                       # Club Ponte: membresía, va aparte
FIXED = {                         # productos fuera de productos/<serie>/
 1: ("guias", "pt-para-en", "producto-portugues/portada.png"),
 2: ("guias", "pt-para-es", "producto-portugues/portada-es.png"),
 3: ("profes", "pt-para-es", "pack-actividades/portada-pack.png"),
 4: ("profes", "es-para-pt", "pack-ele-brasil/pack-ELE-brasil-portada-2026-12-03.png"),
}
def clean_title(t):
    m = re.search(r"\((Business Spanish \d|Espanhol para negócios \d)\)", t)
    if m: return m.group(1) + " · " + re.sub(r"^Español para Negocios \d · ", "", t[:m.start()]).strip()
    t = re.sub(r"\s*\((leyendas del folclore|10 cuentos clásicos|Caperucita, tres)[^)]*\)", "", t)
    t = re.sub(r"\s*\((guía|cuentos[^)]*|tomo 0[^)]*|Ponte Kids[^)]*|cuaderno de preparación|exam workbook|curso en 8[^)]*|8-lesson[^)]*|membresía[^)]*)\)", "", t)
    t = re.sub(r"\s*\((A1–A2|A2–B1|B1–B2)\)", "", t)
    return t.strip()
def level(t):
    if "Celpe" in t: return "B1+"
    m = re.search(r"\b(A1–B2|A1–A2|A2–B1|B1–B2|A1|B1|B2)\b", t)
    if "desde cero" in t or "from Scratch" in t or "do zero" in t: return "A0"
    return m.group(1) if m else ""
def thumb(n, cover):
    if not cover or not os.path.exists(cover): return None
    im = Image.open(cover).convert("RGB"); im.thumbnail((360, 520))
    im.save(os.path.join(IMG, f"p{n}.jpg"), "JPEG", quality=78, optimize=True); return f"p{n}.jpg"
out = []
for line in open(os.path.join(ROOT, "CATALOGO.md")):
    if not re.match(r"^\| \d", line): continue
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if not c[0].isdigit():                                # tabla "Nuevos formatos"
        if c[0].startswith("68"):
            out.append(dict(n=68, t="Práctica interactiva: portugués para hispanohablantes", serie="interactivo", combo="pt-para-es", lv="A1–A2",
                            pages=None, price="5", hot=None, pay=(re.search(r"https://payhip\.com/b/\S+", c[2]) or [None])[0], img=thumb(68, os.path.join(ROOT, "productos/interactivo/interactivo-pt-para-es/portada/interactivo-pt-para-es-portada-2026-12-04.png"))))
        continue
    n = int(c[0])
    if n in SKIP: continue
    title, pages, price, where, folder = c[1], c[4], c[5], c[6], c[-1]
    hot = re.search(r"https://go\.hotmart\.com/\S+", where)
    pay = re.search(r"https://payhip\.com/b/\S+", where)
    if n in FIXED:
        serie, combo, cover = FIXED[n]; cover = os.path.join(ROOT, cover)
    else:
        m = re.search(r"productos/([^/]+)/([^/ ]+)/", folder)
        if not m: continue
        serie, code = m.group(1), m.group(2)
        cm = re.search(r"(pt|es)-para-(es|en|pt)", code); combo = cm.group(0) if cm else "pt-para-es"
        if serie == "cuentos":
            serie = "cuentos-" + code.rsplit("-", 1)[1]
            if serie == "cuentos-folclore" or "folclore" in code: serie = "leyendas"
            if "classicos" in code: serie = "clasicos"           # cuentos-adultos / teens / chicos
        covers = [p for p in glob.glob(os.path.join(ROOT, "productos", m.group(1), code, "portada", "*.png")) if not re.search(r"kdp|cuadrad|pin", p, re.I)]
        cover = sorted(covers)[-1] if covers else None
    img = thumb(n, cover)
    pm = re.search(r"\d+", pages)
    out.append(dict(n=n, t=clean_title(title), serie=serie, combo=combo, lv=level(title),
                    pages=int(pm.group(0)) if pm else None, price=re.sub(r"[^\d]", "", price) or None,
                    hot=hot.group(0) if hot else None, pay=pay.group(0) if pay else None, img=img))
# Club Ponte (31): membresía mensual para profes, una entrada por versión
CLUB = "productos/club/club-2026-12-fiestas/portada/club-{}-2026-12-portada.png"
for i, cb in enumerate(["pt-para-es", "pt-para-en", "es-para-en", "es-para-pt"]):
    out.append(dict(n=31, t={"pt-para-es": "Club Ponte: fichas mensuales para profes de portugués", "pt-para-en": "Club Ponte: monthly worksheets for Portuguese teachers",
                             "es-para-en": "Club Ponte: monthly worksheets for Spanish teachers", "es-para-pt": "Clube Ponte: fichas mensais para professores de espanhol"}[cb],
                    serie="club", combo=cb, lv="", pages=None, price="5", hot=None, pay=None, img=thumb(f"31{'abcd'[i]}", os.path.join(ROOT, CLUB.format(cb)))))
json.dump(out, open(os.path.join(HERE, "catalogo.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "productos;", sum(1 for x in out if x["hot"] or x["pay"]), "a la venta;", sum(1 for x in out if not x["img"]), "sin portada")
