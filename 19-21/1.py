def f(x,n,m):
    if n>m:
        return False
    if x>=100:
        if n%2==0:
            return True
        else:
            return False
    ku=[f(x+3,n+1,m),f(x*2,n+1,m)]
    if n%2==0:
        return any(ku)
    else:
        return any(ku)
for s in range(1,92):
    if f(s,0,2):
        print(s)

def f(x,n,m):
    if n>m:
        return False
    if x>=100:
        if n==1:
            return False
        if n%2!=0:
            return True
        else:
            return False
    ku=[f(x+3,n+1,m),f(x*2,n+1,m)]
    if n%2==0:
        return any(ku)
    else:
        return all(ku)
for s in range(1,92):
    if f(s,0,3):
        print(s)
      
def f(x,n,m):
    if n>m:
        return False
    if x>=100:
        if n%2==0:
            return True
        else:
            return False
    ku=[f(x+3,n+1,m),f(x*2,n+1,m)]
    if n%2==0:
        return all(ku)
    else:
        return any(ku)
for s in range(1,92):
    if not f(s,0,2) and f(s,0,4):
        print(s)

#25
#24 46
#41
