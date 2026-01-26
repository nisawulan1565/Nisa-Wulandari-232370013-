from http.server import BaseHTTPRequestHandler, HTTPServer

class WebHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/" or self.path == "/home":
            self.home()
        elif self.path == "/about":
            self.about()
        elif self.path == "/harga":
            self.harga()
        else:
            self.not_found()

    def home(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"""
        <html>
        <head><title>Home</title></head>
        <body>
            <h1>Home</h1>
            <p>Selamat datang di website sederhana.</p>
            <a href="/about">About Us</a> |
            <a href="/harga">Harga</a>
        </body>
        </html>
        """)

    def about(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"""
        <html>
        <head><title>About Us</title></head>
        <body>
            <h1>About Us</h1>
            <p>Website ini dibuat menggunakan Python tanpa framework.</p>
            <a href="/home">Home</a>
        </body>
        </html>
        """)

    def harga(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"""
        <html>
        <head><title>Harga</title></head>
        <body>
            <h1>Daftar Harga</h1>
            <ul>
                <li>Paket Basic : Rp50.000</li>
                <li>Paket Standard : Rp100.000</li>
                <li>Paket Premium : Rp150.000</li>
            </ul>
            <a href="/home">Home</a>
        </body>
        </html>
        """)

    def not_found(self):
        self.send_response(404)
        self.end_headers()
        self.wfile.write(b"404 - Halaman tidak ditemukan")


server = HTTPServer(("localhost", 8000), WebHandler)
print("Website berjalan di http://localhost:8000")
server.serve_forever()