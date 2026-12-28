import os
import random
from collections import Counter as counter
folder = os.path.dirname(os.path.abspath(__file__))
file = open(os.path.join(folder, "read.txt"), "r", encoding="utf-8")
l=[]
x = file.read()
c = x.lower()
F= c.split()

brain={}
value=[]

word=input('enter a word:')
for i in range(len(F)-1):
    if word == F[i]:
        value.append(F[i+1])
        brain[word]=value
if value:
    counts = counter(value) 
    b=random.choices(population=list(counts.keys()),weights=list(counts.values()),k=1)[0]
    print (word,b)
else:
    print('theres no such word in the file.')