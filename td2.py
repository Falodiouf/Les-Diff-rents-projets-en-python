# -*- coding: utf-8 -*-
"""
Created on Tue Jul  1 17:41:05 2025

@author: Falonne
"""

#Exercice 1
nbre = int(input("Entrez une valeur(entre 1 et 3):"))
while(nbre<1 or nbre>3):
    nbre = int(input("Entrez une valeur(entre1 et 3):"))

#Exercice 2
while(nbre<10 or nbre>20):
    nbre = int(input("Entrez une valeur(entre10 et 20):"))
    if(nbre>20):
        print("Plus petit!")
    elif(nbre<10):
        print("Plus grand!")

#Exercice 4
N = int(input("Entrez une valeur:"))
x = int(input("Entrez une valeur:"))
S1 = 0
S2 = 0
S3 = 0
S4 = 0
S5 = 0
S6 = 0
for i in range(1,N+1):
    S1 = S1 + 1/i
    if(i%2 == 0):
        S2 = S2 +1/i
        S4 = S4 + ((-1)**(i+1))*(1/i)
    elif(i%2 == 1):
        S3 = S3 + 1/i   
for i in range(1,N+1):
    S5 += x**(i)
    S6 += (x**(i))/i
    
S5 += 1
S6 += 1

print(f"S1 = {S1:.2f}")
print(f"S2 = {S2:.3f}")
print(f"S3 = {S3:.4f}")
print(f"S4 = {S4:.5f}")
print(f"S5 = {S5:.6f}")
print(f"S6 = {S6:.7f}")


#Exercice 5
def suite(n):
    if(n == 0):
        return 2
    elif(n == 1):
        return 3
    else:
        return suite(n-2) + ((-1)**n)*suite(n-1)
   
n = int(input("Entrez un entier:"))
print(f"Le {n}ieme terme de cette suite est: {suite(n)}")

#Exercice 6
n = int(input("Entrez un entier:"))
if(n == 0):
    Sn = 2
elif(n == 1):
    Sn = 3
elif(n == 2):
    Sn = -2
else:
    for i in range(3,n+1):
        Sn = (n-3) + ((-1)**n)*(n-1)

print(f"Sn = {Sn}")

#Exercice 7
J = int(input("Entrez le jour:"))
M = int(input("Entrez le mois:"))
A = int(input("Entrez l'annee:"))

nbJours = [31,28,31,30,31,30,31,31,30,31,30,31]

if(J < nbJours[M-1]):
    J += 1
else:
    if(M == 12):
        M = 1
        A += 1
    else:
        M = M + 1
        J = 1
print(f"La date prochaine est Le {J:2d}/{M}/{A}")
    
#Exercice 9

A = int(input("Entrez A:"))
B = int(input("Entrez B:"))
C = int(input("Entrez C:"))

if(A>B):
    A = B
    B = A
elif(A>C):
    A = C
    C = A
elif(B>C):
    H = B
    B = C
    C = H

print(f"Les valeurs triees sont: {A} , {B}, {C}")

























