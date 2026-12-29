from re import *

s = open('24.txt').readline()

m = 0
for i in finditer('[ABC]+', s):
    m = max(m, len(i.group()))

print(m)

# ==============================

from re import *

s = open('24_4602.txt').readline()

m = 0
for i in finditer('([DCB][AO])+', s):
    m = max(m, len(i.group())//2)
print(m)


# ==============================

from re import *

s = open('24_6636.txt').readline()

m = 0
for i in finditer('([2,4][1,3,5])+', s):
    m = max(m, len(i.group())//2)
print(m)



# ==============================


from re import *

s = open('okyVgRPB3.txt').readline()
m = 0
p = r'(DBAC)+(DBA|DB|D){0,1}'

for i in finditer(p,s):
    if len(i.group())>m:
        m = len(i.group())
        print(i.group())

print(m)



# ==================================
# арифметич. выражение


from re import *

s = open('24_17563 (1).txt').readline()

m = 0
for i in finditer('[789][0789]*([-*][789][0789]*)+', s):
    m = max(m, len(i.group()))
print(m)


# ============================

import re

s = open('PHOTO/13.txt').read()

best = 0
for part in re.findall(r'\d+', s):
    a = [int(c) for c in part]
    left = 0
    total = 0
    for right in range(len(a)):
        total += a[right]
        while total > 200:
            total -= a[left]
            left += 1
        if right - left + 1 > best:
            best = right - left + 1

print(best)
