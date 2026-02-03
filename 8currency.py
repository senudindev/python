# Write code below 💖
usdollar = int(input("masukkan sisa usd: "))
riyal = int(input("masukkan sisa riyal: "))
euro = int(input("masukkan sisa euro: "))
yen = int(input("masukkan sisa yen: "))

idr = (16767.85 * usdollar) + (4471.95 * riyal) + (108.62 * yen) + (20050 * euro)
# Mengubah format ke ribuan dengan titik
# :.0f artinya kita menghilangkan angka di belakang koma (desimal)
# formatted_idr = "{:,.0f}".format(idr).replace(',', '.')
# print("Total sisa uang anda adalah: ", "RP",formatted_idr)

# Mengubah format ke ribuan dengan titik
# :.0f artinya kita menghilangkan angka di belakang koma (desimal)
# Langsung format di dalam print menggunakan f-string
# Langsung di dalam fungsi print (Paling Rapi)
print(f"Total sisa uang anda adalah: Rp {idr:,.0f}".replace(",", "."))
