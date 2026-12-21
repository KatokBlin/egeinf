def f(st,fi):
    if st>fi: return 0
    if st==fi: return 1
    a1,a2=st//10%10,st%10
    if a1<a2:
        new=st-a1*10-a2+a2*10+a1
        return f(new,fi)+f(st+1,fi)
    else:
        return f(st+1,fi)
print(f(100,141))
