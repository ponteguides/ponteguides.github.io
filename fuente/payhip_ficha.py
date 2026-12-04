# Arma nombre, precio y descripción HTML para cargar un producto en Payhip desde su venta/*.md.
# Uso: python3 -I payhip_ficha.py <n>   -> JSON {name, price, html}
import sys, re, json, glob, os, html as H
ROOT = "/mnt/project-files"
cat = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalogo.json")))
n = int(sys.argv[1]); p = next(x for x in cat if x["n"] == n)
row = next(l for l in open(f"{ROOT}/CATALOGO.md") if re.match(rf"^\| {n} \|", l))
folder = re.search(r"productos/[^ |]+?/[^ |/]+/", row)
md = open(sorted(glob.glob(f"{ROOT}/{folder.group(0)}venta/*.md"))[0]).read() if folder else open(f"{ROOT}/pack-ele-brasil/pagina-de-venta.md").read()

def sec(md, names):
    for nm in names:
        m = re.search(rf"^##+ {nm}[^\n]*\n(.*?)(?=^## |\Z)", md, re.M | re.S)
        if m: return m.group(1).strip()
    return ""
def inline(t):
    t = H.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"(?<!\*)\*(?!\s)(.+?)\*", r"<em>\1</em>", t)
def md2html(t):
    out, ul = [], False
    for ln in t.split("\n"):
        s = ln.strip()
        if s.startswith(">"): s = s.lstrip("> ").strip()
        if re.match(r"^[-•] ", s):
            if not ul: out.append("<ul>"); ul = True
            out.append(f"<li>{inline(s[2:])}</li>"); continue
        if ul: out.append("</ul>"); ul = False
        if not s or s.startswith("```"): continue
        if s.startswith("#"): out.append(f"<p><strong>{inline(s.lstrip('#').strip())}</strong></p>")
        else: out.append(f"<p>{inline(s)}</p>")
    if ul: out.append("</ul>")
    return "".join(out)

desc = sec(md, ["Descripción para la tienda", "Descripción \\(copiar", "Descripción", "Description"])
title = sec(md, ["Título", "Title"]).split("\n")[0].strip("*` ") or re.sub(r"^#\s*(Página de venta\s*[·:]\s*)?", "", md.split("\n")[0]).strip()
sub = sec(md, ["Frase corta"]).split("\n")[0].strip("*` ")
m = re.search(r"\*\*Subt[ií]tulo:\*\*\s*(.+)", md)
if m and not sub: sub = m.group(1).strip()
name = title if len(title) > 40 or not sub or len(sub) > 60 else f"{title} · {sub}"
if n == 4: name = "Espanhol para brasileiros A1–A2: 40 fichas prontas para imprimir"
h = md2html(desc)
fm = re.search(r"Formato: PDF imprimible de (\d+) páginas \(8\.5 x 11 in\)\. Entrega inmediata\.", h)
if fm and p["combo"].endswith("-en"): h = h.replace(fm.group(0), f"Format: printable {fm.group(1)}-page PDF (8.5 x 11 in). Instant download.")
if fm and p["combo"] == "es-para-pt": h = h.replace(fm.group(0), f"Formato: PDF para imprimir de {fm.group(1)} páginas (8,5 x 11 pol.). Download imediato.")
print(json.dumps(dict(name=name[:140], price=p["price"], html=h, img=p["img"]), ensure_ascii=False))
