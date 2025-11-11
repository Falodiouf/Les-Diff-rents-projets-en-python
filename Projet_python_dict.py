# -*- coding: utf-8 -*-
"""
Created on Mon Jun  9 19:33:37 2025

@author: Falonne
"""

import random

# Création d'un dictionnaire pour les questions, les options et les réponses
qcm = [
    {
        "question": "1. Combien font 2 + 4 ?",
        "options": ["A. 6", "B. 7", "C. 9", "D. 0"],
        "reponse": "A"
    },
    {
        "question": "2. Quelle est la sortie de int('2') ?",
        "options": ["A. 2", "B. Erreur", "C. '2'"],
        "reponse": "A"
    },
    {
        "question": "3. Que fait pip ?",
        "options": ["A. C'est un gestionnaire de paquets Python", "B. C'est un environnement"],
        "reponse": "A"
    },
    {
        "question": "4. Lequel des noms suivants respecte le style snake_case recommandé en python ?",
        "options": ["A. NomVariable", "B. nom_variable", "C. nomVariable", "D. nomvariable"],
        "reponse": "B"
    }
]

# Mélanger les éléments du dictionnaire
random.shuffle(qcm)

name = input("Veuillez entrer votre nom : ")
print(f"Bienvenue à la séance de QCM, {name}")

note = 0

for i in range(len(qcm)):
    quiz = qcm[i]
    print(quiz["question"])
    
    for option in quiz["options"]:
        print("\n",option)
    
    print("Attention, vous n'entrerez que les lettres A, B, C ou D.")
    choix = input(f"Veuillez entrer la réponse {i+1} : ").upper()

    while choix not in ["A", "B", "C", "D"]:
        print("Erreur : vous devez entrer A, B, C ou D.")
        choix = input(f"Veuillez entrer votre réponse {i+1} : ").upper()

    # Vérifier si la réponse est correcte
    while choix != quiz["reponse"]:
        note += 5
        break
        print("Vous avez la bonne réponse !!!")
        
    
    print("Votre réponse est fausse.")
    note -= 5

# Afficher la note finale
print(f"La note finale est : {note}/20")

