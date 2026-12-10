from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.request import Request, urlopen

PAGE = """<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ROBO-DOG AI</title><style>body{background:#101820;color:#eef;font:18px system-ui;max-width:680px;margin:40px auto;padding:16px}textarea,button{font:inherit;padding:12px;box-sizing:border-box}textarea{width:100%}button{background:#a7e6bc;border:0;border-radius:8px}pre{white-space:pre-wrap}</style><h1>ROBO-DOG AI</h1><p>Симуляция · приводы отключены</p><textarea id="q" maxlength="1000" placeholder="Напиши команду или вопрос"></textarea><button onclick="ask()">Спросить ИИ</button><pre id="out"></pre><script>async function ask(){out.textContent='Ожидание…';try{let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({prompt:q.value})});out.textContent=(await r.json()).answer}catch(e){out.textContent='Ошибка связи'}}</script></html>"""
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path != '/': self.send_error(404); return
  self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(PAGE.encode())
 def do_POST(self):
  if self.path != '/chat': self.send_error(404); return
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<=8192: raise ValueError()
   prompt=json.loads(self.rfile.read(n))['prompt']
   if not isinstance(prompt,str) or len(prompt)>1000: raise ValueError()
   data=json.dumps({'model':'qwen2.5:3b','prompt':prompt,'system':'Отвечай по-русски. Ты симулятор, физическое движение недоступно.','stream':False}).encode()
   with urlopen(Request('http://127.0.0.1:11434/api/generate',data=data,headers={'Content-Type':'application/json'}),timeout=120) as response:
    answer=json.load(response)['response']
  except Exception: answer='Ошибка запроса или Ollama недоступна. Проверьте установку модели.'
  self.send_response(200); self.send_header('Content-Type','application/json; charset=utf-8'); self.end_headers(); self.wfile.write(json.dumps({'answer':answer},ensure_ascii=False).encode())
if __name__=='__main__': HTTPServer(('127.0.0.1',8080),Handler).serve_forever()
