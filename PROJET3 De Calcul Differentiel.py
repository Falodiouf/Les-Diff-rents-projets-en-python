# -*- coding: utf-8 -*-
"""
Created on Thu Jun 12 10:19:18 2025

@author: Falonne
"""

def definir_heure(liste1):
    liste2 = []
    def C(x):
        return x**3-12*x**2+36*x
   
    for L in liste1:
        x = L
        if(C(x)>5):
            liste2 = liste2 + [L]
    return liste2

liste1 = []
nbre = int(input("Veuillez entrer un nombre(en h):"))
if(nbre<0):
     nbre = int(input("Veuillez entrer encore une fois un nombre(en h):"))
for i in range(nbre+1):
     liste1 = liste1 + [i]
print(liste1)
print(definir_heure(liste1))