# Pehgitungan IP Mahasiswa

print(" MENGHITUNG IP ")

nama = input("Nama  : ")
npm = input("NPM    : ")

sks_statistik = 2
sks_pancasila = 2
sks_pemrograman = 3

nilai_statistik = float(input("Statistik : "))
nilai_pancasila = float(input("Pancasila : "))
nilai_pemrograman = float(input("Pemrograman : "))

total_bobot = (sks_statistik * nilai_statistik) + \
              (sks_pancasila * nilai_pancasila) + \
              (sks_pemrograman * nilai_pemrograman)

total_sks = sks_statistik + sks_pancasila + sks_pemrograman 

ip = total_bobot / total_sks 

print("\n HASIL PERHITUNGAN ")
print("Nama         : ", nama)
print("NPM          : ", npm)
print("Statistik    : ", nilai_statistik)
print("Pancasila    : ", nilai_pancasila)
print("Pemrograman  : ", nilai_pemrograman)
print("IP           : ", round(ip, 2))