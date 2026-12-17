import math

# Penjumlahan = '+'
# Pengurangan = '-'
# Perkalian = '*'
# Pembagian = '/'
# Pembagian bulat (Floor Division) = '//'
# Sisa Bagi (Modulus) = '%'
# Pangkat ( Exponent) = '**'

# Lingkaran
jarijari = int(input("Masukan jari-jari lingkaran : "))
luas = math.pi * jarijari * jarijari
keliling = 2 * math.pi * jarijari
print(f"Jadi luas lingkaran adalah {luas} dan kelilingnya {keliling}")

# Akar Kuadrat
angka = int(input("Masukan angka : "))
print(f"Akar kuadrat dari {angka} adalah {math.sqrt(angka)}")