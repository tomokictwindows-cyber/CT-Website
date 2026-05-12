import http.server, os, sys
os.chdir("/Users/tomokinakamura/Desktop/CT webiste claude")
handler = http.server.SimpleHTTPRequestHandler
with http.server.HTTPServer(("", 8080), handler) as httpd:
    httpd.serve_forever()
