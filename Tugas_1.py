# Program Segitiga 

x = int(input("Masukkan angka : "))

# Bagian atas
bar = 0
while bar < x:
    kol = 0
    while kol < bar:
        print(" ", end="")
        kol += 1
    kol = bar
    while kol < x:
        print("* ", end="")
        kol += 1
    print()
    bar += 1

# Bagian bawah
bar = x - 2
while bar >= 0:
    kol = 0
    while kol < bar:
        print(" ", end="")
        kol += 1
    kol = bar
    while kol < x:
        print("* ", end="")
        kol += 1
    print()
    bar -= 1