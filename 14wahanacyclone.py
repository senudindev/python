# Write code below 💖
tinggi = int(input("Berapa cm tinggi badan anda :  "))
kredit = int(input("Berapa kredit yang anda miliki :   "))
if tinggi > 137 and kredit > 10:
    print("enjoy the ride")
elif tinggi < 137 and kredit > 10:
    print("Kamu tidak cukup tinggi")
elif tinggi > 137 and kredit < 10:
    print("Saldo kredit kamu tidak cukup")
else:
    print("Kamu tidak memenuhi syarat keduanya")
