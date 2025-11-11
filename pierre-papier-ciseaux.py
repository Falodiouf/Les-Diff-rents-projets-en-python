# -*- coding: utf-8 -*-
"""
Created on Wed Oct 22 21:45:28 2025

@author: Falonne
"""

print("**Pierre_Papier_Ciseaux**")

import random
jeu = ["pierre", "papier", "ciseaux"]
name = input("Entrez votre nom:").lower()
while True:
    
    gamer = input(f" Mr/Mme {name} ,Entrez votre choix:").lower()

    Ordi = random.choice(jeu)
    print("Ordinateur : ",Ordi)

    if gamer == Ordi  or gamer == "":
        print("Match Nul")
    elif gamer == "pierre" and Ordi == "ciseaux":
        print(f"Mr/Mme {name} , Vous avez gagné Bravo!!!")
    elif gamer == "pierre"and Ordi == "papier":
        print("Perdu!!!!")
    elif gamer == "papier" and Ordi == "ciseaux":
        print("Perdu!!!!")
    elif gamer == "papier" and Ordi == "pierre":
        print(f"Mr/Mme {name} , Vous avez gagné Bravo!!!")
    elif gamer == "ciseaux" and Ordi == "pierre":
        print("Perdu!!!!")
    elif gamer == "ciseaux" and Ordi == "papier":
        print(f"Mr/Mme {name} , Vous avez gagné Bravo!!!")
    else:
        print("Faites attention, Reessayez")
        continue
    rep = input("Vous voulez Continuer ou stopper?(Ecrivez juste c pour poursuivre)").lower()
    if rep == "c":
        continue
    else:
        print("Alors, à la prochaine")
        break
    



