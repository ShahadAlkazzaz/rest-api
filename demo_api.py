import json
import secrets
import threading

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs


class DemoAPI(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        url = urlparse(self.path)

        if url.path == "/start":
            self.server.reference = secrets.token_hex(8)

            self.send_json(200, {
                "reference": self.server.reference
            })

        elif url.path == "/finish":
            params = parse_qs(url.query)
            reference = params.get("reference", [""])[0]

            if reference and reference == self.server.reference:
                self.server.reference = None

                self.send_json(200, {
                    "flag": "FLAG{API_TEST_SUCCESS}"
                })
            else:
                self.send_json(400, {
                    "error": "Invalid reference"
                })

        else:
            self.send_json(404, {
                "error": "Endpoint not found"
            })

    def log_message(self, format, *args):
        pass


def start_demo():
    server = HTTPServer(("127.0.0.1", 0), DemoAPI)
    server.reference = None

    thread = threading.Thread(
        target=server.serve_forever,
        daemon=True
    )

    thread.start()
    return server
