buah = ['jeruk', 'mangga', 'melon']
print(buah)
print(buah[0])  # mengakses item berdasarkan index

for i in buah:
    print(i)

buah.append('apel') # menambahkan item di akhir list
print(buah)

buah.remove('jeruk') # menghapus item berdasarkan nama
print(buah)

buah.pop() # menghapus item berdasarkan index, default index terakhir
print(buah)

# =========================================================================
angka = [1, 2, 3, 4, 5, 6]

hasil_kuadrat = map(lambda x: x**2, angka)
print(hasil_kuadrat)
print(list(hasil_kuadrat))

def genap(x):
    return x % 2 == 0

def ganjil(x):
    return x % 2 == 1

# untuk filter, harus ada fungsi yang mengembalikan nilai boolean
bilangan_genap = filter(genap, angka)
print(list(bilangan_genap))

bilangan_ganjil = filter(ganjil, angka)
print(list(bilangan_ganjil))