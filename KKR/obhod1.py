def dfs(p:int):
    vis[p] = True
    ans.append(p+1)
    for j,el in enumerate(w[p]):
        if vis[j] is False and el == 1:
            dfs(j)
file = open('obhod2.txt')
n, s = map(int, file.readline().split())
w = [list(map(int, file.readline().split())) for i in range(n)]
s -= 1
vis = [False]*n
ans = []
dfs(s)
print(len(ans),ans)
