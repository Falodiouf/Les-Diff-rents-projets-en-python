# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 19:25:15 2025

@author: Falonne
"""

print("******Bienvenue au jeu de batonnets*******")

print("Le principe du jeu est très simple; vous choisissez des batonnets pas plus de 3 et vous devez tout faire pour ne pas être le dernier à en choisir")
print("Bonne chance!!!!")
nb = int(input("Entrez le nombre de joueurs à participer à la partie :"))
nb_baton = int(input("Entrez le nombre de batônnets dont vous disposerez :"))
while nb_baton > 1:
    for i in range(1,nb+1):
        joueur = int(input(f" Joueur{i}, Entrez le nombre de batônnet à retirer (Attention ce nombre est compris entre 1, 2 et 3):"))
        while joueur > 3 or joueur < 1 or  joueur > nb_baton:
            print("Erreur,Retrait invalide ou impossible☣️")
            joueur = int(input(f" Joueur{i}, Entrez le nombre de batônnet à retirer (Attention ce nombre est compris entre 1, 2 et 3):"))
            
        nb_baton = nb_baton - joueur
        if nb_baton == 1:
            print(f"Joueur{i+1} a perdu!!!")
            break
        elif nb_baton == 0:
            print(f"Joueur{i} a perdu!!!")
            break
        

            