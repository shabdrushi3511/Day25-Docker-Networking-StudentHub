
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class StudentHubHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/api":
            response = {
                "project": "StudentHub",
                "day": 25,
                "message": "Docker Networking is working!",
                "status": "Success"
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())

        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer(("0.0.0.0", 5000), StudentHubHandler)

print("StudentHub Backend running on port 5000")

server.serve_forever()
