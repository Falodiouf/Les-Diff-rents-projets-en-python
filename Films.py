# -*- coding: utf-8 -*-
"""
Created on Fri Oct 24 13:54:02 2025

@author: Falonne
"""

import tkinter as tk
from playsound import playsound
import random

films = {
    "Titanic": "titanic.mp3",
    "Avengers": "avengers.mp3",
    "Harry Potter": "harry.mp3"
}

def jouer():
    global reponse
    reponse = random.choice(list(films.keys()))
    playsound(films[reponse])

def verifier():
    if rep.get().strip().lower() == reponse.lower():
        result.config(text="✅ Bravo !")
    else:
        result.config(text=f"❌ Mauvais ! C’était {reponse}")

app = tk.Tk()
app.title("Blindtest Films & Séries")

message = tk.Label(app, text="Bienvenue dans le game🎶")
message.pack()

jeu = tk.Button(app, text="Jouer au jeu", command=jouer)
jeu.pack(pady=10)

rep = tk.Entry(app)
rep.pack()

btn_valider = tk.Button(app, text="Valider", command=verifier)
btn_valider.pack(pady=5)

result = tk.Label(app, text="")
result.pack()

app.mainloop()