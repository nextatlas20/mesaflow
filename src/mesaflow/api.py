"""HTTP ingestion API used by mesaflow deployments."""

from http.server import BaseHTTPRequestHandler


class IngestHandler(BaseHTTPRequestHandler):
    """Accept newline-delimited JSON records and forward them to the runtime."""

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)
        self.server.ingest(body)
        self.send_response(202)
        self.end_headers()
