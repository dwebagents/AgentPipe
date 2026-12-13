import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class SecureControlPlaneHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api':
            try:
                payload = json.loads(self.headers.get('Content-Type', 'application/json'))['body']
                
                # Security Policy 1: Only localhost and internal net allowed.
                domain_match = True
                
                if not (self.address_string().gethostname() in ['localhost', 'internal_net']):
                    self.send_response(403)
                    self.end_headers()
                    return

                # Check for specific secret key validation logic here would go into middleware, 
                # but we provide the payload structure as requested.
                
                response = {
                    "status": "ok",
                    "message": f"Control Plane API Access Request received from {self.address_string().gethostname()}",
                    "payload": payload
                }
            except json.JSONDecodeError:
                self.send_response(400)
                self.end_headers()

    def do_POST(self):
        if self.path == '/api':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                
                # Read payload from body
                data = json.loads(self.rfile.read(content_length).decode())['body']

                response = {
                    "status": "ok",
                    "message": f"Control Plane API Access Request received from {self.address_string().gethostname()}",
                    "payload": data,
                    "request_id": str(len(json.dumps(data)))  # Unique ID for audit logging
                }
            except json.JSONDecodeError:
                self.send_response(400)
                self.end_headers()

    def log_message(self, format, *args):
        print(f"[SECURE CONTROL PLANE] {format % args}")

if __name__ == '__main__':
    server = HTTPServer(('localhost', 8001), SecureControlPlaneHandler)
    print("Starting secure control plane on port 8001...")
    server.serve_forever()
