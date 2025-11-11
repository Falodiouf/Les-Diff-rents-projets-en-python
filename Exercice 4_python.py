# -*- coding: utf-8 -*-
"""
Created on Thu May 29 12:12:46 2025

@author: Falonne
"""

def circuit():
    resistance = int(input("Entrez la valeur de la resistance (ohm):"))
    intensite =  int(input("Entrez La valeur de l'intensite (A):"))
    return resistance,intensite 

nbre1,nbre2 = circuit()
tension = nbre1*nbre2
print("La Tension aux bornes de la resistance est:",tension)

puissance_active = tension*nbre2
print("La puissance active est:",puissance_active)

Energie = (1000*0.001*3)
print(f"L'energie consommee en Kwh est: {Energie:.0f} Kwh")