# Marca un producto como a la venta en CATALOGO.md: python3 -I marcar_venta.py <n> <url_payhip>
import sys, re
n, url = sys.argv[1], sys.argv[2]
p = "/mnt/project-files/CATALOGO.md"; L = open(p).read().split("\n")
for i, l in enumerate(L):
    if re.match(rf"^\| {n} \|", l):
        c = l.split("|"); w = c[7].strip()
        c[7] = " " + (f"Payhip {url}" if w.startswith("Sin publicar") else (w + f" · Payhip {url}" if url not in w else w)) + " "
        L[i] = "|".join(c); print(L[i][:200])
open(p, "w").write("\n".join(L))
