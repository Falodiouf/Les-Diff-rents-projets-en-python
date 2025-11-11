# -*- coding: utf-8 -*-
"""
Created on Thu May 29 14:44:18 2025

@author: Falonne
"""

import random
x = random.randint(1,100)
cpt = 0
nbre = int(input("Veuillez saisir un chiffre:"))
while(nbre!=x):    
    if(nbre < x):
        print("C'est trop petit")
    elif(nbre > x):
        print("C'est trop grand")
    
    cpt += 1 
    nbre = int(input("Veuillez faire plus d'effort cher joueur:"))
     
print("Felicitations, c'est correct.",
      "On se revoit plus tard!!!!!")
print("Le nombre de tentatives est:",cpt) 
  