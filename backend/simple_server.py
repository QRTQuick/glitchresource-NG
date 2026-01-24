#!/usr/bin/env python3
"""
Simple test server to verify the backend works
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import sqlite3
from urllib.parse import urlparse, parse_qs
import hashlib

class GlitchResourceHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"message": "GlitchResource-NG API is running", "status": "healthy"}
            self.wfile.write(json.dumps(response).encode())
            
        elif parsed_path.path == '/api/resources':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # Get resources from database
            conn = sqlite3.connect('glitchresource.db')
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM resources WHERE is_active = 1")
            rows = cursor.fetchall()
            
            resources = []
            for row in rows:
                resources.append({
                    "id": row[0],
                    "title": row[1],
                    "description": row[2],
                    "tech_tag": row[3],
                    "category": row[4],
                    "snippet": row[5],
                    "is_active": row[7],
                    "created_at": row[8]
                })
            
            conn.close()
            self.wfile.write(json.dumps(resources).encode())
            
        elif parsed_path.path == '/api/users':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # Get users from database
            conn = sqlite3.connect('glitchresource.db')
            cursor = conn.cursor()
            cursor.execute("SELECT id, email, full_name, role, is_active, created_at FROM users")
            rows = cursor.fetchall()
            
            users = []
            for row in rows:
                users.append({
                    "id": row[0],
                    "email": row[1],
                    "full_name": row[2],
                    "role": row[3],
                    "is_active": row[4],
                    "created_at": row[5]
                })
            
            conn.close()
            self.wfile.write(json.dumps(users).encode())
            
        else:
            self.send_response(404)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"error": "Not found"}
            self.wfile.write(json.dumps(response).encode())
    
    def do_POST(self):
        if self.path == '/api/auth/login':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            email = data.get('email')
            password = data.get('password')
            
            if not email or not password:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"error": "Email and password required"}
                self.wfile.write(json.dumps(response).encode())
                return
            
            # Check user in database
            conn = sqlite3.connect('glitchresource.db')
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
            user = cursor.fetchone()
            
            if user and user[3] == hashlib.sha256(password.encode()).hexdigest():
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = {
                    "access_token": "mock_jwt_token_" + user[0][:8],
                    "token_type": "bearer",
                    "user": {
                        "id": user[0],
                        "email": user[1],
                        "full_name": user[2],
                        "role": user[6],
                        "is_subscribed": False  # Mock for now
                    }
                }
                self.wfile.write(json.dumps(response).encode())
            else:
                self.send_response(401)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"error": "Invalid credentials"}
                self.wfile.write(json.dumps(response).encode())
            
            conn.close()
        else:
            self.send_response(404)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"error": "Not found"}
            self.wfile.write(json.dumps(response).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()

def run_server():
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, GlitchResourceHandler)
    print("🚀 GlitchResource-NG Simple Server running on http://localhost:8000")
    print("📋 Test endpoints:")
    print("  GET  / - Health check")
    print("  GET  /api/resources - List resources")
    print("  GET  /api/users - List users")
    print("  POST /api/auth/login - Login (email/password)")
    print("\n📝 Test accounts:")
    print("  Admin: admin@glitchresource.ng / admin123")
    print("  Student: student@example.com / student123")
    print("\nPress Ctrl+C to stop")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Server stopped")
        httpd.server_close()

if __name__ == "__main__":
    run_server()