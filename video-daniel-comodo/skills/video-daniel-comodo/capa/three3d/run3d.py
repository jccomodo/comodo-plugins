import os, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 8766), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
chrome = [os.path.join(r, f) for r, _, fs in os.walk(os.path.expanduser(r"~\.cache\puppeteer\chrome")) for f in fs if f == "chrome.exe"][0]
pagina, saida = sys.argv[1], sys.argv[2]
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path=chrome, args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"])
    pg = br.new_page(viewport={"width": 1400, "height": 1400})
    pg.on("console", lambda m: print("console:", m.text)); pg.on("pageerror", lambda e: print("err:", e))
    pg.on("response", lambda r: print("HTTP", r.status, r.url) if r.status >= 400 else None)
    pg.goto("http://127.0.0.1:8766/" + pagina); pg.wait_for_function("window.READY===1", timeout=90000); pg.wait_for_timeout(500)
    pg.screenshot(path=saida, omit_background=True); br.close()
srv.shutdown(); print("ok", saida)
