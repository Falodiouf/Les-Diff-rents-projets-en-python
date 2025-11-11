# -*- coding: utf-8 -*-
"""
Created on Tue Jun 17 15:36:31 2025

@author: Falonne
"""

import sympy as sp
def g(x):
    return x
name = str(input("Entrer le nom de votre fonction:"))
x = str(input(f"Veuillez entrer chèr gameur votre fonction {name}:"))
print(g(x))
y = str(input("Veuillez entrer le premier point en lequel on va chercher la limite:"))
z =str(input("Veuillez entrer le second point en lequel on va chercher la limite:"))
expr1 = sp.limit(g,x,y)
print(expr1)
expr2 = sp.limit(g,x,z)
print(expr2)
g_prime = sp.diff(g,x)

#définition de la dérivée seconde
print("posons: g'(x) = 0")
result3 = sp.solve(g_prime,x)
print(f"Le(s) point(s) stationnaire(s) est(sont) : {result3}")
#Vérifions si ce point est un maximum ou un minimum
g_prime3 = sp.diff(y,x,2)
for i in result3:
    print(f"la dérivée seconde de {name} en {i} est : {g_prime3.subs(x,result3[1])}")
    if(g_prime3.subs(x,result3[i]) > 0):
        print("Ce point est bien un minimum local")   
    elif(g_prime3.subs(x,result3[i]) < 0):
        print("Ce point est bien un maximum local")   
    else:
        print("On ne peut rien dire")

