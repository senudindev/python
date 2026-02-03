import random

pilihan = [
    "batu",
    "gunting",
    "kertas",
    "kadal",
    "robot",
]  # Mendefinisikan list pilihan yang berisi semua opsi yang tersedia dalam permainan

menang_atas = {
    "batu": ["gunting", "kadal"],
    "gunting": ["kertas", "kadal"],
    "kertas": ["batu", "robot"],
    "kadal": ["kertas", "robot"],
    "robot": ["gunting", "batu"],
}  # Ini adalah aturan inti permainan. Didefinisikan sebagai dictionary di mana kunci adalah pilihan pemain yang menang, dan nilai adalah list berisi pilihan-pilihan yang dikalahkan oleh kunci tersebut.

print("===========================")
print("🤖 Batu Gunting Kertas Kadal Robot Game")
print("===========================")
print("Pilih salah satu: batu / gunting / kertas / kadal / robot")
print("===========================")

player = input(
    "Masukkan pilihan kamu: "
).lower()  # Meminta pemain memasukkan pilihannya. .lower() memastikan input dikonversi menjadi huruf kecil, sehingga perbandingan kasus (misalnya, "Batu" vs "batu") tidak menjadi masalah.
komputer = random.choice(
    pilihan
)  # Menggunakan random.choice() untuk memilih satu elemen acak dari list pilihan sebagai pilihan komputer.

print(
    f"\nKamu memilih: {player}"
)  # Menampilkan pilihan yang telah dibuat oleh pemain dan komputer.
print(f"Komputer memilih: {komputer}")

if player == komputer:
    print(
        "Hasil: Seri 🤝"
    )  # Memeriksa jika pilihan pemain dan komputer sama. Jika ya, hasilnya adalah Seri.
elif komputer in menang_atas[player]:
    print(
        "Hasil: Kamu Menang! 🎉"
    )  # Memeriksa apakah pilihan komputer ada di dalam list pilihan yang dikalahkan oleh pilihan player. Jika pilihan komputer ada di dalam list kemenangan pemain (menang_atas[player]), maka pemain menang.
else:
    print(
        "Hasil: Kamu Kalah 😢"
    )  # Jika tidak Seri dan pemain tidak menang, maka satu-satunya kemungkinan yang tersisa adalah pemain kalah. Ini berarti pilihan komputer menang melawan pilihan pemain.
