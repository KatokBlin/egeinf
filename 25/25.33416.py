def f(x):
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            return [i]+f(x//i)
    return [x]
k=0
for x in range(11780293335,12000000000):
    if k==5:
        break
    m=f(x)
    if len(m)>0:
        M=min(m)+max(m)
        if len(f(M))==1 and str(M).count('67')==1 and M>85000:
            k+=1
            print(x,M)
