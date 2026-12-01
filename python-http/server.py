import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):  # BaseHTTPRequestHandler logs each request
        if self.path == "/crash":
            print("crash requested", flush=True)
            os._exit(1)  # sys.exit() would only end this request's thread
        body = f"Hello from Python\nMESSAGE={os.getenv('MESSAGE', '')}\n".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


port = int(os.getenv("PORT", "8000"))
print("listening on port", port, flush=True)
ThreadingHTTPServer(("", port), Handler).serve_forever()
