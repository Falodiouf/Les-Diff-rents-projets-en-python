# -*- coding: utf-8 -*-
"""
Created on Wed Jul  9 22:03:30 2025

@author: Falonne
"""

#Exercice 1

age = 81
personne = ("Dupont","Maurice",age,25,59000)
print(personne[0])
print(personne[2]) #Je vois que ma variable age pré-déclarée a été pris en compte

age = 45
personne = ("Dupont","Maurice",age,25,59000)
print(personne[2]) #Ca a changé

#Exercice 2
tuple1 = (23,56)
for i in range(len(tuple1)):
    #print(f"tuple1[{i}] = {tuple1[i]}")
    if(i<i+1):
       i = i-1
    print(f"tuple1[{i}] = {tuple1[i]}")# Le tuple a été inversé
    if(i<len(tuple1)):
        i = len(tuple1)
    print(f"tuple1[{i}] = {tuple1[i]}")# erreur
    
    
    
#Exercice 3   
    
def trouve(N1,x):
    for i in range(len(N1)):
        if(N1[i] == x):
            print(f"L'élément existe bel et bien et se trouve à la position {i}")
            return "bye"
        else:
            return -1
print(trouve((2,4),34))
         
       
#Exercice 4
def concatenation(T1):
    T2 = ()
    T2 = T2 +  (max(T1),min(T1)) 
    return T2
    
print(concatenation((1,34,12345,90))) 


  
#Exercice 5
def multiplie(nombres,n):
    N2 = ()
    if(n == 0):
        print("Opération invalide")
    for i in nombres:
        N2 = N2 + (n*i,)
    return N2
    
print(multiplie((1,2,4),10)) 




#Exercice 6

def separe(T1):
    T2 = ()
    T3 = ()
    T4 = ()
    for i in T1:
        if(i%2 == 0):
            T2 = T2 + (i,)
        elif(i%2 == 1):
            T3 = T3 + (i,)
    T4 = T4 + (T2,T3)
    return T4
        
print(separe((11,2,6,9)))
















  
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
        