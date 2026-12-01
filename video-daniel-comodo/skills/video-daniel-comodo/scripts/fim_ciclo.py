"""Final de Reel em ciclo (loop): corta a narração logo depois da última palavra, com entonação que continua.

Problema: a última frase gerada sozinha termina com tom de ponto final e o loop "para". Solução (aprovada no CMD153):
  1. gere a narração INTEIRA com o começo do roteiro repetido depois da última frase, sem ponto
     (ex.: "... E foi assim que surgiram aproximadamente seiscentas e cinquenta oportunidades de venda");
  2. este script acha a palavra final (--ate surgiram) e corta ali, com um fecho curto de áudio.
Nunca emende só a última frase (fica com corte audível e entonação de ponto final).

Uso:
  python fim_ciclo.py NARRACAO.mp3 --ate surgiram --saida narracao_ciclo.mp3 [--fade 0.06] [--folga 0.04]
Gera também <saida>_teste.mp3 = 9 s do fim + 4 s do começo, para ouvir o ciclo.
"""
import argparse, re, subprocess, unicodedata
from faster_whisper import WhisperModel

def norm(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())

p = argparse.ArgumentParser(); p.add_argument("audio"); p.add_argument("--ate", required=True); p.add_argument("--saida", required=True)
p.add_argument("--fade", type=float, default=0.06); p.add_argument("--folga", type=float, default=0.04); p.add_argument("--modelo", default="medium")
a = p.parse_args()
segs, _ = WhisperModel(a.modelo, device="cpu", compute_type="int8").transcribe(a.audio, language="pt", word_timestamps=True)
W = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
alvo = norm(a.ate); hit = [w for w in W if norm(w[2]) == alvo]
if not hit: raise SystemExit("palavra '%s' não encontrada. Últimas palavras: %s" % (a.ate, " ".join(w[2] for w in W[-8:])))
fim = hit[-1][1] + a.folga
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.audio, "-t", "%.3f" % fim, "-af", "afade=t=out:st=%.3f:d=%.3f" % (max(fim - a.fade, 0), a.fade), "-c:a", "libmp3lame", "-q:a", "2", a.saida], check=True)
base = a.saida.rsplit(".", 1)[0]
subprocess.run(["ffmpeg", "-y", "-v", "error", "-sseof", "-9", "-i", a.saida, base + "_fim.wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-t", "4", "-i", a.saida, base + "_ini.wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", base + "_fim.wav", "-i", base + "_ini.wav", "-filter_complex", "[0][1]concat=n=2:v=0:a=1", "-c:a", "libmp3lame", "-q:a", "2", base + "_teste.mp3"], check=True)
print("ok: cortado em %.2f s (última '%s' termina em %.2f). Ouça %s_teste.mp3 (fim + começo)." % (fim, a.ate, hit[-1][1], base))
