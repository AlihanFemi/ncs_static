#!/usr/bin/env python3
"""
Simple HTTP server for serving the archived Next Stage Challenge website
"""
import http.server
import socketserver
import os

# Set the port
PORT = 5000

# Change to the current directory
web_dir = os.getcwd()
os.chdir(web_dir)

# Create a custom handler that allows CORS and sets proper headers
class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        # Disable caching for Replit environment
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

# Create server
with socketserver.TCPServer(("0.0.0.0", PORT), CustomHTTPRequestHandler) as httpd:
    print(f"Server running at http://0.0.0.0:{PORT}")
    print("Serving directory:", web_dir)
    httpd.serve_forever()