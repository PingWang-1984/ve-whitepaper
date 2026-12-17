"""仅本机可访问的单输入工作台。"""
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import json,threading,time,secrets,webbrowser,sys
from engine import judge
from sources import Library

PAGE=Path(__file__).with_name('workbench.html')
class Server(ThreadingHTTPServer):
    daemon_threads=True
    def __init__(self,lib=None):
        super().__init__(('127.0.0.1',0),Handler)
        self.lib=lib or Library()
        self.last=time.monotonic()
        self.root='/'+secrets.token_urlsafe(24)+'/'
        self.host=f'127.0.0.1:{self.server_port}'
        self.url='http://'+self.host+self.root
        self.gate=threading.BoundedSemaphore(3)

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*_):pass
    def send(self,content,status=200):
        mime='text/html' if isinstance(content,str) else 'application/json'
        raw=(content if isinstance(content,str) else json.dumps(content,ensure_ascii=False)).encode()
        self.send_response(status)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'none'; connect-src 'self'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; frame-ancestors 'none'; form-action 'none'; base-uri 'none'")
        self.send_header('Content-Length',str(len(raw)))
        self.end_headers()
        try:self.wfile.write(raw)
        except OSError:pass
    def do_GET(self):
        if self.headers.get('Host')!=self.server.host or self.path!=self.server.root:
            self.send({},404);return
        self.server.last=time.monotonic()
        self.send(PAGE.read_text(encoding='utf-8'))
    def do_POST(self):
        s=self.server
        if self.headers.get('Host')!=s.host or self.headers.get('Origin')!='http://'+s.host or not self.path.startswith(s.root):
            self.send({},403);return
        route=self.path[len(s.root):]
        s.last=time.monotonic()
        if route=='alive':self.send({});return
        if route=='exit':
            self.send({});threading.Thread(target=s.shutdown,daemon=True).start();return
        if route!='judge':self.send({},404);return
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 1<=size<=1500:raise ValueError
            obj=json.loads(self.rfile.read(size))
            if not isinstance(obj,dict) or not isinstance(obj.get('claim'),str):raise ValueError
            claim=obj['claim'].strip()
            if not (1<=len(claim)<=130):raise ValueError
        except ValueError:
            self.send({'error':'请填写一条 130 字以内的断言。'},400);return
        if not s.gate.acquire(False):
            self.send({'error':'本次检验尚未结束，请稍候。'},429);return
        try:
            report=judge(claim,library=s.lib,refresh=obj.get('refresh') is True,model=True)
            self.send(report)
        except Exception:
            self.send({'error':'未能完成本次检验，未生成判词。'},500)
        finally:
            s.gate.release()
def run():
    with Server() as s:
        def expire():
            while time.monotonic()-s.last<480:time.sleep(20)
            s.shutdown()
        threading.Thread(target=expire,daemon=True).start()
        if sys.stdout:print(s.url,flush=True)
        if '--no-browser' not in sys.argv:webbrowser.open(s.url)
        s.serve_forever(poll_interval=0.25)
if __name__=='__main__':
    run()
