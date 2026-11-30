"""Regras do fluxo ClickUp -> clone do Daniel -> Drive (só a parte que é conta, sem rede e sem gastar nada).
O Claude lê o ClickUp e o Drive pelos conectores e entrega os nomes a este script; ele devolve o número e os nomes padrão.

  proximo --lista anuncios|posts ENTRADA.json
      ENTRADA = {"tarefas": [{"nome": "...", "status": "..."}], "pasta_drive": ["nome da subpasta", ...]}
      -> maior CMD entre tarefas (INCLUINDO as concluídas) e subpastas do Drive, e o próximo.
         Ignora tarefas com status "old" (número solto, ex.: "[CMD204] ... old" em Postagens) e subpastas sem "CMD<número>"
         (ex.: "Ads Parceiros"). "CMD147.2" e "CMD192.v1.2" contam como 147 e 192.
  nomes --lista anuncios|posts --cmd N --tarefa "[ID] Título original"
      -> nome novo da tarefa, nome da pasta no Drive e nomes dos arquivos.
  elegivel --status gravar --comentarios COMENTARIOS.json
      -> diz se a tarefa entra: status exatamente "gravar" e nenhum comentário com link (http, drive.google, youtu).
"""
import argparse, json, re, sys
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

NUM = re.compile(r"CMD\s?0*(\d{1,3})", re.I)
LINK = re.compile(r"https?://|drive\.google|docs\.google|youtu\.?be|wa\.me", re.I)
IGNORA_STATUS = {"old"}


def numeros(textos):
    out = []
    for t in textos:
        m = NUM.search(t or "")
        if m: out.append((int(m.group(1)), t))
    return out


def cmd_proximo(a):
    d = json.load(open(a.entrada, encoding="utf-8"))
    tarefas = [t for t in d.get("tarefas", []) if (t.get("status") or "").strip().lower() not in IGNORA_STATUS]
    ignoradas = [t["nome"] for t in d.get("tarefas", []) if (t.get("status") or "").strip().lower() in IGNORA_STATUS and NUM.search(t.get("nome", ""))]
    nt = numeros([t["nome"] for t in tarefas]); nd = numeros(d.get("pasta_drive", []))
    mt = max(nt, default=(0, "")); md = max(nd, default=(0, ""))
    mx = max(mt[0], md[0])
    r = {"lista": a.lista, "maior_clickup": mt[0], "tarefa_do_maior": mt[1], "maior_drive": md[0], "pasta_do_maior": md[1],
         "proximo": mx + 1, "ignoradas_status_old": ignoradas,
         "pastas_sem_numero": [p for p in d.get("pasta_drive", []) if not NUM.search(p)]}
    if mt[0] != md[0]: r["aviso"] = f"ClickUp ({mt[0]}) e Drive ({md[0]}) não batem: confirme com o João antes de numerar."
    print(json.dumps(r, ensure_ascii=False, indent=1))


def cmd_nomes(a):
    n = f"{a.cmd:03d}" if a.cmd < 100 else str(a.cmd)
    t = a.tarefa.strip()
    corpo = re.sub(r"^\[\s*(ID|CMD\s?\d+[^\]]*)\s*\]\s*", "", t, flags=re.I).strip()
    r = {"tarefa": f"[CMD{n}] {corpo}"}
    if a.lista == "anuncios":
        pasta = corpo
        r.update(pasta_drive=f"CMD{n} {pasta}", arquivos=[f"CMD{n} - REELS.mp4", f"CMD{n} - STORY.mp4", f"CMD{n} - FEED.mp4"],
                 ordem_de_entrega="REELS (base) -> aprovação -> STORY -> FEED", status_apos_entrega="validação - edição")
    else:
        pasta = re.sub(r"^Postagem\s+", "", corpo, flags=re.I)
        r.update(pasta_drive=f"CMD{n} {pasta}", arquivos=[f"CMD{n}.mp4", f"CMD{n}_capa.png"], status_apos_entrega="validação - arte")
    print(json.dumps(r, ensure_ascii=False, indent=1))


def cmd_elegivel(a):
    com = json.load(open(a.comentarios, encoding="utf-8")) if a.comentarios else []
    textos = [c if isinstance(c, str) else c.get("texto", c.get("comment_text", "")) for c in com]
    com_link = [x for x in textos if LINK.search(x or "")]
    ok = a.status.strip() == "gravar" and not com_link
    print(json.dumps({"elegivel": ok, "motivo": "ok" if ok else ("status diferente de 'gravar'" if a.status.strip() != "gravar" else "já tem comentário com link"),
                      "comentarios_com_link": len(com_link)}, ensure_ascii=False))


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest="c", required=True)
x = sp.add_parser("proximo"); x.add_argument("--lista", required=True, choices=["anuncios", "posts"]); x.add_argument("entrada"); x.set_defaults(f=cmd_proximo)
x = sp.add_parser("nomes"); x.add_argument("--lista", required=True, choices=["anuncios", "posts"]); x.add_argument("--cmd", type=int, required=True); x.add_argument("--tarefa", required=True); x.set_defaults(f=cmd_nomes)
x = sp.add_parser("elegivel"); x.add_argument("--status", required=True); x.add_argument("--comentarios"); x.set_defaults(f=cmd_elegivel)
a = ap.parse_args(); a.f(a)
