import string

from mdp import generer_mot_de_passe

def test_longueur():
    mot_de_passe = generer_mot_de_passe(12)
    assert len(mot_de_passe) == 12

def test_sans_symboles():
    mot_de_passe = generer_mot_de_passe(50, avec_symboles=False)
    for caractere in mot_de_passe:
        assert caractere not in string.punctuation

if __name__=="__main__":
    test_longueur()
    test_sans_symboles()
    print("Tous les tests passent")