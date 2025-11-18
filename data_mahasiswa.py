data_mahasiswa = []
jumlah = int(input("Masukkan jumlah mahasiswa: "))

for i in range(jumlah):
    print(f"\nMahasiswa ke-{i+1}")
    nama = input("Masukkan nama: ")
    umur = input("Masukkan umur: ")
    alamat = input("Masukkan alamat: ")

    mahasiswa = {
        "nama": nama,
        "umur": umur,
        "alamat": alamat
    }
    data_mahasiswa.append(mahasiswa)

print("\n Data Mahasiswa ")
for i, mhs in enumerate(data_mahasiswa, start=1):
    print(f"\nMahasiswa {i}")
    print(f"Nama : {mhs['nama']}")
    print(f"Umur : {mhs['umur']}")
    print(f"Alamat : {mhs['alamat']}")