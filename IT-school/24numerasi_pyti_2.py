s = open('24-296.txt').readline()
m = 0
for l in range(len(s)):
    for r in range(l+m, len(s)):
        k = s[l:r+1]
        if k.count('CD') <= 160:
            m = max(m, len(k))
        if k.count('CD')>160:
            break

print(m)

# ====================================
# не доконца решен, чёто надо после if прописать
s = open('24-263.txt').readline()
m = 3000
for l in range(len(s)):
    for r in range(l+m, l, -1):
        k = s[l:r+1]
        if k.count('Z') <= 120:
            m = min(m, len(k))
        


print(m)
# =================================

s = open('24-197.txt').readline()

m = 0
for l in range(len(s)):
    for r in range(l + m, len(s)):
        k = s[l:r+1]
        if k[0] not in 'XZ':
            break
        if len(k)%3==0 and all(k[i]+k[i+2] in ('XY', 'ZY') for i in range(0, len(k), 3)):
            m = max(m, len(k))
print(m)


# ==========================


s = open('24-337.txt').readline()
for x in 'QWRTYUIOPSFGHJKLZXVNM':
    s = s.replace(x, '*')
m = 0
for l in range(len(s)):
    for r in range(l + m, len(s)):
        k = s[l:r+1]
        if k[0] == '0' or '*' in k:
            break
        if k[-1] in '08':
            m = max(m, len(k))
print(m)
