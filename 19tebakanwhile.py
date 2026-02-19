# Program: Guess the Number (Game Tebak Angka)
# Deskripsi: Program menebak angka dengan batasan maksimal 5 kali percobaan.

guess = 0  # Variabel untuk menyimpan angka yang ditebak user
tries = 0  # Variabel counter (penghitung) jumlah percobaan

# Loop berjalan SELAMA (while):
# 1. Tebakan belum benar (guess != 6) DAN
# 2. Jumlah percobaan masih di bawah 5 (tries < 5)
while guess != 88 and tries < 5:
    guess = int(input("Tebak Angka: "))
    tries = tries + 1  # Menambah hitungan setiap kali user menebak

# Bagian pengecekan setelah loop berhenti
if guess != 88:
    # Jika loop berhenti karena tries sudah mencapai 5 tapi belum menebak benar
    print("Percobaan Habis.")
else:
    # Jika loop berhenti karena guess == 6
    print("Kau Benar!")
