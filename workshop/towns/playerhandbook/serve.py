from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import sys
path=Path(sys.argv[1]).resolve()
class Guide(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path.split('?',1)[0] not in ('/','/guide'):
   self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(path.stat().st_size));self.end_headers()
  try:
   with path.open('rb') as f:
    while b:=f.read(256*1024):self.wfile.write(b)
  except (ConnectionResetError,BrokenPipeError):pass
 def log_message(self,*a):pass
ThreadingHTTPServer(('127.0.0.1',17926),Guide).serve_forever()

