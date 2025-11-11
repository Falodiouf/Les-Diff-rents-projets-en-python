# -*- coding: utf-8 -*-
"""
Created on Tue Jul  8 21:07:43 2025

@author: Falonne
"""

#Exercice 1

mydict = {"device ": "laptop" , "constructeur" : "acer" , "ram" : "8G" , "processeur" : "Intel core i5"
 , "stockage" : "500 G"}

#1 
mydict["stockage"] =  "750 G"

print(mydict)
#2
print(mydict.keys())
print(mydict.values())
print(mydict.items())

#3
mydict["Systeme d'exploitation"] = "Windows 10"
print(mydict)




#Exercice 2

dicPC = {"HP" : "11" , "Acer" : "7" , "Lenovo" : "17" , "Del" : "23"}
dicPhone = {"Sumsung" : "22" , "Iphone" : "9" , "Other" : "13"}
dicTablette = {"Sumsung" : "15", "Other" : "13"}

dic = dicPC | dicPhone | dicTablette
print(dic)
dicc = {**dicPC, **dicPhone, **dicTablette}
print(dicc)

#Exercice 3


n = int(input("Entrer une valeur:"))
dic = {}
for i in range(1,n+1):
    dic[i] = i**2
print(dic)
 

def dictionnaire():
   dic = {}
   l1 = []
   l2 = []
   n = int(input("Entrer une valeur:"))
   for i in range(1,n+1):
       l1 = l1 + [i]
       l2 = l2 + [i**2]
   print(l1)
   print(l2)
   for i in range(len(l1)):
       dic[l1[i]] = l2[i]
   return dic

print(dictionnaire())


#Exercice 4

from collections import Counter
l = str(input("Entrer une chaîne:"))
lettres = Counter(l)
for i,value in lettres.items():
    i = value
print(lettres)

#Exercice 5

def dictionnaire():
   dic = {}
   l1 = []
   l2 = []
   l = str(input("Entrer une chaîne:"))
   for i in list(l):
       l1 = l1 + [i]
   for i in range(len(l1)):
       l2 = l2 + [i] 
   print(l1)
   print(l2)
   for i in range(len(l1)):
       dic[l1[i]] = l2[i]
   return dic

print(dictionnaire())


#Exercice 6

def dic(l1):
   dic = {}
   for i in l1:
       if(i%2 == 0):
           dic[i] = "pair"
       else:
           dic[i] = "impair"
   return dic

print(dic([2,67,9,3]))


#Exercice 7

chaine = str(input("Entrez un texte:"))
liste1 = chaine.split()
print(liste1)
liste2 = []
for i in liste1:
    liste2 = liste2 + [len(i)]
dic = dict(zip(liste1,liste2))
print(dic)













