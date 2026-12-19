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



# ==================================
# арифметич. выражение


from re import *

s = open('24_17563 (1).txt').readline()

m = 0
for i in finditer('[789][0789]*([-*][789][0789]*)+', s):
    m = max(m, len(i.group()))
print(m)
