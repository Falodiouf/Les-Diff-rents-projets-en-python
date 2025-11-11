# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 20:07:15 2025

@author: Falonne
"""
import random
name = []
print("Taper STOP pour vous arreter")
while True:
    nom = str(input("Entre ton prenom :"))
    if nom == "STOP":
         print("Programme terminee Futur Einstein/Futur Ducobu")
         break
    else:    
   
        QI = random.randint(80,190)
        if nom  not in name:
            name.append(nom)
            print(f"Votre QI est approximativement : {QI}")
        elif nom in name:
            print("Deja present, reesaie")
    
        
    










