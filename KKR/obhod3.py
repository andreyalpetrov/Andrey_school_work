f=open('obhod2.txt')
n,s=map(int,f.readline().split())
m=[list(map(int,f.readline().split())) for i in range(n)]
vis=[False]*n
s-=1
vis[s]=True
q=[s]
ans=[]
while q:
    z=q.pop(0)
    ans.append(z+1)
    for i in range(n):
        if not vis[i] and m[z][i]==1:
            q.append(i)
            vis[i]=True
print(len(ans),ans)
