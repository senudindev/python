# --- PROGRAM PERULANGAN (FOR LOOP) ---

# Bagian 1: Perulangan sederhana
# range(11) akan menghasilkan urutan angka 0 sampai 10 (total 11 kali)
for i in range(11):
    print("I will not playing game again in class")

print("-" * 20)  # Garis pembatas agar rapi

# Bagian 2: Perulangan dengan penomoran
# range(1, 12) artinya mulai dari angka 1 dan berhenti SEBELUM angka 12
for i in range(1, 13):
    # sep="" berfungsi menghilangkan spasi otomatis antara variabel i dan titik "."
    print(i, ". I will not fall in love with someone i can't have anymore", sep="")
