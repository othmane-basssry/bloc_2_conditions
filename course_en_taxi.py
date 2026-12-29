prix = float(input("prix au compteur:"))
heure = int(input("heure (0 à 23) :"))

if prix < 0 or heure < 0 or heure > 23 :
    print ("invalide ")
elif heure >= 20 or heure < 6 :
    prix_m = prix * 1.5
    print(f"a payer : {prix_m}")
else :
    print(f"a payer : {prix}")

 


