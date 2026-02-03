# Write code below 💖

import random

# Baris import random berfungsi untuk memanggil modul bawaan Python yang berisi fungsi-fungsi terkait angka acak
# Tanpa ini, Python tidak akan tahu cara menghasilkan angka random.

num = random.randint(
    0, 1
)  # Fungsi randint(0, 1) akan memilih angka bulat antara 0 atau 1.
# Kemungkinannya hanya dua: 0 atau 1.
# Kamu mengecek apakah angka yang keluar lebih besar dari 0.5.
# Karena randint(0, 1) hanya menghasilkan angka bulat, maka satu-satunya angka yang lebih besar dari 0.5 adalah 1.
if num > 0.5:
    print("Heads")
# print("Heads") : Jika num adalah 1, layar akan memunculkan "Heads".
else:
    print("Tails")
# else: : Jika tidak (artinya jika num adalah 0), maka...
# print("Tails") : Layar akan memunculkan "Tails".
