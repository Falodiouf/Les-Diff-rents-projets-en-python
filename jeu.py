# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 14:00:09 2025

@author: Falonne
"""

import random
print("👊Jeu de Bonneteau👊")
gobelets = [1,2,3]
print("L'objet a été bien caché; ,maintenant à vous de briser le silence ou pas ")
print("L'objet se trouve t-il entre le gobelet 1/ gobelet 2 ou gobelet 3?")
print("Veuillez entrer un chiffre du genre 1/2/3")

while True:
    rep_gameur = int(input("CHOISISSEZ:"))
    Ordi = random.choice(gobelets)
    
    if rep_gameur == Ordi:
        print("Woah!! Le silence est brisé")
    elif rep_gameur == 1 and Ordi == 2:
        print("Game Over")
    elif rep_gameur == 1 and Ordi == 3:
        print("Game Over")
    elif rep_gameur == 2 and Ordi == 3:
        print("Game Over")
    elif rep_gameur == 2 and Ordi == 1:
        print("Game Over")
    elif rep_gameur == 3 and Ordi == 1:
        print("Game Over")
    elif rep_gameur == 3 and Ordi == 2:
        print("Game Over")   
    elif rep_gameur > 3 or rep_gameur < 1:
         print("Erreur") 
         continue
    rep = input("Vous voulez Continuer ou stopper?(Tape *continuer* pour poursuivre)").lower()
    if rep == "continuer":
        continue
    else:
        print("Bye bye")
        break
        
    


