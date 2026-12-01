#множители
def p(x):
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            return [i]+p(x//i)
    return [x]
k=0
for x in range(1_103_285_718,1_103_500_000):
    if k==5:
        break
    d=p(x)
    if len(d)==2:
        if str(d[0]).count('16')==1 and str(d[1]).count('16')==1:
            k+=1
            print(x,min(d))
# 1103299319 1693
# 1103309477 1693
# 1103322107 16187
# 1103323021 1693
# 1103328547 3169
