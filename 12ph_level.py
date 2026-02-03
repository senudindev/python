# Buat program ph_levels.py yang memeriksa apakah tingkat pH bersifat basa, asam, atau netral

ph = int(input("Masukan nilai pH (0-14) : "))
if ph > 7:
    print("Basic")
elif ph < 7:
    print("Acidic")
else:
    print("Neutral")
