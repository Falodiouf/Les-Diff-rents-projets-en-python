# -*- coding: utf-8 -*-
"""
Created on Tue May 27 12:18:10 2025

@author: Falonne
"""

#Exercice 2

def dimensions():
    long = int(input("Veuillez entrer la longueur de la dalle:"))
    larg = int(input("Veuillez entrer la largeur de la dalle:")) 
    haut = int(input("Veuillez entrer la hauteur de la dalle:"))
    
    return long, larg, haut
x,y,z = dimensions()
volume = x*y*z
C = 9.806
print(f"Le volume du beton necessaire pour cette dalle:{volume:.0f}")

cout = 100*volume
print(f"Le cout total du beton necessaire pour cette dalle:{cout:.2f} euros")

masse = int(input("Veuillez entrer la masse de cette derniere(kg):"))
energie = masse*C*z
print("L'energie potentielle est:",energie)

