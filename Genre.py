# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 22:29:03 2025

@author: Falonne
"""

import requests

while True:
    prenom = str(input("Entre ton prenom :"))
    sexe = requests.get(f"https://api.genderize.io/?name={prenom}").json()

    print(f"{prenom} est probablement du sexe {sexe['gender']} ")