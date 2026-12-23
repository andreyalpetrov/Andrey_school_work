
def f(s,m):
    if s<=19: return m%2==0
    if m==0: return 0
    h = [f(s-2,m-1),f(s-5,m-1),f(s/3,m-1)]
    return any(h) if (m-1)%2==0 else all(h)

print(19,[s for s in range(20,1000) if f(s,2)])
print(20,[s for s in range(20,1000) if not f(s,1) and f(s,3)])
print(21,[s for s in range(20,1000) if not f(s,2) and f(s,4)])


# задача для 2 кучи

def f(a,b,m):
    if a+b>=55: return m%2==0
    if m==0: return 0
    h = [f(a+2,b,m-1),f(a*2,b,m-1),f(a,b+2,m-1),f(a,b*2,m-1)]
    return any(h) if (m-1)%2==0 else all(h)
#all->any
print(19,[s for s in range(1,45) if f(9,s,2)])
print(20,[s for s in range(1,45) if not f(9,s,1) and f(9,s,3)])
print(21,[s for s in range(1,45) if not f(9,s,2) and f(9,s,4)])