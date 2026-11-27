#!/usr/bin/env python3
import json
import os
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8081

class SystemAPIHandler(BaseHTTPRequestHandler):
    def send_json(self, status_code: int, payload: dict):
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self.send_json(200, {
                "status": "online",
                "hostname": os.uname().nodename,
                "kernel": os.uname().release,
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            })

        elif self.path == "/api/memory":
            meminfo = {}
            for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines()[:5]:
                key, val = line.split(":", 1)
                meminfo[key.strip()] = val.strip()
            self.send_json(200, {"source": "/proc/meminfo", "metrics": meminfo})

        else:
            self.send_json(404, {
                "error": "Endpoint not found",
                "available_endpoints": ["/api/health", "/api/memory"],
            })

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), SystemAPIHandler)
    print(f"JSON REST API running at http://{HOST}:{PORT}/api/health")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nAPI server stopped.")
        server.server_close()

