# -*- coding: utf-8 -*-
"""
Created on Tue Jul  1 13:50:56 2025

@author: Falonne
"""

#Exercice 8

l = []
n = int(input("Entrez le nombre total d'entiers :"))

for i in range(n):
    entier = int(input("Entre une valeur:"))
    l = l + [entier]
print(l)
somme = sum(l)
print(f"La somme de ces entiers est : {somme}")
moyenne = somme/len(l)
print(f"La moyenne de ces entiers est : {moyenne}")
 
#Exercice 9

chiffre = int(input("Entre une valeur:"))
somme = 0
for i in range(1,chiffre):
    if(chiffre%i == 0):
        somme = somme + i
if(chiffre == somme):
    print("Ce nombre est parfait!!")
else:
    print("Ce nombre n'est pas parfait")
    
#Exercice 10
nbre1 = int(input("Entre une valeur:"))
nbre2 = int(input("Entre une valeur:"))
produit = 0
for i in range(nbre2):
    produit = produit + nbre1

print(f"Le produit de ces entiers : {produit}")


#Exercice 11

premier = True

N = int(input("Entre une valeur:"))
if(entier<2):
    print(f"{N}c'est pas un nombre premier")
else:
    for i in range(2,N+1):
        if(N%i==0):
            premier = False
            break
        if(premier == True):
            print("C'est un nombre premier")
        else:
            print("Ce n'est pas un nombre premier")
 
#Exercice 12
cpt = 0
somme = 0
while(True):
    nbre = float(input(f"note {cpt+1}:"))
    if(nbre<0):
        break
    somme = somme+nbre
    cpt = cpt+1
if cpt>0:
    moyenne = somme/cpt
    print(f"La moyenne de ces {cpt} notes : {moyenne}")
else:
    print('Note invalide surement')


#Exercice 12
result = 1
nbre = int(input("Entrez une valeur:"))
for i in range(1,nbre+1):
    result = result*i
print(f"le factoriel de {nbre} est: {result}")

             
#while
i = 1
result = 1
nbre = int(input("Entrez une valeur:"))
while(i<nbre):
    result = result*i
    i += 1
print(f"le factoriel de {nbre} est: {result*nbre}")

             

























