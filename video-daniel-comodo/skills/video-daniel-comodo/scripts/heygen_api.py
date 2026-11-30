"""HeyGen pela API v3, para quando o Claude da pessoa NÃO tem o conector "HeyGen" (Avatar API).
Usa HEYGEN_API_KEY do .env. Nunca imprime a chave.

  python heygen_api.py saldo                       créditos que restam (não gasta nada)
  python heygen_api.py upload AUDIO.mp3            envia o áudio e imprime o asset_id (não gasta crédito)
  python heygen_api.py criar --avatar ID --audio ASSET_ID --formato B|A [--titulo T]
                                                   cria o vídeo (GASTA ≈ 20 créditos/min: só com o OK da pessoa)
  python heygen_api.py baixar VIDEO_ID SAIDA.mp4   espera ficar pronto e baixa (não gasta crédito)

Formato B = Podcast Vertical 9:16, A = Podcast Horizontal 16:9. Sempre Avatar 6 Turbo, 1080p.
"""
import argparse, json, mimetypes, os, re, subprocess, sys, time, uuid, urllib.error, urllib.request

API = "https://api.heygen.com"
LOOKS = {"B": ("bc28aa603072440397c832ec8b3a9c6a", "9:16"), "A": ("28c10c546533472ca3da7ed6446631ca", "16:9")}
REFERENCIA = "67cdf4fd28ed46a6819f7cebf3cdadd1"   # Daniel - 55: mãos e rosto como o Daniel de verdade


def chave():
    home = os.path.expanduser("~")
    caminhos = [os.environ.get("COMODO_VIDEO_ENV"), os.path.join(home, "Comodo-Videos-Daniel", ".env"),
                os.path.join(home, "Claude", "podcasts", ".env")]
    env = next((p for p in caminhos if p and os.path.exists(p)), None)
    if not env:
        sys.exit("não achei o .env: rode o setup da skill")
    for l in open(env, encoding="utf-8-sig"):
        m = re.match(r"HEYGEN_API_KEY=(.*)", l.strip())
        if m and m.group(1).strip().strip('"'):
            return m.group(1).strip().strip('"')
    sys.exit("falta HEYGEN_API_KEY no .env")


def chamar(metodo, caminho, corpo=None, cabecalhos=None, dados=None):
    h = {"X-Api-Key": chave(), "User-Agent": "comodo-video-daniel"}
    h.update(cabecalhos or {})
    if corpo is not None:
        dados = json.dumps(corpo).encode()
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(API + caminho, data=dados, headers=h, method=metodo)
    try:
        return json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        det = e.read().decode("utf-8", "replace")[:400]
        sys.exit(f"HeyGen respondeu {e.code}: {det}")


def saldo(_):
    d = chamar("GET", "/v3/users/me").get("data", {})
    print(json.dumps({k: d.get(k) for k in ("email", "billing_type", "subscription", "wallet") if k in d}, ensure_ascii=False, indent=1))


def upload(a):
    arq = a.arquivo
    if not os.path.exists(arq):
        sys.exit("arquivo não existe: " + arq)
    lim = "----comodo" + uuid.uuid4().hex
    tipo = mimetypes.guess_type(arq)[0] or "application/octet-stream"
    corpo = (f"--{lim}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{os.path.basename(arq)}\"\r\n"
             f"Content-Type: {tipo}\r\n\r\n").encode() + open(arq, "rb").read() + f"\r\n--{lim}--\r\n".encode()
    d = chamar("POST", "/v3/assets", dados=corpo, cabecalhos={"Content-Type": f"multipart/form-data; boundary={lim}",
                                                                 "Idempotency-Key": uuid.uuid4().hex}).get("data", {})
    print(json.dumps({"asset_id": d.get("asset_id"), "mime_type": d.get("mime_type"), "size_bytes": d.get("size_bytes")}))


def criar(a):
    avatar, ratio = LOOKS[a.formato]
    r = chamar("POST", "/v3/videos", corpo={
        "type": "avatar", "avatar_id": avatar, "audio_asset_id": a.audio,
        "engine": {"type": "heygen-avatar-6-turbo", "reference_look_id": REFERENCIA},
        "aspect_ratio": ratio, "resolution": "1080p", "title": a.titulo}).get("data", {})
    print(json.dumps({"video_id": r.get("video_id"), "status": r.get("status")}))


def baixar(a):
    fim = time.time() + a.max_min * 60
    while True:
        d = chamar("GET", f"/v3/videos/{a.video_id}").get("data", {})
        st = d.get("status")
        if st == "completed":
            urllib.request.urlretrieve(d["video_url"], a.saida)
            dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.saida],
                                 capture_output=True, text=True).stdout.strip()
            print(f"ok {a.saida} ({dur} s)")
            return
        if st == "failed":
            sys.exit("falhou: " + str(d.get("failure_message") or d.get("error") or d))
        if time.time() > fim:
            sys.exit(f"ainda {st} depois de {a.max_min} min; confira depois")
        time.sleep(20)


ap = argparse.ArgumentParser()
sp = ap.add_subparsers(dest="cmd", required=True)
sp.add_parser("saldo").set_defaults(f=saldo)
x = sp.add_parser("upload"); x.add_argument("arquivo"); x.set_defaults(f=upload)
x = sp.add_parser("criar"); x.add_argument("--avatar", help="ignorado: o look vem de --formato"); x.add_argument("--audio", required=True)
x.add_argument("--formato", choices=["A", "B"], default="B"); x.add_argument("--titulo", default="Vídeo do Daniel"); x.set_defaults(f=criar)
x = sp.add_parser("baixar"); x.add_argument("video_id"); x.add_argument("saida"); x.add_argument("--max-min", type=float, default=20); x.set_defaults(f=baixar)
a = ap.parse_args()
a.f(a)
