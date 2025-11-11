# -*- coding: utf-8 -*-
"""
Created on Tue Jul  1 12:25:37 2025

@author: Falonne
"""
###TD1 PYTHON
#Exercice1
nbre1 = int(input("Veuillez entrer un premier nombre:"))
nbre2 = int(input("Veuillez entrer un second nombre:"))
print("Ces deux nombres constitueront les extremites de votre intervalle!")
essai = int(input("Entre un nombre quelconque:"))
if(essai<nbre1 or essai>nbre2):
    print("Ce nombre est hors de l'intervalle!!")
elif(essai>=nbre1 or essai<=nbre2):
    print("Ce nombre appartient a l'intervalle")


#Exercice3

prix = float(input("Preciser nous le prix normal:"))
temps = int(input("Combien d'heures faites-vous?"))
montant = prix*temps
if(temps>=1 and temps<=39):
    print(f"Votre prix est : {montant}")
elif(temps>=40 and temps<=44):
    print(f"Votre prix est : {montant+ (montant*50/100)}")
elif(temps>=45 and temps<=49):   
    print(f"Votre prix est : {montant+ (montant*75/100)}")
else: 
    print(f"Votre prix est : {montant+ (montant*100/100)}")


#Exercice 4
    
heure = int(input("Entrez un nombre:"))
minutes = int(input("Entrer un nombre:"))

print(f"Dans une minute, il sera {heure} heure(s) {minutes+1}")

#Exercice 5

note = int(input("Entrez un nombre:"))
if(note < 10):
    print("Mention mediocre")
elif(note==10):
    print("Mention passable")
elif(note > 10 and note <15):
    print("Mention assez bien")
elif(note>=15 and note<18):
    print("Mention bien")
elif(note>18):
    print("Tres Bien!!")

#Exercice 6

nbre = int(input("Entrez un nombre:"))
for i in range(nbre+1,nbre+11):
    print(i)

#Exercice 7

def pgcd(a,b):
    if(a>b):
        return pgcd(a-b,a)
    elif(b>a):
        return pgcd(a,b-a)
    elif(a == b):
        return a

a = int(input("Entrez un nombre:"))
b = int(input("Entrez un nombre:"))
if(a<0 or b<0):
    a = int(input("Entrez un nombre:"))
    b = int(input("Entrez un nombre:"))
print(f"Le PGCD de {a} et de {b} est {pgcd(a,b)}")


























    
