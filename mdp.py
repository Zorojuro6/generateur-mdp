import secrets
import string

caracteres = string.ascii_letters + string.digits + string.punctuation

print("Bonjour avec Python")

while True:
        saisie = input("Quelle longueur veux-tu pour ton mot-de-passe?")
        try:
            longueur = int(saisie)
            if longueur >= 8:
                  break
            print("Un mot de passe doit faire au moins 8 caractères")
        except ValueError:
            print("Ce n'est pas un nombre")

mot_de_passe =""
for _ in range(longueur):
     mot_de_passe += secrets.choice(string.ascii_letters + string.digits + string.punctuation)

print(mot_de_passe)
 