# program_verifikasi.py
# Program verifikasi tipe data inputan dari pengguna

# Meminta input dari pengguna
data = input("Masukkan Umur Kamu: ")

# Mengecek tipe data inputan
try:
    # Coba ubah ke integer
    angka = int(data)
    print("Data ini adalah angka integer. Angka =", angka)
except ValueError:
    try:
        # Jika gagal integer, coba ubah ke float
        angka = float(data)
        print("Data ini adalah data float. Angka =", angka)
    except ValueError:
        # Jika gagal juga, berarti string
        print("Data yang anda inputkan adalah tipe string")