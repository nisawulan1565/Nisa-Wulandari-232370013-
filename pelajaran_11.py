#mendefinisikan fungsi
 
def luas_segitiga(a, t):
    return 1/2*a*t

alas = 4
tinggi = 7
luas = luas_segitiga(alas, tinggi)
print(f"Luas segi tiga = {luas}")

import datetime

def hitung_umur(tahun_lahir):
    e = datetime.datetime.now()
    return e.year - tahun_lahir

tahun_lahir = int(input("Tahun lahir ku : "))
umur = hitung_umur(tahun_lahir)
print(f"Umur ku adalah {umur}")