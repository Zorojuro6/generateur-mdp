import pytest
import string

from mdp import generer_mot_de_passe

def test_refuse_longueur_trop_courte():
    with pytest.raises(ValueError):
        generer_mot_de_passe(7)

def test_longueur():
    mot_de_passe = generer_mot_de_passe(12)
    assert len(mot_de_passe) == 12

def test_sans_symboles():
    mot_de_passe = generer_mot_de_passe(50, avec_symboles=False)
    for caractere in mot_de_passe:
        assert caractere not in string.punctuation

