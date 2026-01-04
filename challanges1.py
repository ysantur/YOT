#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jan  3 17:12:37 2026

@author: bilgech
"""

import random 

# 1.soru
# (a+b)^2 = a^ + 2*a*b + b^2

a= [random.randint(1, 10) for i in range(10)]

b= [random.randint(1, 10) for i in range(10)]

print( all([ True if ((x+y)**2) == (x**2 +2*x*y + y**2) else False for x,y in zip(a,b) ]) )


# 2.soru
# e sayısı
faiz=100
sure=365

e=[]

for i in range(100): 
    donem=int(365/sure)
    
    e.append((1+faiz/100)**donem)
    
    faiz/=2.
    sure/=2.
    
    if len(e)>2 and (e[-1] - e[-2])<0.001: break
    

# 3.soru 
#223/71 ile 22/7

pi="3."
pay=1
payda=7
for i in range(100):
    
    bolum=0
    while pay>payda: 
        pay=pay-payda
        bolum+=1
    
    if bolum>0: pi+=str(bolum) 
    pay*=10
    

# 4.soru
#derangement
s="python"
ls=[1 if all(a!=b for a,b in zip(s, ''.join(random.sample(s,len(s))))) else 0 for _ in range(10000)]
print(sum(ls))