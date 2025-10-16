# Buat inputan angka awal
# Buat inputan angka akhir
# Buat fungsi untuk menentukan bilangan ganjil genap deret angka tersebut

angka_awal = int(input("Masukkan angka awal: "))
angka_akhir = int(input("Masukkan angka akhir: "))

def ganjil_genap(awal, akhir):
    ganjil = []
    genap = []

    for angka in range(awal, akhir + 1):
        if angka % 2 == 0:
            genap.append(angka)
        else:
            ganjil.append(angka)

    return ganjil, genap

angka_ganjil, angka_genap = ganjil_genap(angka_awal, angka_akhir)

print("Angka ganjil = " + str(angka_ganjil))
print("Angka genap = " + str(angka_genap))