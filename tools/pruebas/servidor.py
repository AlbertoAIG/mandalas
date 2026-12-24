# servidor local que puede: cortar a mitad, colgarse o devolver una página de wifi público
import http.server,os,time,socketserver
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../docs'); M={'m':'ok'}
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def translate_path(s,p): return R+p.split('?')[0].removeprefix('/sub')
    def do_GET(s):
        if s.path.startswith('/modo/'): M['m']=s.path[6:]; s.send_response(200); s.end_headers(); return
        if '/lotes/' in s.path and M['m']!='ok' and (M['m']!='cortabin' or s.path.endswith('.bin')):
            f=s.translate_path(s.path); n=os.path.getsize(f)
            if M['m']=='portal': s.send_response(200); s.send_header('Content-Type','text/html'); s.end_headers(); s.wfile.write(b'<html>Acepta las condiciones del wifi</html>'); return
            s.send_response(200); s.send_header('Content-Length',str(n)); s.end_headers(); s.wfile.write(open(f,'rb').read()[:n//3]); s.wfile.flush()
            if M['m']=='cuelga': time.sleep(60)
            s.close_connection=True; return
        super().do_GET()
class T(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True
T(('',8123),H).serve_forever()
