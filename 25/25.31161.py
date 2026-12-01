def div(x):
    d=set()
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            d.add(i)
            d.add(x//i)
    return sorted(d)
k=0
for x in range(8_117_600_756,8_117_900_756):
    if k==5:
        break
    d=div(x)
    if len(d)>1:
        m=max(d)+min(d)
        md=div(m)
        if len(md)==1:
            if str(m).count('1')>=4:
                print(x,m)
                k+=1
