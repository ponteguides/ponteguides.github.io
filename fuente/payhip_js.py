# Genera el JS para completar el formulario de Payhip: python3 -I payhip_js.py <n> [nombre] [linea_formato]
import sys, json, subprocess, os
n = sys.argv[1]
d = json.loads(subprocess.check_output([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "payhip_ficha.py"), n]))
name = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else d["name"]
html = d["html"] + (f"<p><em>{sys.argv[3]}</em></p>" if len(sys.argv) > 3 and "PDF" not in d["html"] else "")
print("""function setv(sel,v){const i=document.querySelector(sel);Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,v);i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}));}
setv('input[name=p_name]',%s);setv('input[name=p_price]',%s);
document.querySelector('.ql-container').__quill.clipboard.dangerouslyPasteHTML(%s);
const b=[...document.querySelectorAll('a,button,span,div')].find(x=>x.innerText&&x.innerText.trim()==='Upload product file'&&x.children.length<3);b.style.outline='5px solid #FFD400';
const s=document.querySelectorAll('input[type=file]')[1].parentElement;const r=s.getBoundingClientRect();const el=document.elementsFromPoint(r.x+r.width/2,r.y+r.height/2).find(e=>!s.contains(e)&&e!==s);(el.closest('a,button,div')||el).style.outline='5px solid #FFD400';b.scrollIntoView({block:'center'});document.querySelector('input[name=p_name]').value+' | '+document.querySelector('input[name=p_price]').value""" % (json.dumps(name, ensure_ascii=False), json.dumps(d["price"]), json.dumps(html, ensure_ascii=False)))
