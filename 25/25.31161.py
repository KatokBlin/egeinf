def div(x):
    d=set()
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            if prost(i): d.add(i)
            if prost(x//i): d.add(x//i)
    return sorted(d)
def prost(x):
    if x==1: return False
    if x==2: return True
    if x%2==0: return False
    for i in range(3,x,2):
        if i*i>x: return True
        if x%i==0: return False
k=0
for x in range(8_117_600_757,8_117_900_756):
    if k==5:
        break
    d=div(x)
    if len(d)>1:
        m=max(d)-min(d)
        if prost(m):
            if str(m).count('1')>=4:
                print(x,m)
                k+=1
                
# 8117601578 1117817
# 8117603854 11117
# 8117607130 811760711
# 8117608904 1014701111
# 8117611292 111119
