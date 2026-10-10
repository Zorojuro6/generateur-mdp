import argparse
import secrets
import string

LONGUEUR_MIN = 8

def generer_mot_de_passe(longueur, avec_symboles=True):
     if longueur < LONGUEUR_MIN:
        raise ValueError(f"La longueur doit être au moins de {LONGUEUR_MIN} caractères")
     caracteres = string.ascii_letters + string.digits
     if avec_symboles:
        caracteres += string.punctuation
     mot_de_passe ="" 
     for _ in range(longueur):
            mot_de_passe += secrets.choice(caracteres)
     return mot_de_passe

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--longueur", type=int, default=None, help="longueur du mot de passe")
    parser.add_argument("--sans-symboles", action="store_true", help="n'utilise que lettres et chiffres")
    args = parser.parse_args()

    if args.longueur is None:
        while True:
            saisie = input("Quelle longueur veux-tu pour ton mot-de-passe ?")
            try:
                longueur = int(saisie)
                if longueur >= LONGUEUR_MIN:
                    break
                print(f"Un mot de passe doit faire au moins {LONGUEUR_MIN} caractères")
            except ValueError:
                print("Ce n'est pas un nombre")
    else:
        longueur = args.longueur
        if longueur < LONGUEUR_MIN:
            parser.error(f"Un mot de passe doit faire au moins {LONGUEUR_MIN} caractères")            

    print(generer_mot_de_passe(longueur, not args.sans_symboles))

if __name__=="__main__":
    main()    