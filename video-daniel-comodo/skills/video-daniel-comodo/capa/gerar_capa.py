"""Capa de Reel/post do Instagram (1080x1920) no padrão da Cômodo: título em Tusker Grotesk, linhas justificadas pela TINTA
(todas com a mesma largura, mesmas bordas), bloco centralizado, objetos 3D (three.js, renderizados no computador, sem API paga).

Uso:
  python gerar_capa.py capa.json [--fonte CAMINHO/tusker-grotesk-3700-bold.ttf]
capa.json:
{
 "saida": "CMD153_capa.png",
 "fundo": "laranja",                      // laranja | escuro | claro  (VARIE em relação à capa anterior)
 "largura": 640,                          // largura de tinta do bloco (px); 700 em títulos curtos
 "deslocamento_y": 0,                     // 0 = centralizado na vertical
 "linhas": [["APROXIMADAMENTE","base"],["650","alt"],["OPORTUNIDADES DE VENDA","base"],["PELO INSTAGRAM","alt"]],   // papel: base | alt | dest (destaque) ou #hex
 "objetos": [                             // DOIS elementos 3D, em cantos opostos, sem tocar o texto
   {"img":"three3d/balao_msg.png","css":"left:60px;top:80px;width:430px;transform:rotate(-7deg)"},
   {"img":"three3d/heart.png","css":"right:50px;bottom:24px;width:380px;transform:rotate(8deg)"}]
}
Objetos 3D: python three3d/run3d.py three3d/balao_msg.html three3d/balao_msg.png (também heart, loja, album, popup).
O gerar_capa recorta o PNG pela caixa do alfa. A fonte Tusker Grotesk NÃO vai no repositório público: peça o .ttf ao João e
coloque em capa/fonts/tusker-grotesk-3700-bold.ttf (ou use --fonte).
Regras (cliente): nunca a tag "Case", sem aspas no título, texto centralizado e compacto, 2 elementos 3D, fundo diferente da capa anterior.
"""
import argparse, json, os, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).parent
PRESETS = {
    "laranja": dict(bg="#FF3B1E", grid="rgba(23,17,13,.10)", glow="radial-gradient(circle,rgba(255,170,120,.45),rgba(255,170,120,0) 66%)", base="#17110D", alt="#FFFFFF", dest="#FFFFFF"),
    "escuro": dict(bg="#0B0A0A", grid="rgba(255,255,255,.045)", glow="radial-gradient(circle,rgba(255,59,30,.55),rgba(255,59,30,0) 66%)", base="#F7F6F3", alt="#F7F6F3", dest="#FF3B1E"),
    "claro": dict(bg="#EEEDE9", grid="rgba(23,19,15,.07)", glow="radial-gradient(circle,rgba(255,59,30,.22),rgba(255,59,30,0) 66%)", base="#17110D", alt="#17110D", dest="#FF3B1E"),
}

def recortar(png):
    im = Image.open(png).convert("RGBA"); bb = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    out = png.replace(".png", "_c.png"); im.crop(bb).save(out); return out

ap = argparse.ArgumentParser(); ap.add_argument("config"); ap.add_argument("--fonte"); a = ap.parse_args()
cfg = json.load(open(a.config, encoding="utf-8")); base = pathlib.Path(a.config).resolve().parent
fonte = pathlib.Path(a.fonte) if a.fonte else AQUI / "fonts" / "tusker-grotesk-3700-bold.ttf"
if not fonte.exists(): sys.exit("fonte Tusker Grotesk não encontrada: " + str(fonte) + " (peça o .ttf ao João)")
pr = PRESETS[cfg.get("fundo", "laranja")]; cor = lambda r: pr.get(r, r)
objs = []
for o in cfg.get("objetos", []):
    img = o["img"] if os.path.isabs(o["img"]) else str((base / o["img"]) if (base / o["img"]).exists() else (AQUI / o["img"]))
    c = recortar(img) if not img.endswith("_c.png") else img
    objs.append('<img src="%s" style="position:absolute;%s;filter:drop-shadow(0 30px 34px rgba(23,17,13,.35))">' % (pathlib.Path(c).as_uri(), o["css"]))
linhas = json.dumps([[t, cor(r)] for t, r in cfg["linhas"]], ensure_ascii=False)
html = """<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:TK;src:url(%s)}
html,body{margin:0;background:#000}
#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:%s}
.grid{position:absolute;inset:0;background-image:linear-gradient(%s 1px,transparent 1px),linear-gradient(90deg,%s 1px,transparent 1px);background-size:60px 60px}
.glow{position:absolute;right:-300px;bottom:-320px;width:1000px;height:1000px;border-radius:50%%;background:%s}
svg{position:absolute;left:0;top:0}
</style>
<div id="c"><div class="grid"></div><div class="glow"></div>%s<svg id="s" width="1080" height="1920" viewBox="0 0 1080 1920"></svg></div>
<script type="module">
await document.fonts.load("100px TK");
const W=%d, GAP=16, LINES=%s;
const cv=document.createElement('canvas').getContext('2d');cv.font='1000px TK';
const strip=t=>t.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');
const info=LINES.map(([t,c])=>{const m=cv.measureText(t);const m0=cv.measureText(strip(t));const ink=m.actualBoundingBoxLeft+m.actualBoundingBoxRight;const k=W/ink;
 return {t,c,fs:1000*k,abl:m.actualBoundingBoxLeft*k,cap:m0.actualBoundingBoxAscent*k,desc:m0.actualBoundingBoxDescent*k}});
const total=info.reduce((a,o)=>a+o.cap+o.desc,0)+GAP*(info.length-1);
let y=(1920-total)/2+%d;const x0=(1080-W)/2;const S=document.getElementById('s');
info.forEach(o=>{const base=y+o.cap;const e=document.createElementNS('http://www.w3.org/2000/svg','text');
 e.setAttribute('x',x0+o.abl);e.setAttribute('y',base);e.setAttribute('font-family','TK');e.setAttribute('font-size',o.fs);e.setAttribute('fill',o.c);e.textContent=o.t;S.appendChild(e);y=base+o.desc+GAP});
window.READY=1;
</script>""" % (fonte.resolve().as_uri(), pr["bg"], pr["grid"], pr["grid"], pr["glow"], "".join(objs), cfg.get("largura", 640), linhas, cfg.get("deslocamento_y", 0))
tmp = base / "_capa_tmp.html"; tmp.write_text(html, encoding="utf-8")
with sync_playwright() as p:
    br = p.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(tmp.as_uri()); pg.wait_for_function("window.READY===1"); pg.evaluate("document.fonts.ready.then(()=>1)")
    pg.locator("#c").screenshot(path=str(base / cfg["saida"])); br.close()
tmp.unlink(); print("ok", base / cfg["saida"])
