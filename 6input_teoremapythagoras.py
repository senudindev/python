# --- BAGIAN INPUT DASAR ---
username = input("Enter your name: ")  # Input standar (hasilnya teks/string)
print(username)

age = int(input("What is your age? "))  # Konversi string ke integer (bilangan bulat)
print(age)

# --- BAGIAN 1: PERSEGI PANJANG ---
# Meminta input panjang dan lebar persegi panjang
print("Hitung Luas dan Keliling Persegi Panjang")
panjang = float(input("Masukkan panjang persegi panjang: "))
lebar = float(input("Masukkan lebar persegi panjang: "))

# Menghitung luas dan keliling persegi panjang
luas = panjang * lebar
keliling = 2 * (panjang + lebar)  # Kurung menjamin penjumlahan dilakukan sebelum perkalian

print(f"Luas persegi panjang adalah {luas:.2f}")
print(f"Keliling persegi panjang adalah {keliling:.2f}")

# --- BAGIAN 2: SEGITIGA ---
# Meminta input sisi segitiga
print("Hitung Luas dan Keliling Segitiga")
sisi_a = float(input("Masukkan panjang sisi a segitiga: "))
sisi_b = float(input("Masukkan panjang sisi b segitiga: "))
sisi_c = float(input("Masukkan panjang sisi c segitiga: "))

# Menghitung luas dan keliling segitiga
keliling_segitiga = sisi_a + sisi_b + sisi_c
# Menggunakan "Rumus Heron" untuk menghitung luas segitiga sembarang
# Kita memanfaatkan variabel keliling_segitiga yang sudah dihitung sebelumnya untuk efisiensi.
luas_segitiga = (
    (keliling_segitiga / 2)
    * (keliling_segitiga / 2 - sisi_a)
    * (keliling_segitiga / 2 - sisi_b)
    * (keliling_segitiga / 2 - sisi_c)
)

print(f"Luas segitiga adalah {luas_segitiga:.2f}")
print(f"Keliling segitiga adalah {keliling_segitiga:.2f}")

# --- BAGIAN 3: LINGKARAN ---
# Meminta input jari-jari lingkaran
print("Hitung Luas dan Keliling Lingkaran")
jari_jari = float(input("Masukkan jari-jari lingkaran: "))

# Menghitung luas dan keliling lingkaran
print("Luas dan Keliling Lingkaran")
luas_lingkaran = 3.14 * jari_jari**2  # Pangkat 2
keliling_lingkaran = 2 * 3.14 * jari_jari

print(f"Luas lingkaran adalah {luas_lingkaran:.2f}")
print(f"Keliling lingkaran adalah {keliling_lingkaran:.2f}")
