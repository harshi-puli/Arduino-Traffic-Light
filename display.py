import threading, serial
from serial.tools import list_ports
from http.server import BaseHTTPRequestHandler, HTTPServer

port = next(p.device for p in list_ports.comports() if "usb" in p.device)
arduino = serial.Serial(port, 9600)
color = "gray"

def read():
    global color
    while True:
        color = arduino.readline().decode(errors="ignore").strip() or color

class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(f'<meta http-equiv="refresh" content="1"><body style="background:{color}">'.encode())

threading.Thread(target=read, daemon=True).start()
HTTPServer(("", 8000), Page).serve_forever()