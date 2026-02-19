import random  # Digunakan untuk program fakta random

# ==========================================================
# 1. PROGRAM RATING & GRADE
# ==========================================================
print("--- [1] Review & School Grade ---")
rating = float(
    input("Masukan Nilai Review (0.0 - 5.0): ")
)  # float(input) digunakan untuk menginput nilai float
if rating > 4.5:
    print("Rating: Extraordinary")
elif rating > 4:
    print("Rating: Excellent")
elif rating > 3:
    print("Rating: Good")
elif rating > 2:
    print("Rating: Fair")
else:
    print("Rating: Poor")

grade = int(
    input("\nInsert Grade Value (9-12): ")
)  # int(input) digunakan untuk menginput nilai integer
if grade == 9:
    print("Status: Freshman")
elif grade == 10:
    print("Status: Sophomore")
elif grade == 11:
    print("Status: Junior")
elif grade == 12:
    print("Status: Senior")
else:
    print("Status: TBD")

print("-" * 30)

# ==========================================================
# 2. RANDOM FUN FACTS
# ==========================================================
print("\n--- [2] Random Fun Fact ---")
num = random.randint(0, 5)  # random.randit Menghasilkan angka acak 0-5

if num == 0:
    print("Fact: Flamingos turn pink from eating shrimp.")
elif num == 1:
    print("Fact: The only food that doesn't spoil is honey.")
elif num == 2:
    print("Fact: Shrimp can only swim backwards.")
elif num == 3:
    print("Fact: A taste bud's life span is about 10 days.")
elif num == 4:
    print("Fact: It is impossible to sneeze while sleeping.")
elif num == 5:
    print("Fact: It is illegal to sing off-key in North Carolina.")

print("-" * 30)

# ==========================================================
# 3. PENENTU MUSIM (LOGICAL OR)
# ==========================================================
print("\n--- [3] Season Finder ---")
bulan = int(
    input("Masukan Angka Bulan (1-12): ")
)  # int(input) digunakan untuk menginput nilai integer

# Mengelompokkan bulan menggunakan operator 'or'
if bulan == 1 or bulan == 2 or bulan == 3:
    print("Season: Winter 🌨️")
elif bulan == 4 or bulan == 5 or bulan == 6:
    print("Season: Spring 🌱")
elif bulan == 7 or bulan == 8 or bulan == 9:
    print("Season: Summer 🌞")
elif bulan == 10 or bulan == 11 or bulan == 12:
    print("Season: Autumn 🍂")
else:
    print("Error: Bulan tidak valid!")

print("-" * 30)

# ==========================================================
# 4. KONVERSI BERAT PLANET
# ==========================================================
print("\n--- [4] Interplanetary Weight Converter ---")
earth_weight = float(
    input("Enter your weight on Earth: ")
)  # float(input) digunakan untuk menginput nilai float

print("""
Pilih Planet Tujuan:
1. Merkurius  2. Venus    3. Mars    4. Jupiter
5. Saturnus   6. Uranus   7. Neptunus
""")
planet_choice = int(
    input("Enter the planet number: ")
)  # int(input) digunakan untuk menginput nilai integer

# Rumus yang digunakan di balik layar:
# berat_di_planet_destinasi = berat_di_bumi X planet_multiplier
# contoh jika ingin mengetahui berat di planet mars maka = 70 X 0.38
# case di atas jika Berat badan 70KG

if planet_choice == 1:
    dest_name = "Merkurius"
    multiplier = 0.38
elif planet_choice == 2:
    dest_name = "Venus"
    multiplier = 0.91
elif planet_choice == 3:
    dest_name = "Mars"
    multiplier = 0.38
elif planet_choice == 4:
    dest_name = "Jupiter"
    multiplier = 2.53
elif planet_choice == 5:
    dest_name = "Saturnus"
    multiplier = 1.07
elif planet_choice == 6:
    dest_name = "Uranus"
    multiplier = 0.89
elif planet_choice == 7:
    dest_name = "Neptunus"
    multiplier = 1.14
else:
    dest_name = None

if dest_name:
    destination_weight = earth_weight * multiplier
    print(f"Your weight on {dest_name} would be {destination_weight:.2f} kg.")
else:
    print("Invalid Planet Number.")

print("\n--- Program Selesai ---")
