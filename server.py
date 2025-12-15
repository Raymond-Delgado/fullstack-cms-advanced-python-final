from http.server import SimpleHTTPRequestHandler, HTTPServer

def run(server_class=HTTPServer, handler_class=SimpleHTTPRequestHandler):
    host = "localhost"
    port = 2026
    server_address = (host, port)
    httpd = server_class(server_address, handler_class)
    print(f"Serving HTTP on {host}:{port} (Ctrl+C to stop)...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
        httpd.server_close()

if __name__ == "__main__":
    run()

