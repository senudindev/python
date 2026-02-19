# ==========================================
# PERBANDINGAN CARA MENGGABUNGKAN TEKS & ANGKA
# ==========================================

# Kita akan menghitung kuadrat dari angka 1 sampai 3
print("--- HASILNYA SAMA, CARANYA BEDA ---\n")

# CARA 1: MENGGUNAKAN "LEM" (+) DAN "LABEL" (str)
# Ini cara manual/tradisional
print("Metode 1 (Concatenation):")
for i in range(1, 4):
    # Kita harus ubah angka 'i' dan 'i*i' menjadi tulisan dulu pakai str()
    # baru bisa disambung pakai tanda +
    print("Angka: " + str(i) + " | Kuadratnya: " + str(i*i))


print("\n" + "-"*35 + "\n")


# CARA 2: MENGGUNAKAN "FORMULIR" (f-string)
# Ini cara modern dan paling direkomendasikan
print("Metode 2 (f-string):")
for i in range(1, 4):
    # Cukup taruh 'f' di depan kutip, dan masukkan variabel ke dalam { }
    # Tidak perlu pakai str() dan tidak perlu pakai tanda +
    print(f"Angka: {i} | Kuadratnya: {i*i}")