# -*- coding: utf-8 -*-
"""
Created on Tue Jun  3 10:40:39 2025

@author: Falonne
"""

animal = {}
animal["nom"] = "girafe"
animal["taille"] = 5.0
animal["poids"] = 1100
print(animal)

animal2 = {"nom": "singe","poids": 70, "taille":1.75}
#print(animal2)
#print(animal2["poids"])
#print(animal2[1])
"""print(len(animal2))
for cle in animal2:
    print(cle,animal2[cle])
print(animal2.keys())
print(animal2.values())    
for i in animal2.keys():
    print(i) 
print(animal2.items())    
for key,val in animal2.items():
    print(key,":",val)
del(animal2["poids"])    
print(animal2)"""
for i in animal2:
    if(i == "taille"):
        continue
    print(i)


























