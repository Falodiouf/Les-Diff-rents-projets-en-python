# -*- coding: utf-8 -*-
"""
Created on Mon Jun  2 16:36:47 2025

@author: Falonne
"""

#Projet python
import random

questions = [
    "1. Combien font 2 + 4 ?",
    "2. Quelle est la sortie de int('2') ?",
    "3. Que fait pip ?",
    "4. Lequel des noms suivants respecte le style snake_case recommandé en python ?"
]

options = [
    ["A. 6", "B. 7", "C. 9", "D. 0"],
    ["A. 2", "B. Erreur", "C. '2'"],
    ["A. C'est un gestionnaire de paquets Python", "B. C'est un environnement"],
    ["A. NomVariable", "B. nom_variable", "C. nomVariable", "D. nomvariable"]
]

reponses = ["A", "A", "A", "B"]

name = input("Veuillez entrer votre nom : ")
print(f"Bienvenue à la séance de QCM, {name}")

# Mélanger les questions et options
indice = list(range(len(questions)))
random.shuffle(indice)


note = 0

for i in range(len(questions)):
    print(questions[i])
    for option in options[i]:
        print("\n",option)
    
    print("Attention, vous n'entrerez que les lettres A, B, C ou D.")
    choix = input(f"Veuillez entrer la réponse {i+1} : ").upper()

    while choix not in ["A", "B", "C", "D"]:
        print("Erreur : vous devez entrer A, B, C ou D.")
        choix = input(f"Veuillez entrer votre réponse {i+1} : ").upper()

    # Vérifier si la réponse est correcte
    if choix == reponses[i]:
        print("Vous avez la bonne réponse !!!")
        note += 5
    else:
        print("Votre réponse est fausse.")
        note -= 5

# Afficher la note finale
print(f"La note finale est : {note}/20")
