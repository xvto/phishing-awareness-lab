from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        clean_path = self.path.split("?", 1)[0]  
        if clean_path in ("/", "/index.html"):
            index_path = os.path.join(BASE_DIR, "index.html")
            with open(index_path, "rb") as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/event":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length))

        username = str(data.get("username", ""))[:100]
        password = str(data.get("password", ""))[:128]

        print("\n========== EVENTO DO LABORATÓRIO ==========")
        print("Data:", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))
        print("Usuário fictício:", username)
        print("Senha fictícia:", password)
        print("Evento: autenticação simulada")
        print("===========================================\n", flush=True)

        response = json.dumps({"status": "simulated"}).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

if __name__ == "__main__":
    print("Laboratório iniciado em http://127.0.0.1:8000", flush=True)
    HTTPServer(("127.0.0.1", 8000), LabHandler).serve_forever()
