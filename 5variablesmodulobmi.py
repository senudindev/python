# Kita menggunakan float() karena berat dan tinggi badan seringkali bukan angka bulat persis.
berat_badan = float(input("Masukkan berat badan dalam kilogram: "))
tinggi_badan = float(input("Masukkan tinggi badan dalam meter: "))

# Menghitung BMI
# Operator ** digunakan untuk pemangkatan (eksponensial).
# Di sini tinggi_badan dipangkatkan 2.
body_mass_index = berat_badan / (tinggi_badan**2)

print(f"Body Mass Index adalah {body_mass_index:.2f}")
