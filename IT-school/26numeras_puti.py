

f= open('26-110.txt')
d= {}
n = int(f.readline())
for _ in range(n):
    r, t = map(int, f.readline().split())
    d[r] = d.get(r, set()) | {t}

d = sorted(d.items(), key = lambda x: -x[0])

m = 0

for r, t in d:
    t = sorted(t)
    k = 1
    for i in range(len(t)-1):
        if t[i + 1] -t[i] -1<= 10:
            k += t[i+1]-t[i]
            if m< k:
                m = k
                ot = r
        else:
            k = 1

print(m, ot)
