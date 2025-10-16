# Buat deret untuk bilangan prima atau bukan

# def cek_prima(angka):
#     if (angka % 1 == 0 and angka % angka == 0):
#         return f"Bilangan {angka} adalah PRIMA"
#     else:
#         return f"Bilangan {angka} BUKAN PRIMA"
    
# print(cek_prima(2))

angka_awal = int(input("Masukkan angka awal: "))
angka_akhir = int(input("Masukkan angka akhir: "))

def ganjil_genap(awal, akhir):    
    prima = []

    for angka in range(awal, akhir + 1):
        if angka > 1:
            for i in range(2, int(angka**0.5) + 1):
                if (angka % i) == 0:
                    break
            else:
                prima.append(angka)

    return prima

angka_prima = ganjil_genap(angka_awal, angka_akhir)

print("Angka prima = " + str(angka_prima))