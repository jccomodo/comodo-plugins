"""Capa do post/Reel em UM comando (faz parte de todo post: roda depois da edição, antes da entrega).

  python capa_auto.py --cmd 153 --pasta PASTA_DO_POST --objetos balao_msg,heart \\
      --linhas "APROXIMADAMENTE|base;650|alt;OPORTUNIDADES DE VENDA|base;PELO INSTAGRAM|alt" [--fundo laranja] [--largura 640]

O que ele faz, sozinho:
 1. escolhe o FUNDO diferente da capa anterior (rodízio laranja -> escuro -> claro; o histórico fica em ~/Comodo-Videos-Daniel/capas.json);
 2. renderiza os objetos 3D que faltarem (capa/three3d, three.js no computador, sem API paga) e recorta pela caixa do alfa;
 3. posiciona os DOIS objetos em cantos opostos (a posição alterna a cada post, nunca tocando o texto);
 4. monta o capa.json, gera PASTA/CMDxxx_capa.png (1080x1920) e anota no histórico.
Como o Claude monta as --linhas a partir do "Texto na capa" da tarefa:
 - 3 a 4 linhas, caixa alta, sem aspas e sem a tag "Case"; o dado/palavra-chave vira uma linha própria e grande (papel "alt"
   no fundo laranja/escuro = destaque; "dest" = cor de destaque); quebre onde a frase respira ("TROCOU DE NOME / E O CLIENTE PERGUNTOU / MUDOU DE / DONO?").
 - papéis: base (cor do texto), alt (segunda cor), dest (destaque), ou #hex. --objetos: balao_msg, heart, loja, album, popup (2 deles).
Fonte Tusker Grotesk: capa/fonts/, ~/Comodo-Videos-Daniel/fonts/ ou a pasta "Fontes" do Drive (3. Plugin). Sem ela, o script diz onde buscar.
"""
import argparse, json, os, pathlib, subprocess, sys

AQUI = pathlib.Path(__file__).resolve().parent
HIST = pathlib.Path.home() / "Comodo-Videos-Daniel" / "capas.json"
FUNDOS = ["laranja", "escuro", "claro"]
TAM = {"balao_msg": 430, "heart": 380, "loja": 430, "album": 470, "popup": 560}
POS = [  # (css do 1º objeto, css do 2º) — cantos opostos, alterna por post
    ("left:60px;top:80px;width:{w}px;transform:rotate(-7deg)", "right:50px;bottom:24px;width:{w}px;transform:rotate(8deg)"),
    ("right:60px;top:80px;width:{w}px;transform:rotate(7deg)", "left:50px;bottom:24px;width:{w}px;transform:rotate(-8deg)"),
]

def achar_fonte():
    nome = "tusker-grotesk-3700-bold.ttf"
    cands = [AQUI / "fonts" / nome, pathlib.Path.home() / "Comodo-Videos-Daniel" / "fonts" / nome]
    for raiz in ("G:/Drives compartilhados/Cômodo/1. Marketing/21. Clone HeyGen/3. Plugin/Fontes", str(pathlib.Path.home() / "Google Drive/Drives compartilhados/Cômodo/1. Marketing/21. Clone HeyGen/3. Plugin/Fontes")):
        cands.append(pathlib.Path(raiz) / nome)
    for c in cands:
        if c.exists(): return c
    sys.exit("Fonte Tusker Grotesk não encontrada. Copie '%s' da pasta 'Fontes' do Drive (Marketing > 21. Clone HeyGen > 3. Plugin) para %s" % (nome, AQUI / "fonts"))

ap = argparse.ArgumentParser(); ap.add_argument("--cmd", required=True); ap.add_argument("--pasta", required=True)
ap.add_argument("--objetos", required=True); ap.add_argument("--linhas", required=True); ap.add_argument("--fundo"); ap.add_argument("--largura", type=int, default=640)
a = ap.parse_args()
hist = json.load(open(HIST, encoding="utf-8")) if HIST.exists() else []
ultimo = hist[-1]["fundo"] if hist else None
fundo = a.fundo or FUNDOS[(FUNDOS.index(ultimo) + 1) % 3 if ultimo in FUNDOS else 0]
if fundo == ultimo: print("AVISO: o fundo repete o da capa anterior (%s); varie." % ultimo)
objs = [o.strip() for o in a.objetos.split(",")]
if len(objs) != 2: sys.exit("use exatamente 2 objetos 3D em --objetos (ex.: balao_msg,heart)")
d3 = AQUI / "three3d"
for o in objs:
    if not (d3 / (o + ".png")).exists(): subprocess.run([sys.executable, str(d3 / "run3d.py"), o + ".html", o + ".png"], check=True)
pos = POS[len(hist) % 2]
lin = [[t.split("|")[0].strip(), (t.split("|") + ["base"])[1].strip()] for t in a.linhas.split(";") if t.strip()]
pasta = pathlib.Path(a.pasta); pasta.mkdir(parents=True, exist_ok=True)
nome = "CMD%s_capa.png" % a.cmd
cfg = {"saida": nome, "fundo": fundo, "largura": a.largura, "linhas": lin,
       "objetos": [{"img": str(d3 / (o + ".png")), "css": pos[i].format(w=TAM.get(o, 420))} for i, o in enumerate(objs)]}
cj = pasta / "capa.json"; cj.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
subprocess.run([sys.executable, str(AQUI / "gerar_capa.py"), str(cj), "--fonte", str(achar_fonte())], check=True)
HIST.parent.mkdir(parents=True, exist_ok=True); hist.append({"cmd": a.cmd, "fundo": fundo, "objetos": objs}); json.dump(hist, open(HIST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("capa pronta: %s (fundo %s, objetos %s). Confira o alinhamento, o texto e se os 2 objetos não tocam o título." % (pasta / nome, fundo, " + ".join(objs)))
