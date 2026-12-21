def f(st,fi):
    if st>fi:return 0
    if st==fi:return 1
    s=str(st)
    if s[0]<s[-1]:
        new=int(s[-1]+s[1:-1]+s[0])
        return f(new,fi)+f(st+1,fi)
    else:
        return f(st+1,fi)
print(f(102,300))
