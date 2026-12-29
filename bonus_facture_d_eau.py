volume = int(input("entre volume en m³ : "))

if volume < 0 :
    print("invalide")
elif volume <= 6 :
    resulta = volume *2 
elif volume <= 14 :
    total = (6*2) + (volume-6)*5 
else :
    total = (6 * 2) + (14 * 5) + (volume-6-14)*8
print(f"a payer : {total} DH")