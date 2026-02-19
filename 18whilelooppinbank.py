# Program: Sistem Validasi PIN ATM
# Deskripsi: Menggunakan perulangan 'while' untuk mengunci akses sampai PIN benar.

print("BANK OF CODÉDEX")

# Langkah 1: Meminta input pertama kali
# Kita gunakan int() karena PIN biasanya berupa angka bulat
pin = int(input("Masukkan kode PIN: "))

# Langkah 2: Perulangan (While Loop)
# Loop ini akan terus berjalan SELAMA (while) PIN yang dimasukkan TIDAK SAMA DENGAN (!=) 1234
while pin != 1234:
    # Selama salah, program akan terus meminta input ulang
    pin = int(input("Kode PIN Salah. Masukkan Kode PIN Lagi: "))

# Langkah 3: Konfirmasi Akhir
# Baris ini hanya akan dieksekusi jika kondisi di 'while' sudah menjadi False (PIN sudah benar)
if pin == 1234:
    print("Kode PIN Benar!")
