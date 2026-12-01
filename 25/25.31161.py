#делители
def p(x):
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            return [i]+p(x//i)
    return [x]
k=0
for x in range(8_117_600_757,8_117_900_756):
    if k==5:
        break
    d=p(x)
    if len(d)>1:
        m=max(d)-min(d)
        if str(m).count('1')>=4 and len(p(m))==1:
            print(x,m)
            k+=1

# 8117601578 1117817
# 8117603854 11117
# 8117607130 811760711
# 8117608904 1014701111
# 8117611292 111119
