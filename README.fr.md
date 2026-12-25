Français | [English](README.md)

# Générateur de mots de passe
Génère des mots de passe suivant une logique précis. Codé en python.

## Fonctionnalités
- Génère un mot de passe aléatoire avec le module `secrets`, conçu pour la sécurité.
- Refuse les longueurs inférieures à 8 caractères.
- Des tests automatiques vérifient la longueur, l’absence de symboles et le refus des longueurs trop courtes.
- La longueur se donne par une question interactive ou par l’option `--longueur`.
- Si tu tapes autre chose qu’un nombre à la question, il redemande.
- Affiche l’aide avec `--help`.

## Installation
- Version de python utilisé: Python 3.14.8
- Installation de `pytest` sur git bash avec la commande `py -m pip install pytest` pour les tests.

## Utilisation
`py mdp.py` : la commande pour lancer le programme sur git bash.
`py mdp.py` --longueur 20 : génère un mot de passe de 20 caractères avec symboles inclus.
`py mdp.py --longueur 20 --sans-symboles` : génère un mot de passe de 20 caractères  sans symboles.


## Options

`-- longueur`: afiiche la longueur du mot de passe choisie.
`--sans-symboles`:affiche un mot de passe sans symboles.
`--help`: affiche l’aide du programme et s’arrête, sans rien générer.

## Tests
On lance les tests avec la commande `py -m pytest`. Il cherche toutes les fonctions dont le nom commence par `test_` les lance toutes, et rapporte le résultat de chacune séparément.

## Structure du projet
- `mdp.py` : programme principale.
- `test_mdp.py` : test sur le programme principale.
- `.gitignore` : ignore le programme d'essaie .

## Pourquoi `secrets` et pas `random` ?
`random` produit des nombres prévisibles : une suite calculée par une formule, qu’on peut reconstituer. 
`secrets` s’appuie sur la source aléatoire du système d’exploitation, conçue pour la cryptographie. Pour un mot de passe, on veut l’imprévisible.

## Limites connues
- Ne garantit pas au moins un chiffre, une majuscule et un symbole.

## Améliorations futures
- Possibilité de garantir au moins un chiffre, une majuscule et un symbole.