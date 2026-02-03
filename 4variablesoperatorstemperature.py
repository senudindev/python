# Meminta input suhu dalam celcius
# Fungsi input() selalu menghasilkan String, jadi kita bungkus dengan float() agar menjadi angka desimal.
celcius = float(input("Masukkan suhu dalam celcius: "))

# Konversi suhu ke fahrenheit
# Tanda * adalah kali. Operasi dalam kurung (...) dikerjakan terlebih dahulu.
fahrenheit = (celcius * 1.8) + 32

# Menggunakan f-string (huruf f sebelum tanda kutip) untuk menyisipkan variabel langsung.
# :.2f artinya format angka desimal dibatasi 2 digit di belakang koma.
print(f"Suhu dalam fahrenheit adalah {fahrenheit:.2f}°F")
