print("Bonjour avec Python")
while True:
        saisie = input("Quelle longueur veux-tu pour ton mot-de-passe?")
        try:
            longueur = int(saisie)
            break
        except ValueError:
            print("Ce n'est pas un nombre")
print(f"Longueur choisie: {longueur}")