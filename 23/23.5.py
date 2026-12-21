def f(st,fi):
    if st>fi:return 0
    if st==fi:return 1
    new=int(str(st)[-1]+str(st)[:-1])
    if new>st:
        return f(new,fi)+f(st+1,fi)
    else:
        return f(st+1,fi)
print(f(102,500))
