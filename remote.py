import threading, webbrowser, serial
from pathlib import Path
from serial.tools import list_ports
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = Path(__file__).with_name("page.html")
port = next(p.device for p in list_ports.comports() if "usb" in p.device)
arduino = serial.Serial(port, 9600)
status = "Ready"

def read():
    global status
    while True:
        status = arduino.readline().decode(errors="ignore").strip()

class Remote(BaseHTTPRequestHandler):
    def do_GET(self):
        cmd = self.path[1:]
        if cmd in ("1", "2", "3", "s"):
            arduino.write(cmd.encode())
        body = PAGE.read_bytes() if cmd == "" else status.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass

threading.Thread(target=read, daemon=True).start()
server = ThreadingHTTPServer(("", 8000), Remote)
webbrowser.open("http://localhost:8000")
server.serve_forever()