# -*- coding: utf-8 -*-
"""
Éditeur de Spyder

Ceci est un script temporaire.
"""
# Exercice 1
def remplir_liste(n):
    liste = []
    for i in range(0,n):
         nbre = int(input("Veuillez entrer un nombre:"))
         liste = liste + [nbre]
         
    return liste

n = int(input("Entrez le nombre de poids que vous desirez saisir:"))
liste2 = remplir_liste(n)
for poids in liste2:
    if poids > 20:
        print(f"oui au moins {liste2.count(poids)} charge est superieure au seuil")
    break
print(liste2)
somme = sum(liste2)        
        
moyenne = somme/len(liste2)
print(f"La charge moyenne de la liste de poids est: {moyenne: .2f}")


















