t=open('obhod3.txt')
n,s=map(int,t.readline().split())
a=[list(map(int,t.readline().split())) for i in range(n)]
b=[False]*n
s-=1
b[s]=True
q=[s]
res=[]
while q:
    v=q.pop(0)
    res.append(v+1)
    for i in range(n):
        if not b[i] and a[v][i]==1:
            q.append(i)
            b[i]=True
print(len(res),res)
