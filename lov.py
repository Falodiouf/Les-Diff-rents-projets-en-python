# -*- coding: utf-8 -*-
"""
Created on Thu Nov  6 13:03:07 2025

@author: Falonne
"""

import math 
import turtle as tl
def love1(k):
    return 15*math.sin(k)**3
def love2(k):
    return 12*math.cos(k)-5 *math.cos(2*k) -2 *math.cos(3*k) - math.cos(4*k)
tl.speed(80000)
tl.bgcolor ('black')
for i in range (5000):
    tl.goto(love1(i)*20,love2(i)*20)
for i in range (5):
    tl.color ("red")
    tl.goto(0,0)
    tl.done