#v.02
from http.server import BaseHTTPRequestHandler,HTTPServer
import os

host = os.environ.get("APP_HOST", "127.0.0.1")
port = os.environ.get("APP_PORT", "8088")
port = int(port)

ppath = os.environ.get("DOCKER_PATH")

class Server(BaseHTTPRequestHandler):
    def do_GET(self):
        print(self.headers.get("X-Forwarded-For"), flush=True)
        if (self.path == '/health'):
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(bytes("health", "utf-8", errors='strict'))
        elif (self.path == '/status'):
            try:
                with open(ppath, 'r') as f:
                    inhalt = f.read()
                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                self.wfile.write(bytes(inhalt, "utf-8"))
            except FileNotFoundError:
                self.send_response(503)
                self.send_header("Content-type", "text/plain")
                self.end_headers()
                self.wfile.write(bytes("file not found", "utf-8"))
        else:
            self.send_error(404, "file not found")
webserver = HTTPServer((host, port), Server)
webserver.serve_forever()
