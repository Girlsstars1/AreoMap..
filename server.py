import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

# استيراد كودك ودوالك كما هي بدون أي تعديل عليها
from aeromap_code import (
    search_flight,
    check_crowd,
    alternative_route,
    checklist,
    update_checklist
)


class AeroMapHandler(BaseHTTPRequestHandler):
    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/":
            try:
                with open("index.html", "r", encoding="utf-8") as f:
                    html = f.read().encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(html)))
                self.end_headers()
                self.wfile.write(html)
            except FileNotFoundError:
                self.send_error(404, "index.html not found")

        elif parsed.path == "/api/flight":
            qs = parse_qs(parsed.query)
            num = qs.get("number", [""])[0]
            result = search_flight(num)
            if isinstance(result, dict):
                self.send_json({"found": True, "number": num.strip().upper(), "flight": result})
            else:
                self.send_json({"found": False, "message": result}, status=404)

        elif parsed.path == "/api/crowd":
            qs = parse_qs(parsed.query)
            pct = int(qs.get("pct", ["25"])[0])
            self.send_json({
                "percentage": pct,
                "status": check_crowd(pct),
                "route_advice": alternative_route(pct)
            })

        elif parsed.path == "/api/checklist":
            done = sum(1 for v in checklist.values() if v)
            total = len(checklist)
            self.send_json({
                "checklist": checklist,
                "progress": int((done / total) * 100)
            })

        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/checklist":
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            updated = update_checklist(payload.get("item"), payload.get("state", True))
            done = sum(1 for v in updated.values() if v)
            total = len(updated)
            self.send_json({
                "checklist": updated,
                "progress": int((done / total) * 100)
            })
        else:
            self.send_error(404, "Not Found")

    def log_message(self, format, *args):
        pass



if __name__ == "__main__":

    port = int(os.environ.get("PORT", 8000))

    server = HTTPServer(
        ("0.0.0.0", port),
        AeroMapHandler
    )

    print("AeroMap is running on port:", port)

    server.serve_forever()
