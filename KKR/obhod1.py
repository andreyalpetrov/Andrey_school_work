def go(v):
    b[v] = True
    res.append(v+1)
    for i, x in enumerate(a[v]):
        if b[i] is False and x == 1:
            go(i)
t = open('obhod2.txt')
n, s = map(int, t.readline().split())
a = [list(map(int, t.readline().split())) for i in range(n)]
s -= 1
b = [False]*n
res = []
go(s)
print(len(res), res)
