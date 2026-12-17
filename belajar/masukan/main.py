panjang = int(input("Masukan panjang persegi : ")) # int bisa diganti str, atau float, sedankan bool harus dibuat int dulu. misal bool(int(input))
lebar = int(input("Masukan lebar persegi : "))

luas = panjang * lebar
keliling = 2 * (panjang + lebar)
print(luas)
print(keliling)