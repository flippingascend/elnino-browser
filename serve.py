#!/usr/bin/env python3
"""
PS5 Payload Host - local web server.

Serves this folder over HTTP so the PS5 browser can load the payload page.
Exploit host pages are picky, so this server:
  - disables caching (PS5 browser caches aggressively)
  - sends correct MIME types for .js / .elf / .bin / .wasm
  - binds to all interfaces so the PS5 on your LAN can reach it

Usage:
    python serve.py            # port 8080
    python serve.py 9090       # custom port

Then on the PS5 browser go to:   http://<THIS-PC-IP>:8080/
Find <THIS-PC-IP> with `ipconfig` (Windows) / `ip addr` (Linux/mac).
"""
import http.server
import socketserver
import sys
import socket

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080

EXTRA_TYPES = {
    ".elf":  "application/octet-stream",
    ".bin":  "application/octet-stream",
    ".wasm": "application/wasm",
    ".js":   "application/javascript",
    ".mjs":  "application/javascript",
}

class Handler(http.server.SimpleHTTPRequestHandler):
    def guess_type(self, path):
        for ext, mime in EXTRA_TYPES.items():
            if path.endswith(ext):
                return mime
        return super().guess_type(path)

    def end_headers(self):
        # Kill caching so you always get the latest files on the PS5.
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        # Allow the page to fetch payloads cross-port if needed.
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stdout.write("  %s - %s\n" % (self.address_string(), fmt % args))


def lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    ip = lan_ip()
    print("=" * 52)
    print(" PS5 Payload Host  -  serving this folder")
    print("=" * 52)
    print(" On the PS5 browser, go to:")
    print("     http://%s:%d/" % (ip, PORT))
    print(" (Ctrl+C here to stop)")
    print("=" * 52)
    with Server(("0.0.0.0", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
