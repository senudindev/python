# Program: Kalkulator Parkir Sederhana
# Deskripsi: Menghitung biaya parkir berdasarkan durasi jam dan jenis kendaraan
# Input: Jenis kendaraan (1/2), Jam masuk, Jam keluar

import math  # Mengambil fungsi matematika seperti ceil untuk pembulatan ke atas

# Tampilan Menu Awal
print("--- Menu Parkir ---")
print("1. Motor = 1000/Jam")
print("2. Mobil = 1500/Jam")

# Mengambil input pilihan kendaraan dari pengguna
pilihan = input("Pilih Jenis Kendaraan (1/2): ")

# Logika Percabangan (Control Flow) untuk menentukan tarif
if pilihan == "1":
    harga_per_jam = 1000
    kendaraan = "Motor"
elif pilihan == "2":
    harga_per_jam = 1500
    kendaraan = "Mobil"
else:
    # Mengamankan program jika input user salah
    print("Pilihan Tidak Valid")
    harga_per_jam = 0
    kendaraan = "Tidak Diketahui"
    exit()

# Mengambil input waktu (menggunakan float agar bisa menerima desimal/menit)
jam_masuk = float(input("Jam masuk (contoh 08.00): "))
jam_keluar = float(input("Jam keluar (contoh 10.30): "))

# Proses Hitung Durasi
durasi = jam_keluar - jam_masuk

# Pembulatan ke atas: misal 1.1 jam tetap dihitung 2 jam
jam_fix = math.ceil(durasi)

# Hitung Total Pembayaran
total_bayar = jam_fix * harga_per_jam

# Menampilkan Output Struk
print("\n---- STRUK PARKIR ----")
print(f"Jenis Kendaraan: {kendaraan}")
print(f"Total Jam      : {jam_fix} jam")  # f-string untuk memasukkan variabel ke teks
print(f"Total Bayar    : Rp. {total_bayar}")
print("----------------------")
