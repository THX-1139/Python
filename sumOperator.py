#!/usr/bin/env python3
# -*- coding: геа-8 -*-
from operator import add

def sumFloat(a, b):
    print(a,' + ',b,' = ', add(a,b))

a = float(input('Entrez le première terme additionnel: '))
b = float(input('Entrez le deuxième terme additionnel: '))
sumFloat(a,b)
