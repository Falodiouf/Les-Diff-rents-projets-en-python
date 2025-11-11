# -*- coding: utf-8 -*-
"""
Created on Tue May 27 12:44:04 2025

@author: Falonne
"""

#Exercice 3
 
def dim():
    masse = int(input("Veuillez entrer la masse de l'objet:"))
    vitesse = int(input("Veuillez entrer la vitesse de l'objet:"))
    rayon = int(input("Veuillez entrer le rayon de l'objet:"))
    acce = int(input("Veuillez entrer l'acceleration de l'objet:"))
    
    return masse,vitesse,rayon,acce

x,y,z,t = dim()
energie_cinetique = (x*(y**2))/2
print("L'energie cinetique de cet objet est:",energie_cinetique)

moment = x*y*z
print("Le moment cinetique de cet objet est:",moment)

force = x*t
print("La Force de cet objet est:",force)

