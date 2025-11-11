# -*- coding: utf-8 -*-
"""
Created on Thu May 29 12:13:40 2025

@author: Falonne
"""

#Exercice5

def binary(nbre):
      if nbre == 0:
          return "0"
      result = ""
      while(nbre > 0):
           nbre = nbre // 2
           remain = nbre%2
           result = result + str(remain)
          
    
      return result

nbre = int(input("Veuillez entrer un nombre:"))
x = binary(nbre)
print("Le nombre binaire trouve est:",x)

nbre = str(input("Entrez un nombre s'il vous plait:"))
if nbre == "0":
    result = 0
    print(result)
else:
    liste = [] 
    result = 0
    for it in nbre:
       liste = liste + [int(it)]
    for i,chiffre in enumerate(reversed(liste)): 
            vive = 2**i
            result = result + chiffre*vive
    print("Le nombre en question est:",result)
 
CHARGE_MO = 90
CHARGE_MA = 120    
    
f_c = CHARGE_MO/CHARGE_MA    

print(f"Le facteur de charge de ce serveur est:{f_c: .3f}")    
    
def produit_scalaire(li1,li2):
    if (len(li1)!=len(li2)):
        print("ERROR")
    else:
        for i in li1:
         for j in li2:
           result = sum(i*j)
    
    return result

scalaire = produit_scalaire([2,3,4], [1,0,-1])
print("Le produit scalaire est:",scalaire)
    
    
    
    
    
    
    
    
    
    
    
    
    
