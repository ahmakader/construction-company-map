#!/usr/bin/env python3
"""The data page: type or paste your data, press run, read the dashboard.
Runs only on this computer (127.0.0.1). Nothing is uploaded or sent."""
import json,secrets,subprocess,sys,threading,webbrowser
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import loader,store
ROOT=Path(__file__).resolve().parent
TOKEN=secrets.token_urlsafe(16)
LOCK=threading.Lock()

def run_agents(folder):
    cmd=[sys.executable,'-B',str(ROOT/'run.py')]+(['--data',str(folder),'--today'] if folder else [])
    p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace',cwd=ROOT,timeout=120)
    if p.returncode: raise store.Refused((p.stderr or p.stdout)[-800:])

def state(folder):
    loader.init(folder,ROOT/'data')
    try: company=json.loads((folder/'company.json').read_text(encoding='utf-8-sig'))
    except ValueError: raise store.Refused('ملف company.json فيه غلطة | company.json is not valid JSON')
    sheets={n:store.read(folder,n)[1] for n in store.COLS}
    return dict(company=company,sheets=sheets,columns=store.COLS,problems=loader.load(folder)[1],folder=str(folder))

class Handler(BaseHTTPRequestHandler):
    folder=ROOT/'my-data'
    def log_message(self,*a): pass
    def local(self):
        # only answer requests addressed to this computer
        return self.headers.get('Host','').split(':')[0] in ('127.0.0.1','localhost')
    def send(self,code,body,kind='application/json'):
        if not isinstance(body,bytes): body=json.dumps(body,ensure_ascii=False).encode()
        self.send_response(code);self.send_header('Content-Type',kind+'; charset=utf-8');self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(body)
    def do_GET(self):
        if not self.local(): return self.send(403,{'error':'local only'})
        path=self.path.split('?')[0]
        if path=='/': return self.send(200,(ROOT/'dashboard/app.html').read_bytes().replace(b'__TOKEN__',TOKEN.encode()),'text/html')
        page={'/dashboard':self.folder/'out/dashboard.html','/demo':ROOT/'dashboard/index.html'}.get(path)
        if page and page.exists(): return self.send(200,page.read_bytes(),'text/html')
        if path=='/api/data':
            if self.headers.get('X-Token')!=TOKEN: return self.send(403,{'error':'reload the page'})
            try: return self.send(200,state(self.folder))
            except store.Refused as e: return self.send(400,{'error':str(e)})
        self.send(404,{'error':'not found'})
    def do_POST(self):
        if not self.local() or self.headers.get('X-Token')!=TOKEN: return self.send(403,{'error':'reload the page | اعمل Refresh'})
        try:
            size=int(self.headers.get('Content-Length',0))
            if size>5_000_000: raise store.Refused('too big')
            body=json.loads(self.rfile.read(size) or b'{}')
            with LOCK:
                if self.path=='/api/save':
                    sheet=body['sheet']
                    if sheet not in store.COLS: raise store.Refused('unknown sheet')
                    head=store.read(self.folder,sheet)[0]
                    rows=[store.split_location({k:str(r.get(k,'')).strip() for k in head}) for r in body['rows']]
                    rows=[r for r in rows if any(r.values())];store.unique(sheet,rows)
                    store.write(self.folder,sheet,rows,head)
                elif self.path=='/api/company':
                    f=self.folder/'company.json';co=json.loads(f.read_text(encoding='utf-8-sig'))
                    co['name']=str(body['name']).strip() or co.get('name','')
                    f.write_text(json.dumps(co,ensure_ascii=False,indent=1),encoding='utf-8')
                elif self.path=='/api/run': run_agents(self.folder)
                elif self.path=='/api/demo': run_agents(None)
                else: return self.send(404,{'error':'not found'})
                self.send(200,state(self.folder))
        except (store.Refused,ValueError,KeyError,OSError,subprocess.TimeoutExpired) as e: self.send(400,{'error':str(e)})

def main(folder=None,open_browser=True):
    if folder: Handler.folder=Path(folder).resolve()
    loader.init(Handler.folder,ROOT/'data')
    for port in range(8765,8785):
        try: server=ThreadingHTTPServer(('127.0.0.1',port),Handler);break
        except OSError: continue
    else: sys.exit('No free port')
    url=f'http://127.0.0.1:{server.server_port}/'
    print(f'Data page | صفحة البيانات: {url}\nKeep this window open. Close it to stop. | سيب الشباك ده مفتوح',flush=True)
    if open_browser: threading.Timer(.5,webbrowser.open,[url]).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass

if __name__=='__main__':
    for s in (sys.stdout,sys.stderr):
        try: s.reconfigure(encoding='utf-8',errors='replace')
        except AttributeError: pass
    a=[x for x in sys.argv[1:] if x!='--no-browser']
    main(a[0] if a else None,'--no-browser' not in sys.argv)
