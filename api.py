from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class APIHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/api/siswa":
            self.api_siswa()
        else:
            self.not_found()

    def api_siswa(self):
        data_siswa = [
            {
            "no":1,
            "nis":"0001",
            "nama":"Ahmad Hasyim Arifin",
            "alamat":"Banjarejo"
            },
            {
            "no":2,
            "nis":"0002",
            "nama":"Ahmad Koirul Amin",
            "alamat":"Kunduran"
            },
            {
            "no":3,
            "nis":"0003",
            "nama":"Alvin Rahmad V",
            "alamat":"Tambakrejo"
            },
            {
            "no":4,
            "nis":"0004",
            "nama":"Alvina Nur Santi",
            "alamat":"Todanan"
            },
            {
            "no":5,
            "nis":"0005",
            "nama":"Anggra Putra",
            "alamat":"Ngaringan"
            },
            {
            "no":6,
            "nis":"0006",
            "nama":"Indah Astriana",
            "alamat":"Kunduran"
            }
        ]

        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data_siswa, indent=4).encode())

    def not_found(self):
        self.send_response(404)
        self.end_headers()
        self.wfile.write(b"404 - API tidak ditemukan")


server = HTTPServer(("localhost", 8001), APIHandler)
print("API berjalan di http://localhost:8001/api/siswa")
server.serve_forever()