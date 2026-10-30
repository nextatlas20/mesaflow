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


class TokenBucket:
    """Per-tenant token bucket used by the ingestion server."""

    def __init__(self, rate, capacity):
        self.rate = rate
        self.capacity = capacity
        self.tokens = capacity

    def take(self, amount=1):
        if self.tokens < amount:
            return False
        self.tokens -= amount
        return True
