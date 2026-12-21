def f(st,fi,last=''):
    if st>fi: return 0
    if st==fi: return 1
    res=0
    if last!='A': res+=f(st+1,fi,'A')
    if last!='B': res+=f(st+3,fi,'B')
    s=str(st)
    if last!='C' and '1' in s: res+=f(int(s.replace('1','3')),fi,'C')
    return res
print(f(11,94))
