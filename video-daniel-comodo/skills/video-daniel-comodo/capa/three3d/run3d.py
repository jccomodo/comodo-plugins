"""Renderiza um objeto 3D (three.js, no computador, sem API paga) para PNG transparente.
Uso: python run3d.py balao_msg.html balao_msg.png      |      python run3d.py --todos   (renderiza todos os .html da pasta)
Usa o Chromium do Playwright (o mesmo do formato C, instalado pelo setup); se não houver, tenta o Chrome do cache do puppeteer."""
import os, sys, glob, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", 0), Q); porta = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
ARGS = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"]

def abrir(pw):
    try: return pw.chromium.launch(args=ARGS)
    except Exception:
        exe = [os.path.join(r, f) for r, _, fs in os.walk(os.path.expanduser(os.path.join("~", ".cache", "puppeteer", "chrome"))) for f in fs if f in ("chrome.exe", "chrome")]
        if not exe: raise SystemExit("sem Chromium: rode python -m playwright install chromium")
        return pw.chromium.launch(executable_path=exe[0], args=ARGS)

def render(br, pagina, saida):
    pg = br.new_page(viewport={"width": 1600, "height": 1400})
    pg.on("pageerror", lambda e: print("erro:", e))
    pg.goto("http://127.0.0.1:%d/%s" % (porta, pagina)); pg.wait_for_function("window.READY===1", timeout=90000); pg.wait_for_timeout(500)
    pg.screenshot(path=saida, omit_background=True); pg.close(); print("ok", saida)

with sync_playwright() as pw:
    br = abrir(pw)
    if sys.argv[1] == "--todos":
        for h in sorted(glob.glob("*.html")): render(br, h, h.replace(".html", ".png"))
    else: render(br, sys.argv[1], sys.argv[2])
    br.close()
srv.shutdown()
