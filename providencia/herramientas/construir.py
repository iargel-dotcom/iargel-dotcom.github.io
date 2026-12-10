"""Construye una edición de ProvidencIA.
Uso: python3 construir.py edicion.json SALIDA_DIR [--base-url https://iargel-dotcom.github.io/providencia/AAAA-MM/]
Requiere: npm i qrcode-generator@1.4.4 @fontsource/gloock @fontsource/figtree en NODE_DIR (variable de entorno, por defecto ./node_modules)
Produce en SALIDA_DIR: artifact.html (para publicar como artifact), index.html (para GitHub Pages) y _render.html (solo para generar PDF e imagen; no se publica).
"""
import json,sys,os,html
here=os.path.dirname(os.path.abspath(__file__))
src,out=sys.argv[1],sys.argv[2]
base=sys.argv[sys.argv.index('--base-url')+1] if '--base-url' in sys.argv else ''
nd=os.path.abspath(os.environ.get('NODE_DIR','node_modules'))
os.makedirs(out,exist_ok=True)
t=open(os.path.join(here,'plantilla.html')).read()
d=json.load(open(src))
if base: d['url_edicion']=base
js=json.dumps(d,ensure_ascii=False).replace('</','<\\/')
lib=open(os.path.join(nd,'qrcode-generator','qrcode.js')).read()
body=t.replace('__DATA__',js).replace('<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>','<script>'+lib+'</script>')
tit=f"ProvidencIA N.º {d['numero']} · {d['periodo']}"
desc=f"Boletín mensual de IA y derecho en Colombia, por {d['autora']}."
body=body.replace('<meta property="og:title" content="ProvidencIA">',f'<meta property="og:title" content="{html.escape(tit)}">')
body=body.replace('<meta property="og:description" content="Boletín mensual de inteligencia artificial y derecho en Colombia.">',f'<meta property="og:description" content="{html.escape(desc)}">')
if base:
    body=body.replace('<meta property="og:title"',f'<meta property="og:url" content="{base}">\n<meta property="og:image" content="{base}og.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:type" content="article">\n<meta property="og:title"',1)
open(os.path.join(out,'artifact.html'),'w').write(body)
def page(b): return '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'+b.replace('<div class="desk">','</head><body>\n<div class="desk">',1)+'\n</body></html>\n'
open(os.path.join(out,'index.html'),'w').write(page(body))
F=os.path.join(nd,'@fontsource')
ff=f"@font-face{{font-family:Gloock;src:url(file://{F}/gloock/files/gloock-latin-400-normal.woff2)}}"
for w in (400,500,600,700,800): ff+=f"@font-face{{font-family:Figtree;font-weight:{w};src:url(file://{F}/figtree/files/figtree-latin-{w}-normal.woff2)}}"
open(os.path.join(out,'_render.html'),'w').write(page(body.replace('<style>','<style>'+ff,1)))
print('ok',out)
