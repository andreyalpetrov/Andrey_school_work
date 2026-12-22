z=open('ЗднN3.txt.txt')
n,s,f=map(int,z.readline().split())
inf=10**10
a=[list(map(int,z.readline().split())) for i in range(n)]
d=[inf]*n
s-=1
f-=1
d[s]=0
vis=[False]*n
p=[-1]*n
for i in range(n):
    for j in range(n):
        if a[i][j]==-1:
            a[i][j]=inf
for i in range(n):
    mi=inf
    for j in range(n):
        if not vis[j] and d[j]<mi:
            mi=d[j]
            u=j
    if mi==inf:
        break
    vis[u]=True
    for j in range(n):
        if a[u][j]!=0 and not vis[j] and d[j]>d[u]+a[u][j]:
            d[j]=d[u]+a[u][j]
            p[j]=u

path=[]
current=f
while current!=-1:
    path.append(current+1)
    current=p[current]
path.reverse()
print(d[f],end=';')
print(*path)

