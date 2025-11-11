# -*- coding: utf-8 -*-
"""
Created on Thu Nov  6 06:20:42 2025

@author: Falonne
"""

import turtle as tl
tl.color('yellow')
tl.bgcolor('black')
tl.speed(10)
tl.hideturtle()
tl.setheading(50)
b = 0
while(b<200):
    tl.right(b)
    tl.forward(b*4)
    b = b+1
