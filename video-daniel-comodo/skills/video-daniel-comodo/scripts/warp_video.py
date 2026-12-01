"""Usar um ÁUDIO NOVO (outra gravação, tempos um pouco diferentes) sem refazer o vídeo todo na HeyGen.

Quando serve: a pessoa manda o MP3 final dela (ou o áudio muda pouco: pronúncia, final do ciclo) e o vídeo já está pronto.
Em vez de gastar ~20 créditos/min no vídeo inteiro:
  1. este script alinha as PALAVRAS do vídeo antigo com as do áudio novo e reajusta a velocidade do vídeo trecho a trecho
     (fatores típicos 0,9 a 1,1; a boca continua acompanhando a fala) até o ponto de corte;
  2. você gera na HeyGen SÓ o trecho final (do corte ao fim do áudio novo), alguns segundos (~2 créditos);
  3. junta tudo (comando impresso no fim) e usa o áudio novo inteiro.
O corte deve cair numa PAUSA entre frases (use transcrever.py no áudio novo). Depois, edite com anuncio.py reaproveitar.

Uso:
  python warp_video.py VIDEO_ANTIGO.mp4 PALAVRAS_ANTIGO.json AUDIO_NOVO.mp3 --corte 86.6 --pasta SAIDA
Gera em SAIDA: parte1.mp4 (vídeo ajustado de 0 até o corte), final_trecho.mp3 (áudio novo do corte ao fim, para enviar à HeyGen).
PALAVRAS_ANTIGO.json = o palavras.json da edição do vídeo antigo.
"""
import argparse, difflib, json, os, re, subprocess, unicodedata
from faster_whisper import WhisperModel

def norm(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())

p = argparse.ArgumentParser(); p.add_argument("video"); p.add_argument("palavras"); p.add_argument("audio")
p.add_argument("--corte", type=float, required=True); p.add_argument("--pasta", required=True); p.add_argument("--modelo", default="medium")
a = p.parse_args(); os.makedirs(a.pasta, exist_ok=True)
segs, _ = WhisperModel(a.modelo, device="cpu", compute_type="int8").transcribe(a.audio, language="pt", word_timestamps=True)
novo = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
velho = [(w["s"], w["e"], w["w"]) for s in json.load(open(a.palavras, encoding="utf-8-sig")) for w in s["words"]]
sm = difflib.SequenceMatcher(None, [norm(x[2]) for x in velho], [norm(x[2]) for x in novo], autojunk=False)
anc = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1): anc.append((novo[j1 + k][0], velho[i1 + k][0]))
print("%d âncoras de %d palavras novas (%d antigas)" % (len(anc), len(novo), len(velho)))
if len(anc) < 0.85 * len(novo): raise SystemExit("o texto mudou demais (menos de 85%% das palavras casam): use o vídeo novo inteiro na HeyGen")
pts = [(0.0, 0.0)]
for u, v in anc:
    if u - pts[-1][0] >= 2.5 and u < a.corte - 0.8 and v > pts[-1][1] + 0.5: pts.append((u, v))
ant = max([x for x in anc if x[0] <= a.corte], key=lambda x: x[0]); dep = min([x for x in anc if x[0] > a.corte], key=lambda x: x[0])
v_cut = ant[1] + (a.corte - ant[0]) * (dep[1] - ant[1]) / (dep[0] - ant[0]); pts.append((a.corte, v_cut))
partes = []; rot = []
for i in range(len(pts) - 1):
    u0, v0 = pts[i]; u1, v1 = pts[i + 1]
    partes.append("[0:v]trim=start=%.4f:end=%.4f,setpts=(PTS-STARTPTS)*%.5f,fps=30[s%d]" % (v0, v1, (u1 - u0) / (v1 - v0), i)); rot.append("[s%d]" % i)
fc = os.path.join(a.pasta, "warp_filter.txt"); open(fc, "w").write(";".join(partes) + ";" + "".join(rot) + "concat=n=%d:v=1:a=0[v]" % len(rot))
fatores = [(pts[i + 1][0] - pts[i][0]) / (pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
print("fatores de velocidade: min %.3f, máx %.3f" % (min(fatores), max(fatores)))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.video, "-/filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-t", "%.3f" % a.corte, os.path.join(a.pasta, "parte1.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "%.3f" % a.corte, "-i", a.audio, "-c:a", "libmp3lame", "-q:a", "2", os.path.join(a.pasta, "final_trecho.mp3")], check=True)
print("ok. Próximo: gere na HeyGen só o final_trecho.mp3 (mesmo look) e baixe como final.mp4; depois junte:")
print('ffmpeg -i parte1.mp4 -i final.mp4 -i AUDIO_NOVO.mp3 -filter_complex "[1:v]fps=30,scale=1080:1920,setsar=1[b];[0:v]setsar=1[a];[a][b]concat=n=2:v=1:a=0[v]" -map "[v]" -map 2:a -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a aac -b:a 192k video_novo.mp4')
