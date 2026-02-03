import time  # Mengimpor modul 'time' untuk menggunakan fungsi jeda (delay)

print("=== KALKULATOR PERSAMAAN KUADRAT STEP-BY-STEP ===")
print("Bentuk Umum: ax^2 + bx + c = 0\n")

# 1. Input Data
# Menggunakan float agar user bisa memasukkan koefisien desimal
a = float(input("Masukkan Koefisien x^2 (a): "))
b = float(input("Masukkan Koefisien x   (b): "))
c = float(input("Masukkan Konstanta     (c): "))

print("-" * 40) # Trik mencetak karakter berulang (-) sebanyak 40 kali untuk membuat garis pemisah
print(f"Langkah 1: Identifikasi Nilai")
print(f"Kita punya: a = {a}, b = {b}, c = {c}")
time.sleep(1)  # Memberikan jeda 1 detik agar user bisa membaca output perlahan

# 2. Menghitung Diskriminan
print("-" * 40)
print("Langkah 2: Hitung Diskriminan (D)")
print("Rumus: D = b^2 - 4ac")
print(f"D = ({b})^2 - 4 * {a} * {c}")

diskriminan = b**2 - 4 * a * c # Rumus B kodrat dikurang 4 dikali a dikali c
print(f"D = {b**2} - {4 * a * c}")
print(f"D = {diskriminan}")
time.sleep(1)

# 3. Logika Percabangan (Menentukan Nasib Akar)
print("-" * 40)
print("Langkah 3: Cek Kondisi Diskriminan")

# Menggunakan If-Elif-Else untuk menangani 3 kemungkinan kondisi matematika
if diskriminan > 0:
    print(f"Karena D ({diskriminan}) > 0, maka ada 2 AKAR BERBEDA.")
    print("Rumus: x = (-b ± √D) / 2a")

    # Hitung bagian-bagian rumus biar jelas
    akar_D = diskriminan**0.5 # Menghitung akar kuadrat dengan memangkatkan 0.5
    minus_b = -b
    pembagi = 2 * a

    print(f"\nDetail hitungan:")
    print(f"   √D (Akar Diskriminan) = {akar_D:.2f}")
    print(f"   -b (Minus b)          = {minus_b}")
    print(f"   2a (Pembagi)          = {pembagi}")

    # Hitung x1 dan x2
    x1 = (minus_b + akar_D) / pembagi
    x2 = (minus_b - akar_D) / pembagi

    print("-" * 40)
    print("HASIL AKHIR:")
    print(f"x1 = ({minus_b} + {akar_D:.2f}) / {pembagi} = {x1:.2f}")
    print(f"x2 = ({minus_b} - {akar_D:.2f}) / {pembagi} = {x2:.2f}")

elif diskriminan == 0:
    print(f"Karena D ({diskriminan}) == 0, maka hanya ada 1 AKAR KEMBAR.")
    print("Rumus Cepat: x = -b / 2a")

    x = -b / (2 * a)

    print("-" * 40)
    print("HASIL AKHIR:")
    print(f"x = {-b} / {2 * a} = {x:.2f}")

else:
    print(f"Karena D ({diskriminan}) < 0 (Negatif), maka TIDAK ADA AKAR REAL.")
    print("Akar dari angka negatif adalah bilangan imajiner.")

print("=" * 40)
