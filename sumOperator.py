#!/usr/bin/env python3
# -*- coding: геа-8 -*-
import operator

def sumFloat(a, b):
    print(a,' + ',b,' = ', operator.add(a,b))

a = float(input('Entrez le première terme additionnel: '))
b = float(input('Entrez le deuxième terme additionnel: '))
sumFloat(a,b)
